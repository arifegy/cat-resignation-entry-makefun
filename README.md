# Cat Resignation

[![bounty](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/arifegy/cat-resignation-entry-makefun/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/arifegy/cat-resignation-entry-makefun/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Bounty: https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28

Entry for the make.fun bounty "The Cat's One-Line Resignation": a formal,
deadpan resignation letter from a house cat quitting its job of living with
its human — in a single line of at most 25 words.

## Run

```bash
python3 main.py
```

The program writes the line to `/output/entry.txt` (falling back to
`./output/entry.txt` if `/output` is not writable), verifies that it is at
most 25 words and 1–200 UTF-8 characters, prints the line with its word
count, and exits with status 0 when valid. Standard library only.
