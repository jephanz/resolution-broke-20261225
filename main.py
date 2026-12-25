"""Resolution-I-already-broke one-liner entry.

Candidates weighed (instant laugh / punchiness / relatability, gate <=160):
1. Gym: "I resolved to hit the gym daily; by Jan 2 my membership card had
   seen more of the building than I had." Familiar, a little slow.
2. Sugar: "I quit sugar, then celebrated surviving Jan 1 with cake. For morale."
   Decent turn, but cake-after-quitting-sugar is the obvious cliche.
3. Saving: "I resolved to save money, so I bought a planner, three apps and
   a course on saving money." Funny spending spiral, slightly long setup.
4. Screen time: "I resolved to log off earlier; I read 400 posts about it."
   Neat, but the resolution itself is fuzzy.
5. Snoozing: chosen below. The break happens 60 seconds into the year and
   the dream itself does the self-improvement -- a clean, specific twist
   with the killer detail saved for the last words.
"""
import os

CONFESSION = (
    "My resolution was no more snoozing; I broke it at 12:01 a.m. on "
    "January 1st, dreaming I'd already become a morning person."
)


def write_confession() -> None:
    # Gate guard: one funny line, at most 160 characters.
    assert 1 <= len(CONFESSION) <= 160, len(CONFESSION)
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION)


if __name__ == "__main__":
    write_confession()
