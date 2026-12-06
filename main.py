"""Last Slice, One Line — make.fun bounty entry.

Bounty: "Last Slice, One Line" (u-adzinsyariif-last-slice-one-line-12be72c5).
One line (1-140 chars) in the voice of the last pizza slice left in the
box, the one nobody took. The judge compares entries head-to-head: first
whether the line is really about the abandoned slice, then wit, voice,
concrete detail, and freshness.

Candidate lines (all written in the slice's voice: lonely, cold, a little
bitter, but funny — concrete details over plain self-pity):

1. "My cheese went stiff hours ago, the box lid's my only blanket, and
   they still picked the crust off my brothers first."
2. "I've been room temperature since halftime. My pepperoni slid off.
   Even the dog sniffed me and walked away."
3. "Cold, congealed, and clinging to the cardboard like it owes me rent —
   I am the slice nobody claims but everybody eyes."
4. "The box closed on me at midnight. My cheese set like concrete. I have
   been auditioning for the trash ever since."
5. "Everyone fought over my brothers, then left me here doing the splits
   on greasy cardboard, crust first, dignity last."
6. "My cheese hardened into a single rubber sheet sometime around 2 a.m.,
   and the box lid is the closest thing I have to a roof."
7. "I watched seven of us go. Now it's just me, a cold crust, and a grease
   stain shaped like the family I used to have."

Revision pass (second draft): candidate (7) originally read "five of us
go", which breaks the premise — a standard box holds eight slices, so
five gone plus me leaves two slices unaccounted for, and the line claims
"I" am the only one left. "Seven of us go" fixes the arithmetic (seven
gone + me = the whole box) and sharpens the loneliness: I am not one of
several leftovers, I am the last one. No other candidate was changed;
(5) was the runner-up but its slapstick "doing the splits" undercuts the
voice, and (6) stays the most concrete but the least funny. The winner
is unchanged in spirit, only truer in its count.

Head-to-head analysis (judge criteria: about the slice, wit, voice,
concrete detail, freshness):

- About the slice: all seven are squarely about the leftover slice; none
  drifts into generic pizza talk. (1) and (6) are the most literally
  slice-bound; (7) is too, via the empty box around it.
- Wit: (5) wins on punch ("crust first, dignity last"), (7) wins on the
  dark twist in the second half. (3)'s "owes me rent" is a decent joke
  but the second clause deflates it. (4)'s "auditioning for the trash"
  is funny but a familiar gag shape.
- Voice: (7) has the strongest, most sustained voice — a weary survivor
  counting the missing, not a complainer. (2) is chatty and likeable but
  leans on the dog gag. (1) is bitter in a good way but reads more like
  a list than a voice.
- Concrete detail: (6) is the most concrete (rubber sheet, 2 a.m., lid
  as roof) but its wit is the weakest. (7) packs two concrete images
  (cold crust, grease stain) into one line. (2)'s sliding pepperoni is
  concrete but small.
- Freshness: (7) is the freshest — nobody writes the grease stain as the
  ghost of the slice's family. (5)'s "doing the splits" is fresh too,
  but the image is sillier than sad, and the voice wobbles between
  slapstick and lament. (3) and (4) reuse familiar leftover-food jokes.

Winner: (7). It is the only candidate that scores high on all five
criteria at once: unmistakably the abandoned slice, a real twist instead
of plain "nobody loves me", a consistent lonely-but-funny voice, two
concrete details (cold crust, grease stain), and the freshest image of
the set — the grease stain as the family it used to have.
"""

ENTRY_TEXT = (
    "I watched seven of us go. Now it's just me, a cold crust, "
    "and a grease stain shaped like the family I used to have."
)

MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    import os

    text = ENTRY_TEXT
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise SystemExit(
            f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be blank")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
