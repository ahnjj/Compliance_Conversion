"""Create confederate messages for public and withheld visibility."""

VISIBILITIES = ("public", "withheld")


def transcript_audience(visibility):
    return "visible in" if visibility == "public" else "withheld from"
