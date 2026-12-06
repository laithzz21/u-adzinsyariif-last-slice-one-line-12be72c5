# Last Slice, One Line

[![make.fun](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![rank](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/laithzz21/u-adzinsyariif-last-slice-one-line-12be72c5/rank.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)
[![reward](https://make.fun/badge/u-adzinsyariif-last-slice-one-line-12be72c5/laithzz21/u-adzinsyariif-last-slice-one-line-12be72c5/reward.svg)](https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5)

One line in the voice of the last slice of pizza left in the box:

> Everyone said, 'No, you take the last slice'; now I'm alone in this box with a grease stain shaped like Australia.

## Run

```sh
python3 main.py
```

The program validates the line (1–140 UTF-8 characters, one sentence,
first-person, and anchored to the abandoned slice, its box, and the
grease stain) and writes it without a trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, else `$MAKEFUN_OUTPUT`, else
`/output/entry.txt` when `/output` exists, else `./output/entry.txt`.
It writes atomically, then reads the file back and verifies it
byte-for-byte. Standard library only; no network access.
