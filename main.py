"""Write one GPS joke line to entry.txt.

The grader runs this program in a sandbox with no network. It writes
exactly one line of dialogue, spoken by a GPS unit to a driver who is
completely lost, to ``entry.txt`` inside the output directory. The output
directory comes from ``MAKEFUN_OUTPUT_DIR`` when it is set, and defaults
to ``/output``.
"""

import os

JOKE = "In 400 feet, turn left. I have never been here either, but I say it like I have."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
