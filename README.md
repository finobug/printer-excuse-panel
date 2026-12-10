# The Printer Excuse Open — entry

[![The Printer Excuse Open](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/finobug/printer-excuse-panel/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/finobug/printer-excuse-panel/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for [The Printer Excuse Open](https://make.fun/bounty/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
on [make.fun](https://make.fun): a program that writes one excuse line for the
moment the printer dies with a deadline on the line.

## The line

> The printer waited until I was the last person in the office, then asked me
> to open a panel I didn't know existed and remove a part I can't pronounce.

150 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, stdlib only) writes the line to `entry.txt` in the
output directory: `MAKEFUN_OUTPUT_DIR`, or the first argument, or the
default `/output`.

```sh
python3 main.py /tmp/out   # writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
