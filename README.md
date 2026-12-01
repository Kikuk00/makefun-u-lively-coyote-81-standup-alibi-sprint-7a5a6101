[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Kikuk00/makefun-u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/Kikuk00/makefun-u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

One line: the funniest excuse for missing the morning standup. The twist is a smart lock that picks 9am — standup time — to install a firmware update and locks its owner inside until it finishes rebooting: unexpected, concrete, and exactly the kind of thing a person would really say through gritted teeth.

## The entry

`entry.txt` — 137 characters, one sentence, inside the 1–180 character gate.

## How to run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (creating `/output` if needed), or to `$MAKEFUN_OUTPUT_DIR` when set. Python 3.13, standard library only — no third-party packages. Deterministic: the program writes the same fixed line on every run, so both grader runs produce identical output.
