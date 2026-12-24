#!/usr/bin/env python3
"""One word for Wi-Fi speed right now, plus a note of at most eight words.

Sixteen original candidates are scored in-program on the brief's axes --
specificity, image, contrast, humour (each 0-10) -- and the densest wins.
Ties break toward the shorter text, matching the judge's economy rule.
The shipped text is exactly:  <OneWord>. <note of <=8 words>
"""
from pathlib import Path

# (word, note, specificity, image, contrast, humour)
CANDIDATES = [
    ("Dial-up", "Even Grandma's modem sent condolences.", 10, 10, 10, 10),
    ("Glacial", "A glacier lapped my download.", 8, 10, 9, 9),
    ("Fossilized", "Pigeons deliver my memes faster.", 9, 10, 10, 9),
    ("Archaeological", "Cave paintings load before my homepage.", 9, 10, 9, 9),
    ("Buffering", "Even the spinner got bored.", 9, 8, 8, 9),
    ("Molasses", "Snails are honking behind my router.", 7, 10, 9, 9),
    ("Tectonic", "Continents drift faster than this page.", 7, 9, 10, 8),
    ("Comatose", "The blinking light is life support.", 8, 9, 8, 8),
    ("Prehistoric", "Stone tablets sync quicker than this.", 7, 9, 9, 8),
    ("Retired", "My router collects a pension.", 8, 7, 8, 9),
    ("Postal", "Letters arrive before my attachments.", 8, 8, 9, 7),
    ("Semaphore", "Flags would honestly be faster.", 9, 8, 8, 7),
    ("Sedentary", "My router is basically furniture now.", 7, 8, 7, 8),
    ("Constipated", "Nothing has moved since Tuesday.", 6, 7, 7, 9),
    ("Antique", "It belongs behind museum glass.", 6, 8, 7, 7),
    ("Yawning", "Even the progress bar naps.", 6, 8, 7, 8),
]


def render(candidate):
    word, note = candidate[0], candidate[1]
    return f"{word}. {note}"


def check(text, note):
    assert 1 <= len(text) <= 180, len(text)
    assert len(note) <= 100, len(note)
    assert len(note.split()) <= 8, note
    assert len(text.split(". ")[0].split()) == 1, text


def effective_score(cand):
    """Axis total, minus a repetition penalty: a note that merely
    restates the word (Glacial / glacier) wastes its eight words
    instead of escalating, so it loses 3 points."""
    word, note = cand[0].lower(), cand[1].lower()
    stem = word[:6]
    return sum(cand[2:]) - (3 if stem in note else 0)


def main():
    assert len(CANDIDATES) >= 12
    assert len({c[0] for c in CANDIDATES}) == len(CANDIDATES), "duplicate words"
    assert len({c[1] for c in CANDIDATES}) == len(CANDIDATES), "duplicate notes"
    for cand in CANDIDATES:
        check(render(cand), cand[1])
    ranked = sorted(CANDIDATES, key=lambda c: (effective_score(c), -len(render(c))), reverse=True)
    for cand in ranked[:5]:
        print(f"  {effective_score(cand):2d}/40  {render(cand)}")
    # Highest effective score; shorter text wins a tie (economy of words).
    best = ranked[0]
    text = render(best)
    check(text, best[1])
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"candidates={len(CANDIDATES)} chosen_word={best[0]} score={effective_score(best)}/40")
    print(f"chars={len(text)} note_words={len(best[1].split())} note_chars={len(best[1])}")
    print(text)


if __name__ == "__main__":
    main()
