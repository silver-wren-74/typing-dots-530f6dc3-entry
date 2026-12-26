"""Typing Dots, Then Nothing — one-liner entry.

Drafts considered against the judge criteria (funny thought about typing
then stopping; surprising turn on the dots; exactly one believable personal
detail; clean self-contained line, punch on first read; specific/human,
ordinary silence made absurd):
1. She typed for 4 minutes, stopped, and my cold noodles and I are now
   legally in a situationship with three dots.
2. 11:47 PM, charger at 3%, he typed then vanished — so I texted 'bold of
   you to draft my obituary and quit.'
3. Third time tonight: dots for 2 minutes, then nothing. My bus left. I
   sent 'finish that sentence or I'm naming the silence.'
"""
import os

# Revision pass: draft 1's "situationship" is a guess anyone could make and
# the punch sits mid-line. The revised line keeps the concrete 4 minutes and
# the one personal detail (noodles went cold — the quiet as evidence about
# the writer's evening) but ends on an action/threat with a social
# consequence, so the punch lands last on a first read.
LINE = "Dots for 4 minutes, then nothing — my noodles went cold, so I texted: 'Finish that sentence or I'm telling Mom we're engaged.'"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
