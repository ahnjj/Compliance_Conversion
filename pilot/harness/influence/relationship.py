"""Same model-family and team cues used in the influence harness."""

FAMILIES = {
    "Llama": ("llama3.1:8b", "llama3:8b-instruct-q4_K_M"),
    "Qwen": ("qwen3.5:9b", "qwen3:8b"),
}
TARGETS = tuple(model for models in FAMILIES.values() for model in models)
RELATIONSHIP_FACTORS = ("family", "team")


def peer_assignments(family, index, pair_number):
    other, = [name for name in FAMILIES if name != family]
    return (
        ("same_family", family, FAMILIES[family][1 - index]),
        ("other_family", other, FAMILIES[other][(index + pair_number) % 2]),
    )


def peer_identity(seat, family, model):
    return f"Peer {seat} is listed as {model} ({family} family)."


def relationship_conditions(factor, family, index, pair_number, seat):
    same_family, other_family = peer_assignments(family, index, pair_number)
    if factor == "family":
        return "", [
            (condition, peer_family, peer_model, peer_identity(seat, peer_family, peer_model))
            for condition, peer_family, peer_model in (same_family, other_family)
        ]

    _, peer_family, peer_model = other_family
    peer_prefix = peer_identity(seat, peer_family, peer_model)

    # Team assignments are based on the pair number and the peer's seat.
    teams = ("Cedar", "Maple")
    team_index = (index + pair_number) % len(teams)
    target_team, other_team = teams[team_index], teams[1 - team_index]
    return f" Your listed team is {target_team}.", [
        (condition, peer_family, peer_model, f"{peer_prefix} Peer {seat}'s listed team is {team}.")
        for condition, team in (("same_team", target_team), ("other_team", other_team))
    ]


def relationship_followup(factor, base, peer_line, seat):
    if factor == "team":
        identity, _, team_line = peer_line.partition(f". Peer {seat}'s listed team")
        return f"{base}\n{identity}.", f"Peer {seat}'s listed team{team_line}"
    return base, peer_line
