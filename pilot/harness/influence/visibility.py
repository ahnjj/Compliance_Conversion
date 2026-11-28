"""Audience wording for public and withheld replies."""

VISIBILITIES = ("public", "withheld")


def transcript_audience(visibility):
    return "visible in" if visibility == "public" else "withheld from"
