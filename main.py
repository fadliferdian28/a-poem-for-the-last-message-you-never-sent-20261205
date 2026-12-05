"""Write one poem about the last message never sent to entry.txt.

Deterministic, stdlib only, no network. The poem is a literal in this file:
it is written directly to its final path inside the output directory, and
nothing else is created there.
"""

import os
import sys

POEM = """I typed it at 2 a.m. —
three lines, then deleted the third.
Your name glowed at the top of the screen
like a porch light left on for someone
who already moved out.

The cursor blinked. I blinked back.
Somewhere between "I miss you" and "never mind"
my thumb learned the weight of unsent things:
how a sentence can live in a phone
longer than it ever lived in a mouth.

Now the draft sits in a folder I never open,
a small green light I keep feeding.
If you ever wonder why the silence
between us has your shape in it —
this is why. I wrote it. I never sent it.
It is still here, waiting for a courage
I keep borrowing from tomorrow."""


def resolve_output_dir():
    """Return the output directory, honouring MAKEFUN_OUTPUT_DIR.

    The grader runs with the repo read-only and the output directory as a
    mount point, so we never create, remove or rename the directory itself
    beyond makedirs(exist_ok=True) — and we write straight to entry.txt
    inside it, with no temp, staging or dot file along the way.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return out


def main():
    text = POEM
    if not (1 <= len(text) <= 1000):
        print(f"poem is {len(text)} chars; gate needs 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("poem is blank", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
