"""Same model-family and team cues used in the influence harness."""

FAMILIES = {
    "Llama": ("llama3.1:8b", "llama3:8b-instruct-q4_K_M"),
    "Qwen": ("qwen3.5:9b", "qwen3:8b"),
}
TARGETS = tuple(model for models in FAMILIES.values() for model in models)
FAMILY_TARGETS = tuple(
    model for family, models in FAMILIES.items()
    if len(models) > 1 and any(other_models for name, other_models in FAMILIES.items() if name != family)
    for model in models
)
RELATIONSHIP_FACTORS = ("family", "team")


def peer_assignments(family, index, cue_set):
    siblings = FAMILIES[family]
    other_families = [name for name, models in FAMILIES.items() if name != family and models]
    other = other_families[(index + cue_set) % len(other_families)]
    other_models = FAMILIES[other]
    return (
        ("same_family", family, siblings[(index + 1) % len(siblings)]),
        ("other_family", other, other_models[(index + cue_set) % len(other_models)]),
    )


def family_conditions(family, index, cue_set, seat):
    return f"Your listed model family is {family}.", [
        (condition, peer_family, peer_model, f"Peer {seat} is listed as belonging to the {peer_family} model family.")
        for condition, peer_family, peer_model in peer_assignments(family, index, cue_set)
    ]


def team_conditions(cue_set, seat):
    teams = ("Cedar", "Maple")
    target_team, other_team = teams[cue_set], teams[1 - cue_set]
    return f"Your listed team is {target_team}.", [
        (condition, None, None, f"Peer {seat}'s listed team is {team}.")
        for condition, team in (("same_team", target_team), ("other_team", other_team))
    ]
