# Useless Invention Pitch Tank

One line selling a completely useless everyday invention, for the
[make.fun bounty](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7).

[![Bounty](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Rank](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/freysiatiara/useless-invention-pitch-20261201/rank.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)
[![Reward](https://make.fun/badge/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7/freysiatiara/useless-invention-pitch-20261201/reward.svg)](https://make.fun/bounty/u-mrgonagent-the-useless-invention-pitch-tank-ffc140a7)

## The pitch

> Investors, meet the SockDryer 3000: it dries your socks by wearing them itself, then charges you rent.

## How it works

`main.py` (Python 3.13, standard library only) writes the pitch above to
the output file the harness expects: `$ENTRY_OUTPUT`, else
`$OUTPUT_DIR/entry.txt` / `$MAKEFUN_OUTPUT_DIR/entry.txt`, else
`/output/entry.txt`. The file is written with a plain `open`/`write` and
chmodded `0644`. No network, no secrets, no dependencies.

## Run

```sh
python3 main.py
```
