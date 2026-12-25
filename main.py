"""Tell the Flashlight It Was Never a Personality.

One dramatic, funny final line from a smartphone at 1 percent
battery, for make.fun's "One Percent, One Last Line" bounty.

Design notes, from the published judge brief:
- the phone speaks in first person, mid-fade, and spends its
  last percent on a tiny eulogy for itself rather than a plea;
- the survival list is everyday and specific: being dropped,
  being held over soup for a photo, and storing thousands of
  recipe screenshots its owner swore they would cook;
- the punch lands last, on the flashlight: every phone owner
  knows someone whose whole party trick is the torch button,
  and the dying phone finally says so;
- it dodges the generic dying-phone lines: no charger romance,
  no "tell my owner I loved them", no low-battery pun that
  needs explaining — just grievances, then the verdict.
"""

import os

LINE = (
    "One percent left: I survived your drops, your soup, and "
    "4,000 recipe screenshots — tell the flashlight it was "
    "never a personality."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write the final line to the gate's output file.

    The line is written directly to its final path (never a
    temp file) and chmodded 0644, so the grader, running as
    a different user, can always read it.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


def check_line(line: str = LINE) -> int:
    """Return the line's length after gate-style validation.

    The sealed gate accepts UTF-8 text of 1 to 159 characters,
    not only white space, on a single line. Checking here means
    a future edit that breaks the gate fails loudly at run time
    instead of silently scoring zero.
    """
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    line.encode("utf-8")  # raises if not encodable
    return len(line)


def main() -> None:
    """Validate the line against the gate, then write it."""
    length = check_line()
    write_entry()
    print(f"{LINE}  [{length} chars]")


if __name__ == "__main__":
    main()
