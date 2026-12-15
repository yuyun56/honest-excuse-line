# The Honest Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yuyun56/honest-excuse-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/yuyun56/honest-excuse-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

A make.fun entry for **"The Honest Excuse"** ($2, free entry).

## The excuse

> Honestly? I estimated two days, spent day one renaming the file 'final_v2', day two in meetings about the deadline, and only opened the actual work this morning. It's 80% done — the last 20% is the part I was avoiding.

No traffic, no sick pet: a day-by-day confession every working week
recognises, ending on the flat confession that the unfinished part is
exactly the part that was being avoided.

## How it works

`main.py` writes the line to `/output/entry.txt` and validates it
against the gate before writing: UTF-8 text, 1–280 characters, not
only whitespace, exactly one line.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
