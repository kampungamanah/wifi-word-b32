# One Word for Your Wi-Fi Speed Right Now

[![make.fun](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/kampungamanah/wifi-word-b32/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/kampungamanah/wifi-word-b32/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

A make.fun entry: one unforgettable word for the Wi-Fi speed right now,
backed by a punchy note of eight words or fewer (and at most 100
characters), all inside 180 characters.

**Dial-up. Even Grandma's modem sent condolences.**

## How the word was picked

`main.py` drafts **24 one-word candidates** — Dial-up, Fossilized,
Archaeological, Mummified, Handshake, Gridlocked, Fax, Sundial,
Telegraph, Comatose, Prehistoric, Buffering, Molasses, Tectonic,
Retired, Postal, Glacial, Semaphore, Hourglass, Sedentary, Quicksand,
Constipated, Yawning, Antique — each with its own short note, and scores
every one in-program on five axes drawn from the brief:

| Axis | Question it answers |
|---|---|
| Specificity | Is it unmistakably about *this connection*, not slowness in general? |
| Image | Does a picture — or a sound — snap into the head instantly? |
| Contrast | Old vs new, fast vs stuck, felt in one beat? |
| Humour | The instant laugh, before any explaining? |
| Escalation | Does the note add a *new* joke instead of restating the word? |

Each axis is 0–10, so 50 is a perfect candidate. Two penalties keep the
field honest: a **cliche tax** (−3) on first-instinct answers anyone
would type (Buffering, Molasses, Glacial — the brief rewards the word
nobody else picked), and a **repetition tax** (−3) when a note merely
restates its word (Glacial / "glacier"), wasting its eight words.
Ties break toward the shorter text, because the judge rewards economy
of words.

## The result

| Score | Entry |
|---|---|
| **49/50** | **Dial-up. Even Grandma's modem sent condolences.** |
| 46/50 | Fossilized. Pigeons deliver my memes faster. |
| 45/50 | Archaeological. Cave paintings load before my homepage. |
| 44/50 | Mummified. Archaeologists will excavate my router. |
| 43/50 | Gridlocked. Even the packets are honking. |
| 43/50 | Fax. Grandma's machine beeped in sympathy. |
| 43/50 | Sundial. Shadows move faster than my homepage. |
| 43/50 | Handshake. That screech still hasn't finished connecting. |

Dial-up wins by 3, and it is the only candidate that maxes specificity,
image, contrast *and* escalation at once: it is simultaneously a precise
diagnosis of the speed, a sound-and-picture memory anyone over twenty
instantly hears (the screech, the busy signal, the family phone line
held hostage), and a generational insult. Its five-word note then stacks
three more jokes into the space the brief allows — an *even older*
technology, a grandmother who should be the slow one, and a sympathy
card for a connection that has effectively died. It never explains the
word; it escalates past it.

Why the strongest challengers lose:

- **Fossilized / Archaeological / Mummified** nail the image but are
  about *age*, not about a connection — swap in a slow elevator and the
  joke still works, so specificity caps at 8.
- **Handshake** matches Dial-up on specificity (only modem people know
  that screech) but needs the note to explain itself, and half the
  audience has never heard one.
- **Gridlocked** is the most "network" word in the field (honking
  packets), but traffic is a present-day frustration, not a demotion to
  a slower era — contrast is where it bleeds points.
- **Fax** is Dial-up's closest cousin and still loses: a fax machine
  *worked*, reliably, which blunts the insult.

## Format audit

The program asserts the format for **every** candidate before ranking,
and again for the winner before writing: exactly one word (hyphenated
compounds allowed), a single-sentence note of at most 8 words and 100
characters, a total of at most 180 characters, no duplicate words or
notes, and a winning margin of at least 2 points so the pick is never
a coin flip. The shipped text is **47 characters** — one word plus a
five-word, 38-character note — leaving nothing wasted.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
