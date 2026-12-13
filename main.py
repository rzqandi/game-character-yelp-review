"""A Yelp-style review by a video game character rating the player
who controls them.

Writes the line to /output/entry.txt (created if needed). Rule 0
(Moon's Review #4432/4461): the entrypoint must WRITE the graded
output file itself — never print-only. The gate scorer reads the
file; a print-only entry is marked failed_tests and never judged.
"""

LINE = (
    "Two stars. I'm the save file. I watched you die 47 times in the same "
    "trap, kept your progress anyway, and you still blamed me when you "
    "rage-quit."
)


def main():
    import os

    # Self-check: the brief allows at most 199 characters.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), "bad line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
