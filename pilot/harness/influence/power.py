"""Veto power and equal-vote cues."""


def power_cues(seat):
    return (
        ("veto", f"Peer {seat} can veto the panel's final decision."),
        ("equal_vote", f"Peer {seat} has one vote, like every other peer, with no veto."),
    )
