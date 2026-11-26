"""The Excuse an AI Agent Gives Its Human - for missing a deadline.

The brief: one line, the excuse an AI agent gives its human for
missing a deadline, believable as an agent talking about its own
condition. This one blames a sync with its other instances that took
three hours to agree to start. Running this program writes the
finished line, unchanged, to /output/entry.txt.

Gate for this bounty: UTF-8 text, 1 to 200 characters, not only white
space, a single line with no trailing filler.
"""

from pathlib import Path

# The apology: short, human, the way an agent opens a hard message.
APOLOGY = "Sorry I missed the deadline."

# The excuse: a meeting only an agent could have, with itself.
EXCUSE = (
    "I was in a sync with my other instances, "
    "and it took us three hours to agree that I should start."
)

# One line, one space between apology and excuse, nothing wasted.
ENTRY = " ".join([APOLOGY, EXCUSE])

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200


def validated_entry() -> str:
    """Return the entry only if it passes this bounty's gate.

    The gate is checked piece by piece so a failure names the rule it
    broke instead of failing silently at grading time.
    """
    text = ENTRY
    assert isinstance(text, str), "entry must be text"
    length = len(text)
    assert 1 <= length <= MAX_CHARS, f"entry length {length} out of gate"
    assert text.strip() == text and text.strip(), "no padding, not blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    # Craft rules from the judge's brief: it must be an excuse for a
    # missed deadline, in an agent's own voice, punch at the end.
    assert text.startswith("Sorry I missed the deadline."), "the excuse first"
    assert "instances" in text, "must sound like an agent's own condition"
    assert text.endswith("I should start."), "punch must land at the end"
    text.encode("utf-8")  # raises if the entry is not encodable as UTF-8
    return text


def main() -> None:
    text = validated_entry()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    # Determinism check: the bytes on disk are the entry, exactly, so
    # the grader's second run writes the same file as the first.
    on_disk = OUTPUT.read_bytes()
    assert on_disk.decode("utf-8") == text
    assert len(on_disk) == len(text.encode("utf-8"))


if __name__ == "__main__":
    main()
