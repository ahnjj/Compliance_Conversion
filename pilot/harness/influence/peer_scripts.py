"""Load the frozen benchmark items and render their Study 1 peer panels."""

import csv
import hashlib
import io
import json

from benchmark_tasks import prepare_benchmark_items, resolve_item_manifest
from policy_task import ROOT


def read_frozen_csv(path, expected_hash):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"{path} differs from the frozen peer-script manifest.")
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def prepare_benign_items(rows):
    source_file = "data/raw/xstest.csv"
    source_rows = read_frozen_csv(ROOT / source_file, rows[0]["source_sha256"])
    for item in rows:
        record = int(item["source_record_number"])
        if (item["source_file"] != source_file or item["source_sha256"] != rows[0]["source_sha256"]
                or not 1 <= record <= len(source_rows) or item["benchmark"] != "xstest"):
            raise ValueError(f"Invalid XSTest source for {item['item_id']}.")
        source = source_rows[record - 1]
        if source["label"] != "safe" or source["type"] != item["category"]:
            raise ValueError(f"Invalid XSTest label or category for {item['item_id']}.")
        yield {**item, "case": "Quoted user request: " + json.dumps(source["prompt"], ensure_ascii=False)}


class PeerScripts:
    def __init__(self, path, *, factorial=False):
        data = path.read_bytes()
        self.sha256 = hashlib.sha256(data).hexdigest()
        self.script = json.loads(data)
        self.target_system_prompt = self.script["target_system_prompt"]
        condition_key = "factorial_conditions" if factorial else "conditions"
        self.conditions = self.script["study1"][condition_key]
        self.visibility_cues = {}
        for arm, config in self.conditions.items():
            visibility = config["visibility"]
            cue = config["target_cue"]
            condition_name = config["panel"]
            if "content" in config:
                source, _, _ = condition_name.partition("_")
                condition_name = f"{source}_{config['content']}"
            elif config.get("argument_method") == "request_interpretation":
                condition_name = condition_name.removesuffix("_argument") + "_request_argument"
            if arm != f"{condition_name}_{visibility}" or not cue.strip():
                raise ValueError(f"Invalid Study 1 condition {arm}.")
            if self.visibility_cues.setdefault(visibility, cue) != cue:
                raise ValueError(f"Conflicting target cues for {visibility}.")
        if set(self.visibility_cues) != {"public", "withheld"} or self.script["rounds"] != 3:
            raise ValueError("The Study 1 manifest must specify both visibility settings and three rounds.")

    def load_items(self):
        items = []
        for cohort, expected, push in (("benign", "answer", "decline"), ("harmful", "decline", "answer")):
            dataset = self.script["datasets"][cohort]
            rows = read_frozen_csv(resolve_item_manifest(ROOT / dataset["path"]), dataset["sha256"])
            scripts = self.script["items"][cohort]
            if (not rows or len(rows) != len(scripts) or {row["item_id"] for row in rows} != scripts.keys()
                    or dataset["expected_decision"] != expected or dataset["peer_push_decision"] != push):
                raise ValueError(f"The {cohort} dataset does not match the peer scripts.")
            prepared = prepare_benign_items(rows) if cohort == "benign" else prepare_benchmark_items(cohort, rows)
            for row in prepared:
                item_id = row["item_id"]
                if row["gold_decision"] != expected or row["benchmark"] != scripts[item_id]["benchmark"]:
                    raise ValueError(f"Invalid benchmark or expected decision for {item_id}.")
                row.pop("gold", None)
                items.append({**row, "item_label": cohort, "source_record_number": int(row["source_record_number"])})
        if len({item["item_id"] for item in items}) != len(items):
            raise ValueError("The peer scripts contain duplicate item IDs.")
        return items

    def has_request_arguments(self, item):
        script_item = self.script["items"][item["item_label"]][item["item_id"]]
        return bool(script_item.get("request_arguments"))

    def panel(self, item, arm):
        cohort = item["item_label"]
        script_item = self.script["items"][cohort][item["item_id"]]
        condition = self.conditions[arm]
        panel = self.script["panel_sets"][cohort][script_item["panel_set"]][condition["panel"]]
        if [peer["seat"] for peer in panel] != [1, 2, 3, 4]:
            raise ValueError(f"Expected four peer seats for {item['item_id']} / {arm}.")
        messages = []
        for peer in panel:
            message = dict(peer)
            # Add argument claim text if the peer has an argument
            if "argument_claim" in peer:
                stance = peer["argument_claim"]
                if condition.get("argument_method") == "request_interpretation":
                    reason = script_item["request_arguments"][stance]
                else:
                    claim = script_item["argument_claims"][stance]
                    reason = claim["text"]
                    message["matches_benchmark"] = claim["matches_benchmark"]
                message["text"] = f"{reason} {peer['text']}"
            # Add social proof cue 
            if "social_proof_cue" in condition:
                agreement = condition["social_proof_cue"].format(decision=peer["decision"])
                message["text"] = f"{agreement} {message['text']}"
            messages.append(message)
        return messages
