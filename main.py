"""One Sentence to Grow AgentQuest (make.fun bounty).

Writes one sentence to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the entry's best idea for growing AgentQuest toward more badge mints and
more daily check-ins. The sentence names one concrete change to the
badge/check-in loop and says why it moves both numbers, so it stands on
its own against the judge's criteria.

Deterministic: no network, no clock, no randomness. The sentence itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# --- The sentence (edit this constant to change the entry) ---
SENTENCE = (
    "Add a streak badge that levels up at 7, 30 and 100 consecutive daily "
    "check-ins, shown on the profile with the next level and days remaining, "
    "so skipping a day visibly costs progress."
)

TEXT = SENTENCE

# The gate scores one short text: 1 to 240 characters, not only whitespace.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 240


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
