"""The Microwave's Best Excuse — make.fun entry.

Decision record (pass 1)
-------------------------
Judge criteria, in order: (1) reads as an excuse from the microwave for
cold food + still spinning, lands as a one-liner; (2) funny on first read —
surprising twist, straight face, or one specific detail beats a generic
tired complaint; (3) single line, no second sentence, hashtag or stage
direction; (4) the appliance's own voice; (5) light, kitchen-friendly,
playful and clean.

Candidates weighed:

1. "Sorry, my magnetron called in sick, but the turntable never misses a
   shift — your dinner just went round in circles."
   CHOSEN (pass 1). Hits criterion 1 squarely: magnetron = the heating
   part, turntable = the spinning part, and the cold outcome is named.
   "Went round in circles" is a double meaning — literally spinning and
   achieving nothing — which is a specific, repeatable kitchen joke
   (criterion 2). First person, one sentence, clean (criteria 3–5).
   Weakness to fix in pass 2: "called in sick" is a slightly tired
   human excuse transplanted onto an appliance, and "Sorry," softens
   the deadpan; the line may land harder without the apology.

Pass 2 revision (applied below): cut "Sorry," and "called in sick"
entirely — the deadpan lands harder when the microwave states the
fault flatly ("My magnetron quit") instead of apologising for it.
Kept the magnetron/turntable contrast and the "went round in
circles" double meaning, which was the strongest image in v1.
Also considered "so your soup gets a scenic tour instead of a tan"
as the ending, but "went round in circles" names the cold, pointless
result directly, which serves criterion 1 better.

2. "I'm not broken, I'm just giving your soup a scenic tour of the
   inside of me."
   REJECTED. The "scenic tour" twist is fun, but it never says the food
   is cold or that heating failed — criterion 1 fails first, so it
   loses to any real excuse even though the joke is charming. It reads
   as a joke about spinning, not an excuse for cold food.

3. "The heating part of me retired, but the spinning part of me still
   believes in the job."
   REJECTED (kept as a backup). Deadpan and first-person, and it names
   both halves of the fault, but "believes in the job" is abstract —
   no concrete image or twist, so on first read it is more cute than
   funny (criterion 2). It also never mentions the food, so the excuse
   lands one step removed from the cold plate in front of you.

4. "I'm running on empty — the magnetron quit and all I have left is
   the spin cycle."
   REJECTED. "Running on empty" is a generic tired complaint (exactly
   what criterion 2 warns against), and "spin cycle" borrows a washing
   machine's vocabulary, which muddies the microwave's own voice
   (criterion 4).

The chosen line is the constant EXCUSE below. main() self-checks it
(1–280 characters, a single line, not only whitespace) and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the directory
if needed.
"""

import os

EXCUSE = (
    "My magnetron quit, but the turntable never misses a shift "
    "\u2014 your dinner just went round in circles."
)


def main() -> None:
    line = EXCUSE
    if not line.strip():
        raise SystemExit("excuse is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if not 1 <= len(line) <= 280:
        raise SystemExit(
            f"excuse must be 1-280 characters, got {len(line)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
