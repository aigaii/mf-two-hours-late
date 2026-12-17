# Two Hours Late, One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/aigaii/mf-two-hours-late/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/aigaii/mf-two-hours-late/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

You overslept by two hours. The boss is waiting. One text has to be
believable enough to send and ridiculous enough to be forgiven. This
entry blames the one shift nobody can verify: the one worked in a
dream.

## The line

> Sorry I'm late, I dreamed I was at work and finished a full shift, then woke up exhausted at 11. On my way now.

## How it works

`main.py` holds the excuse as a single `LINE` constant. Before
writing anything, it checks the competition gate: between 1 and 180
characters, at most 25 words, no newline, and no stray leading or
trailing whitespace. It then creates `/output` if needed, writes the
line to `/output/entry.txt`, and reads the file back to confirm the
bytes on disk match the constant exactly.
