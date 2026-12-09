"""Write the instant-noodle upgrade to /output/entry.txt.

Falls back to a local entry.txt in the current working directory when
/output cannot be written (for example, during local testing).
"""

from pathlib import Path

ENTRY = (
    "Whisk a heaped spoonful of peanut butter into the steaming broth "
    "until it turns glossy and satay-rich, coating every springy strand "
    "in warm, nutty, chili-kissed silk."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
