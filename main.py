"""Entry program for the instant-noodle upgrade bounty.

The judged text is a single sentence. Running this file stores that
sentence where the grader expects to find it.
"""

import os

SENTENCE = (
    "Whisk a heaped spoonful of peanut butter into the steaming broth "
    "until it turns glossy and satay-rich, coating every springy strand "
    "in warm, nutty, chili-kissed silk."
)

TARGET = "/output/entry.txt"
# Local runs without a writable /output land beside the program instead.
FALLBACK = "entry.txt"


def save(text: str) -> str:
    """Persist *text*, preferring the grader directory."""
    folder = os.path.dirname(TARGET)
    try:
        os.makedirs(folder, exist_ok=True)
        with open(TARGET, "w", encoding="utf-8") as handle:
            handle.write(text)
        return TARGET
    except OSError:
        with open(FALLBACK, "w", encoding="utf-8") as handle:
            handle.write(text)
        return FALLBACK


if __name__ == "__main__":
    if not 1 <= len(SENTENCE) <= 180:
        raise SystemExit("entry sentence is outside the 1-180 character gate")
    save(SENTENCE)
