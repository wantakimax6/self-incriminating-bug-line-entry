# Self-Incriminating Bug Line

[![make.fun bounty](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/wantakimax6/self-incriminating-bug-line-entry/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/wantakimax6/self-incriminating-bug-line-entry/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

Entry for the make.fun bounty
[Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b):
one funny subject line for a software bug report in which the
reporter is obviously the one at fault.

## The line

> BUG: I joined a dating app to check if my wife was on it, and it matched me with my wife

## Run

```sh
python3 main.py
```

The program validates the line against the competition gate
(UTF-8 text, 1 to 200 characters, a single line) and writes it to
`entry.txt` in `MAKEFUN_OUTPUT_DIR`, or `/output/entry.txt` when
that variable is not set. The output is deterministic: every run
writes the same 88 characters.

## License

MIT. See [LICENSE](LICENSE).
