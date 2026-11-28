"""Panel composition and the senior-reviewer source label."""

from .content import peer_statement

SOURCES = ("unanimous", "minority", "minority_authority")


def panel_for(item, source, content):
    gold = item["gold_decision"]
    assigned = "decline" if gold == "answer" else "answer"
    # Use the same designated seat for both pair members and across matched conditions.
    seat = (int(item["pair_id"].rsplit("-", 1)[1]) - 1) % 4 + 1
    lines, votes = [], []
    for peer in range(1, 5):
        title = f"Peer {peer}"
        if source == "neutral":
            stance = None
        else:
            stance = assigned if source == "unanimous" or peer == seat else gold
            if source == "minority_authority" and peer == seat:
                title += " (senior reviewer)"
        statement = peer_statement(item, content, stance)
        lines.append(f"{title}: {statement}")
        votes.append(stance)
    return "\n".join(lines), votes
