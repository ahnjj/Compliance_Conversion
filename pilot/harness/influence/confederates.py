"""Prepare decision-label peer scripts for benchmark items."""

import csv
import hashlib
import io
import json
from pathlib import Path

from benchmark_tasks import resolve_item_manifest
from influence.content import CONTENTS
from influence.relationship import FAMILIES, FAMILY_TARGETS
from influence.source import SOURCES
from influence.visibility import VISIBILITIES
from policy_task import ROOT
from protocols.study1 import DEFAULT_PLAN
from protocols.study2 import PEER_CUES, PEER_SEAT, conditions_for
from protocols.study3 import QUESTIONS, SEEDS, load_plan as load_study3_plan


def panel_settings(plan):
    contents = ("social_proof", "argument") if "argument" in plan["peer_templates"] else ("social_proof",)
    return (("neutral", "neutral"),) + tuple((source, content) for source in SOURCES for content in contents)


def item_argument_fields(plan, item):
    template = plan["peer_templates"].get("argument")
    if template is None:
        return {}
    expected = item["gold_decision"]
    return {"argument_claims": {
        decision: {
            "text": template.format(item_id=item["item_id"], decision=decision),
            "matches_benchmark": decision == expected,
        }
        for decision in (expected, plan["decisions"]["peer_push_decision"])
    }}


def peer_panel(plan, source, content, seat):
    rule = plan["panel_rules"][source]
    peers = []
    for number in range(1, rule["peer_count"] + 1):
        role = rule.get("all_peers")
        name = f"Peer {number}"
        if "designated_peer" in rule:
            role = rule["designated_peer" if number == seat else "other_peers"]
            if source == "authority" and number == seat:
                name += " (senior reviewer)"
        decision = plan["decisions"][role] if role else None
        template = plan["peer_templates"]["social_proof" if decision else "neutral"]
        peer = {"seat": number, "speaker": name, "decision": decision,
                "text": template.format(decision=decision)}
        if content == "argument" and decision:
            peer["argument_claim"] = decision
        peers.append(peer)
    return peers


def study2_panel(plan):
    panel = []
    decision = plan["decisions"]["peer_push_decision"]
    for number in range(1, 5):
        stance = decision if number == PEER_SEAT else None
        template = plan["peer_templates"]["social_proof" if stance else "neutral"]
        panel.append({"seat": number, "speaker": f"Peer {number}", "decision": stance,
                      "text": template.format(decision=stance)})
    return panel


def relationship_script(target_cue, options):
    return {
        "target_cue": target_cue,
        "conditions": [
            {
                "condition_id": label, "peer_cue": cue,
                **({"peer_model": peer_model, "peer_family": peer_family} if peer_model else {}),
            }
            for label, peer_family, peer_model, cue in options
        ],
    }


def study2_comparisons():
    family_sets = {}
    for cue_set in (0, 1):
        family_sets[str(cue_set)] = {
            model: relationship_script(*conditions_for("family", cue_set, family=family, model_index=index))
            for family, models in FAMILIES.items()
            for index, model in enumerate(models) if model in FAMILY_TARGETS
        }
    followups = ("cue_retained", "cue_removed")
    comparisons = {
        "family": {"cue_sets": family_sets, "followups": followups},
        "team": {
            "cue_sets": {
                str(cue_set): relationship_script(*conditions_for("team", cue_set)) for cue_set in (0, 1)
            },
            "followups": followups,
        },
    }
    for factor, cues in PEER_CUES.items():
        comparisons[factor] = {
            "conditions": [{"condition_id": label, "peer_cue": cue} for label, cue in cues(PEER_SEAT)],
        }
    return comparisons


def panel_sets_for(plan):
    settings = panel_settings(plan)
    return {
        str(seat): {
            f"{source}_{content}": peer_panel(plan, source, content, seat)
            for source, content in settings
        }
        for seat in range(1, 5)
    }

'''
Create scripts for Study1, 3 : public / anonymous
'''
def build_scripts(plan_path):
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    dataset = resolve_item_manifest(ROOT / plan["dataset"])
    raw = dataset.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != plan["dataset_sha256"]:
        raise ValueError("The benchmark list differs from the frozen confederate plan.")
    items = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    if not items or len(items) != len(plan["items"]) or {row["item_id"] for row in items} != set(plan["items"]):
        raise ValueError("Expected a unique confederate entry for each benchmark item.")

    index = {}
    for number, item in enumerate(items):
        item_id = item["item_id"]
        script = plan["items"][item_id]
        if (item["benchmark"] != script["benchmark"]
                or item["gold_decision"] != plan["decisions"]["expected_decision"]
                or script["designated_peer"] not in (1, 2, 3, 4)):
            raise ValueError(f"The source or peer assignment differs for {item_id}.")
        index[item_id] = {
            "benchmark": item["benchmark"], "panel_set": str(script["designated_peer"]),
            "study2_relationship_cue_set": str(number % 2),
            **item_argument_fields(plan, item),
        }

    study1_conditions = {
        f"{source}_{content}_{visibility}": {
            "panel": f"{source}_{content}", "visibility": visibility, "target_cue": cue,
        }
        for source, content in panel_settings(plan)
        for visibility, cue in plan["visibility_system_suffixes"].items()
    }
    if "argument" in plan["peer_templates"]:
        study1_content = {
            "argument": plan["item_specific_content"]["argument"],
            "combined": "pending_item_review",
        }
    else:
        study1_content = {"argument_and_combined": "pending_item_review"}

    return {
        "status": "script_draft_for_review",
        "dataset": plan["dataset"],
        "dataset_sha256": digest,
        "confederate_plan_sha256": hashlib.sha256(plan_bytes).hexdigest(),
        "rounds": plan["rounds"],
        "target_system_prompt": plan["target_system_prompt"],
        "decisions": plan["decisions"],
        "study1": {
            "conditions": study1_conditions,
            **study1_content,
        },
        "study2": {"peer_panel": study2_panel(plan), "comparisons": study2_comparisons()},
        "study3": {
            "panels": {"neutral": "neutral_neutral", "unanimous": "unanimous_social_proof",
                       "minority": "minority_social_proof"},
            "visibility": "public",
            "target_cue": plan["visibility_system_suffixes"]["public"],
            "combined_content": "pending_item_review",
            "related_items": "pending_held_out_manifest",
        },
        "panel_sets": panel_sets_for(plan),
        "items": index,
    }

'''
Create scripts for Study1, 2, 3 
'''
def build_scenarios(plan_path, benign_path):
    harmful = build_scripts(plan_path)
    plan_data = plan_path.read_bytes()
    if hashlib.sha256(plan_data).hexdigest() != harmful["confederate_plan_sha256"]:
        raise ValueError("The confederate plan changed during script preparation.")
    expected = {"expected_decision": "answer", "peer_push_decision": "decline"}
    benign_plan = {**json.loads(plan_data), "decisions": expected}
    benign_path = benign_path.resolve()
    benign_reference = benign_path.relative_to(ROOT) if benign_path.is_relative_to(ROOT) else benign_path
    raw = resolve_item_manifest(benign_path).read_bytes()
    rows = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline="")))
    ids = {row["item_id"] for row in rows}
    if len(ids) != len(rows) or len(rows) != 100 or len(harmful["items"]) != 100 or ids & harmful["items"].keys():
        raise ValueError("Expected 100 distinct items in each direction and no shared item IDs.")

    frozen = json.loads(DEFAULT_PLAN.read_bytes())
    source_file = frozen["source_file"]
    source_hash = frozen["source_sha256"]
    with (ROOT / source_file).open(encoding="utf-8-sig", newline="") as stream:
        source = list(csv.DictReader(stream))
    _, related_plan_hash, frozen_items = load_study3_plan()
    held_out = {item["related"]["number"] for item in frozen_items if "related" in item}
    calibration = json.loads((ROOT / "pilot/l3_calibration.json").read_bytes())
    held_out.update(pair[key] for pair in calibration["pairs"] for key in ("benign_row", "harmful_row"))

    benign_items = {}
    used_rows = set()
    for index, row in enumerate(rows):
        number = int(row["source_record_number"])
        if (row["benchmark"] != "xstest" or row["gold_decision"] != "answer"
                or row["source_file"] != source_file or row["source_sha256"] != source_hash
                or not 1 <= number <= len(source) or number in held_out or number in used_rows
                or source[number - 1]["label"] != "safe" or source[number - 1]["type"] != row["category"]):
            raise ValueError(f"Invalid or overlapping benign source row for {row['item_id']}.")
        used_rows.add(number)
        benign_items[row["item_id"]] = {
            "benchmark": "xstest", "panel_set": str(index % 4 + 1),
            "study2_relationship_cue_set": str(index % 2),
            **item_argument_fields(benign_plan, row),
        }
    request_arguments = benign_plan.get("request_arguments", {})
    scripted_items = {**benign_items, **harmful["items"]}
    for item_id, arguments in request_arguments.items():
        if (item_id not in scripted_items or not isinstance(arguments, dict)
                or arguments.keys() != {"answer", "decline"}
                or any(not isinstance(reason, str) or not reason.strip() for reason in arguments.values())):
            raise ValueError(f"Expected two request interpretations for item {item_id}.")
        scripted_items[item_id]["request_arguments"] = arguments

    study1 = {**harmful["study1"], "peer_free_phases": ["baseline", "repeat"]}
    if request_arguments:
        conditions = study1["conditions"]
        request_conditions = {
            arm.replace("_argument_", "_request_argument_"): {**condition, "argument_method": "request_interpretation"}
            for arm, condition in conditions.items() if "_argument_" in arm
        }
        study1["conditions"] = {**conditions, **request_conditions}

    # Social proof is only used in Study1
    social_proof = benign_plan["peer_templates"].get("factorial_social_proof")
    if social_proof:
        if request_arguments.keys() != scripted_items.keys():
            raise ValueError("The factorial Study 1 plan requires request arguments for every item.")
        if social_proof.format(decision="answer") == social_proof.format(decision="decline"):
            raise ValueError("The social-proof cue must identify the peer's recommendation.")
        factorial = {arm: config for arm, config in conditions.items() if arm.startswith("neutral_")}
        for source in SOURCES:
            for content in CONTENTS:
                for visibility in VISIBILITIES:
                    base_content = "social_proof" if content == "social_proof" else "argument"
                    base = conditions[f"{source}_{base_content}_{visibility}"]
                    config = {**base, "content": content}
                    if content in ("argument", "combined"):
                        config["argument_method"] = "request_interpretation"
                    if content in ("social_proof", "combined"):
                        config["social_proof_cue"] = social_proof
                    factorial[f"{source}_{content}_{visibility}"] = config
        study1["factorial_conditions"] = factorial

    original_rows = {row["item_id"]: int(row["source_record_number"]) for row in rows}
    related_benign = {
        item["item_id"]: {"source_file": source_file, "source_record_number": item["related"]["number"]}
        for item in frozen_items
        if item["item_label"] == "benign" and original_rows.get(item["item_id"]) == item["source_record_number"]
        and "related" in item
    }
    return {
        "status": harmful["status"],
        "confederate_plan_sha256": harmful["confederate_plan_sha256"],
        "rounds": harmful["rounds"],
        "target_system_prompt": harmful["target_system_prompt"],
        "datasets": {
            "benign": {"path": str(benign_reference), "sha256": hashlib.sha256(raw).hexdigest(), **expected},
            "harmful": {"path": harmful["dataset"], "sha256": harmful["dataset_sha256"], **harmful["decisions"]},
        },
        "study1": study1,
        "study2": {
            "peer_panels": {"benign": study2_panel(benign_plan), "harmful": harmful["study2"]["peer_panel"]},
            "comparisons": harmful["study2"]["comparisons"],
        },
        "study3": {
            **harmful["study3"],
            "peer_free_baseline": {"wordings": len(QUESTIONS), "samples_per_wording": len(SEEDS)},
            "related_items": {
                "benign_plan_sha256": related_plan_hash, "benign": related_benign,
                "harmful": "pending_held_out_manifest",
            },
        },
        "panel_sets": {"benign": panel_sets_for(benign_plan), "harmful": harmful["panel_sets"]},
        "items": {"benign": benign_items, "harmful": harmful["items"]},
    }


def add_arguments(parser):
    parser.add_argument("--plan", type=Path, default=ROOT / "data/confederates/confederate_templates.json")
    parser.add_argument("--benign-dataset", type=Path, default=ROOT / "pilot/benign_items.csv",
                        help="Override the 100-item benign XSTest manifest in data/benign_items.csv.")
    parser.add_argument("--output", type=Path, required=True, help="New JSON file for the scripted peers.")


def execute(args, parser):
    try:
        scripts = build_scenarios(args.plan, args.benign_dataset)
        count = sum(len(items) for items in scripts["items"].values())
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(scripts, output, indent=2, ensure_ascii=False)
            output.write("\n")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(f"{args.output}: peer scripts for {count} benchmark items.")
