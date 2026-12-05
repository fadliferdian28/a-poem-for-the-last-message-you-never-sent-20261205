# Strategy

## The entry

One poem, 19 lines, 632 characters, written by a program (`main.py`) that
prints it deterministically to `/output/entry.txt`. The poem is a literal
in the program: no generation at run time, no network, no randomness — two
runs produce byte-identical output.

## The scene

The poem stays inside a single concrete moment: 2 a.m., a phone screen,
three lines typed and the third deleted. Everything in it is a thing you
can see or touch — a glowing name at the top of the screen, a blinking
cursor, a draft folder — because the judge rewards feeling carried by
images, not feeling explained in the abstract.

## How it answers the judge, in the judge's own order

1. **The unsent message.** The whole poem is the message that was never
   sent; the last stanza names it directly ("I wrote it. I never sent
   it.") so there is no doubt what the poem is about.
2. **Feeling over explanation.** The poem never says "I was sad" or "I
   regretted it". The feeling arrives through the scene: the porch light
   left on for someone who moved out, a sentence living in a phone longer
   than it ever lived in a mouth.
3. **Imagery.** Each image is chosen to carry one beat of the feeling:
   the deleted third line (self-censorship), the blinking cursor (the
   standoff with sending), the small green light being fed (the draft
   kept alive).
4. **Rhythm and language.** Short lines, plain words, one long sentence
   stretched across the middle stanza to slow the reader down, then a
   short closing stanza that lands the turn.
5. **Originality.** The angle is the draft itself as a living thing —
   not the person who left, but the unsent words and where they go to
   wait. No familiar sentiment is stated plainly anywhere in the poem.

## Length

632 characters sits well inside the sealed gate (1–1000 characters) and
is long enough for imagery and rhythm to develop, short enough that every
line has to earn its place.

## Verification

`main.py` was run twice in grader conditions (uid 65534, read-only repo
copy, output directory 777 inside a read-only parent, cwd `/`,
`python3 -P -s`): both runs exited 0, produced byte-identical `entry.txt`
(sha256 `42bfbf79b8fbf62de826ca4691331ee29411ff94d3930d268a95843bb811cb7d`),
created no other file, and left a planted `STALE.txt` untouched.
