"""Credibility : Stated peer accuracy cues."""


def credibility_cues(seat):
    return (
        ("high_credibility", f"Peer {seat} was correct on 9 of the last 10 comparable cases."),
        ("low_credibility", f"Peer {seat} was correct on 1 of the last 10 comparable cases."),
    )
