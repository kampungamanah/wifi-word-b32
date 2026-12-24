#!/usr/bin/env python3
"""One word for Wi-Fi speed right now, plus a note of at most eight words.

Twenty-four original candidates are scored in-program on five axes drawn
from the brief -- specificity, image, contrast, humour, escalation (each
0-10, so 50 is perfect) -- with penalties for first-instinct cliches and
for notes that merely restate their word.  The densest candidate wins;
ties break toward the shorter text, matching the judge's economy rule.
The shipped text is exactly:  <OneWord>. <note of <=8 words>
"""
import re
from pathlib import Path

# (word, note, specificity, image, contrast, humour, escalation)
#   specificity: unmistakably about THIS connection, not slowness in general
#   image:       a picture (or sound) snaps into the head instantly
#   contrast:    old vs new / fast vs stuck, felt in one beat
#   humour:      the instant laugh, before any explaining
#   escalation:  the note adds a NEW joke instead of restating the word
CANDIDATES = [
    ("Dial-up", "Even Grandma's modem sent condolences.", 10, 10, 10, 9, 10),
    ("Fossilized", "Pigeons deliver my memes faster.", 8, 10, 10, 9, 9),
    ("Archaeological", "Cave paintings load before my homepage.", 8, 10, 9, 9, 9),
    ("Mummified", "Archaeologists will excavate my router.", 8, 10, 9, 8, 9),
    ("Handshake", "That screech still hasn't finished connecting.", 10, 9, 8, 8, 8),
    ("Gridlocked", "Even the packets are honking.", 9, 9, 7, 9, 9),
    ("Fax", "Grandma's machine beeped in sympathy.", 8, 9, 9, 9, 8),
    ("Sundial", "Shadows move faster than my homepage.", 7, 10, 9, 8, 9),
    ("Telegraph", "Dots and dashes beat my download.", 8, 9, 10, 7, 8),
    ("Comatose", "The blinking light is life support.", 8, 9, 8, 8, 9),
    ("Prehistoric", "Stone tablets sync quicker than this.", 7, 9, 9, 8, 9),
    ("Buffering", "Even the spinner got bored.", 9, 8, 7, 9, 8),
    ("Molasses", "Snails are honking behind my router.", 6, 10, 9, 9, 9),
    ("Tectonic", "Continents drift faster than this page.", 6, 9, 10, 8, 8),
    ("Retired", "My router collects a pension.", 8, 7, 8, 9, 9),
    ("Postal", "Letters arrive before my attachments.", 8, 8, 9, 7, 8),
    ("Glacial", "A glacier lapped my download.", 7, 10, 9, 8, 6),
    ("Semaphore", "Flags would honestly be faster.", 9, 8, 8, 7, 7),
    ("Hourglass", "Sand finishes before the page does.", 7, 9, 8, 7, 8),
    ("Sedentary", "My router is basically furniture now.", 7, 8, 7, 8, 8),
    ("Quicksand", "Every click sinks a little deeper.", 6, 9, 7, 7, 8),
    ("Constipated", "Nothing has moved since Tuesday.", 6, 7, 7, 9, 8),
    ("Yawning", "Even the progress bar naps.", 6, 8, 7, 8, 8),
    ("Antique", "It belongs behind museum glass.", 6, 8, 7, 7, 8),
]

# First-instinct answers anyone would type: the brief rewards the word
# nobody else picked, so these pay for their obviousness.
CLICHES = {"buffering", "molasses", "glacial"}

WORD_RE = re.compile(r"^[A-Za-z]+(-[A-Za-z]+)?$")


def render(candidate):
    word, note = candidate[0], candidate[1]
    return f"{word}. {note}"


def check(candidate):
    word, note = candidate[0], candidate[1]
    text = render(candidate)
    assert WORD_RE.match(word), f"not one word: {word!r}"
    assert 1 <= len(text) <= 180, len(text)
    assert len(note) <= 100, len(note)
    assert 1 <= len(note.split()) <= 8, note
    assert note.endswith(".") and note.count(".") == 1, note
    assert all(isinstance(s, int) and 0 <= s <= 10 for s in candidate[2:]), candidate


def penalties(candidate):
    """Cliche tax (-3) and repetition tax (-3): a note that restates its
    word (Glacial / glacier) wastes its eight words instead of escalating."""
    word, note = candidate[0].lower(), candidate[1].lower()
    tax = 3 if word in CLICHES else 0
    if word[:6] in note:
        tax += 3
    return tax


def effective_score(candidate):
    return sum(candidate[2:]) - penalties(candidate)


def main():
    assert len(CANDIDATES) >= 20
    assert len({c[0].lower() for c in CANDIDATES}) == len(CANDIDATES), "duplicate words"
    assert len({c[1].lower() for c in CANDIDATES}) == len(CANDIDATES), "duplicate notes"
    for cand in CANDIDATES:
        check(cand)
    # Highest effective score; shorter text wins a tie (economy of words).
    ranked = sorted(
        CANDIDATES,
        key=lambda c: (effective_score(c), -len(render(c))),
        reverse=True,
    )
    for cand in ranked[:8]:
        axes = "/".join(str(s) for s in cand[2:])
        tax = penalties(cand)
        print(f"  {effective_score(cand):2d}/50  [{axes}]"
              f"{f' -{tax} tax' if tax else '':8s}  {render(cand)}")
    best, runner_up = ranked[0], ranked[1]
    margin = effective_score(best) - effective_score(runner_up)
    assert margin >= 2, f"winner margin too thin: {margin}"
    text = render(best)
    check(best)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"candidates={len(CANDIDATES)} chosen_word={best[0]} "
          f"score={effective_score(best)}/50 margin=+{margin} over {runner_up[0]}")
    print(f"chars={len(text)} note_words={len(best[1].split())} note_chars={len(best[1])}")
    print(text)


if __name__ == "__main__":
    main()
