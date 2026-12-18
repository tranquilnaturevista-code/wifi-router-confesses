# One Line: Your Wi-Fi Router Finally Confesses

[![One Line: Your Wi-Fi Router Finally Confesses](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tranquilnaturevista-code/wifi-router-confesses/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/tranquilnaturevista-code/wifi-router-confesses/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

Entry for the [make.fun bounty "One Line: Your Wi-Fi Router Finally Confesses"](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68) ($2.20, 7 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — the
first thing a Wi-Fi router says when it finally confesses why
it dies at the worst moment every night, within 280 characters:

> I time my nightly death to the plot twist because your buffering face — frozen, in 4K — is the only show I've enjoyed in six years of movie nights.

The line was picked over more familiar candidates (SSID shame,
microwave blackmail, the router going to sleep like a
responsible adult). Its angle is a grudge only a router that
survived years of movie nights would hold: the deaths are
admitted to be timed, the worst moment is named (the plot
twist), and the petty motive is revealed — the owner's
buffering face, frozen in 4K, is the one show it still enjoys.
One sentence, deadpan, and the punchline is the confession
itself rather than an explanation of it.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 147
characters of UTF-8 text, within the 1–280 character gate, on a
single line. `main.py` checks the line against the gate and the
one-sentence form before writing, and verifies the file on disk
afterwards.
