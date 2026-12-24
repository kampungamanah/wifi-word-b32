# One Word for Your Wi-Fi Speed Right Now

[![make.fun](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/kampungamanah/wifi-word-b32/rank.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/reward.svg)](https://make.fun/bounty/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

A make.fun entry: one unforgettable word for the Wi-Fi speed right now,
backed by a punchy note of eight words or fewer (and at most 100
characters), all inside 180 characters.

## How the word was picked

`main.py` drafts **16 one-word candidates** — Dial-up, Glacial,
Fossilized, Archaeological, Buffering, Molasses, Tectonic, Comatose,
Prehistoric, Retired, Postal, Semaphore, Sedentary, Constipated,
Antique, Yawning — each with its own short note, and scores every one
in-program on four axes drawn from the brief: **specificity** (is it
unmistakably about this connection, not slowness in general?),
**image** (does a picture snap into the head?), **contrast** (old vs
new, fast vs stuck) and **humour** (the instant laugh). Each axis is
0–10, so 40 is a perfect candidate; ties break toward the shorter
text, because the judge rewards economy of words. A note that merely
restates its word (Glacial / glacier) also takes a 3-point repetition
penalty in-program: the note must escalate, not repeat.

The winner scores 40/40: **Dial-up**. It is the only candidate that is
simultaneously a precise diagnosis of the speed, a sound-and-picture
memory anyone over twenty instantly hears, and a generational insult —
and its five-word note ("Even Grandma's modem sent condolences.") stacks
three more jokes into the space the brief allows: an even older
technology, a grandmother who should be the slow one, and a sympathy
card for a connection that has effectively died. The runners-up
(Glacial, Fossilized, Archaeological, 36–38/40) each nail the image
but spend their note explaining the same slowness the word already
said; Dial-up's note escalates instead of repeating.

The program asserts the format before writing: exactly one word, a
note of at most 8 words and 100 characters, and a total of at most
180 characters. The shipped text is 47 characters — one word plus a
five-word note — leaving nothing wasted.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
