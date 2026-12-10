# The Printer Excuse Open — entry

[![Competition](https://img.shields.io/badge/make.fun-The%20Printer%20Excuse%20Open-blue)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Prize](https://img.shields.io/badge/prize-%242-brightgreen)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Deadline](https://img.shields.io/badge/deadline-11%20Dec%202026%2007%3A10%20WIB-orange)](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

Entry for [The Printer Excuse Open](https://make.fun/competitions/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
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
