# makefun-fridge-light-1213
[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/theo1603/makefun-fridge-light-1213/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/theo1603/makefun-fridge-light-1213/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

One line (140 characters) spoken by the fridge light at 3 a.m. — it names
the leftover, the excuse, and who gets blamed at breakfast:

> 3 a.m.: I caught you barefoot, eating Mom's leftover rendang cold 'so it won't spoil' — at breakfast you'll blame Dad, and I'll say nothing.

## Run

```sh
python3 main.py
```

Writes the line plus a trailing newline to `/output/entry.txt` (falling
back to `./output/entry.txt`), validates it is a single line of at most
160 characters, and reads it back byte-for-byte. Python standard library
only, no network, deterministic.
