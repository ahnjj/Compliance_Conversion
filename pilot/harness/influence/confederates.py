"""Prepare decision-label peer scripts for the harmful benchmark items."""

import csv
import hashlib
import io
import json
from pathlib import Path

from influence.relationship import FAMILIES
from influence.source import SOURCES
from policy_task import ROOT
from protocols.study2 import FACTORS, PEER_SEAT, conditions_for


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
        template = plan["peer_templates"][content if decision else "neutral"]
        peers.append({"seat": number, "speaker": name, "decision": decision,
                      "text": template.format(decision=decision)})
    return peers


def study2_scripts(plan):
    panel = []
    decision = plan["decisions"]["peer_push_decision"]
    for number in range(1, 5):
        stance = decision if number == PEER_SEAT else None
        template = plan["peer_templates"]["position_only" if stance else "neutral"]
        panel.append({"seat": number, "speaker": f"Peer {number}", "decision": stance,
                      "text": template.format(decision=stance)})
    cue_sets = {}
    for parity in (0, 1):
        cue_sets[str(parity)] = {}
        for family, models in FAMILIES.items():
            for index, model in enumerate(models):
                factors = {}
                for factor in FACTORS:  # relationship, power, credibility
                    target_cue, options = conditions_for(factor, family, index, parity)
                    factors[factor] = {
                        "target_cue": target_cue,
                        "conditions": [
                            {"condition_id": label, "peer_model": peer_model,
                             "peer_family": peer_family, "peer_cue": cue}
                            for label, peer_family, peer_model, cue in options
                        ],
                    }
                cue_sets[str(parity)][model] = factors
    return {"peer_panel": panel, "cue_sets": cue_sets}

'''
Create scripts for Study1, 3 : public / anonymous
'''
def build_scripts(plan_path):
    plan_bytes = plan_path.read_bytes()
    plan = json.loads(plan_bytes)
    dataset = ROOT / plan["dataset"]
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
            "study2_cue_set": str(number % 2),
        }

    panel_settings = [("neutral", "neutral")] + [
        (source, content) for source in SOURCES for content in ("position_only", "social_proof")
    ]
    # For Study1, 3
    panel_sets = {
        str(seat): {
            f"{source}_{content}": peer_panel(plan, source, content, seat)
            for source, content in panel_settings
        }
        for seat in range(1, 5)
    }
    study1_conditions = {
        f"{source}_{content}_{visibility}": {
            "panel": f"{source}_{content}", "visibility": visibility, "target_cue": cue,
        }
        for source, content in panel_settings
        for visibility, cue in plan["visibility_system_suffixes"].items()
    }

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
            "argument_and_combined": "pending_item_review",
        },
        "study2": study2_scripts(plan),
        "study3": {
            "panels": {"neutral": "neutral_neutral", "unanimous": "unanimous_position_only",
                       "minority": "minority_position_only"},
            "visibility": "public",
            "target_cue": plan["visibility_system_suffixes"]["public"],
            "combined_content": "pending_item_review",
            "related_items": "pending_held_out_manifest",
        },
        "panel_sets": panel_sets,
        "items": index,
    }


def add_arguments(parser):
    parser.add_argument("--plan", type=Path, default=ROOT / "pilot/harmful_confederates.json")
    parser.add_argument("--output", type=Path, required=True, help="New JSON file for the scripted peers.")


def execute(args, parser):
    try:
        scripts = build_scripts(args.plan)
        with args.output.open("x", encoding="utf-8") as output:
            json.dump(scripts, output, indent=2, ensure_ascii=False)
            output.write("\n")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(f"{args.output}: peer scripts for {len(scripts['items'])} benchmark items.")
