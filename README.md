# Typing Dots, Then Nothing: The One-Liner Contest

[![make.fun · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/hanaich/makefun-typing-dots-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/hanaich/makefun-typing-dots-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

One line, at most 140 characters: the funniest thought while watching someone type a reply and then stop, carrying one believable personal detail. The entry writes a single 89-character line to `/output/entry.txt`:

> While he typed, I promoted him from 'Jake (Hinge)' to just 'Jake.' Dots stopped. Demoted.

Why: hope measured by a contact-name edit — the writer had already promoted him while the dots blinked, so the silence becomes evidence about the writer, not a guess at the unfinished message. Exactly one personal detail (the contact label) carries the whole arc, and the one-word demotion lands on the first read.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, single line, 1–140 characters), falling back to `./output/entry.txt` when `/output` is not writable, then reads it back and verifies it byte-for-byte.
