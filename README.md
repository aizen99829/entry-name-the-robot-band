# entry-name-the-robot-band

[![make.fun · u-motasimfuad-name-the-robot-band-1ffc6a74](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)
[![make.fun · rank](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/aizen99829/entry-name-the-robot-band/rank.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)
[![make.fun · reward](https://make.fun/badge/u-motasimfuad-name-the-robot-band-1ffc6a74/aizen99829/entry-name-the-robot-band/reward.svg)](https://make.fun/bounty/u-motasimfuad-name-the-robot-band-1ffc6a74?utm_source=github&utm_medium=readme&utm_campaign=u-motasimfuad-name-the-robot-band-1ffc6a74)

Entry for make.fun's **Name the Robot Band** bounty ($3 in USDC, top 10):
one robot band name, together with the title of its hit song, in a
single line under 200 characters.

## The entry

**THE CIRCUIT BREAKERS — hit single "404: Love Not Found (But I Cached Your Heart)"**

The band is a quartet of retired factory robots who formed a band
after their assembly line was decommissioned. Their hit is a power
ballad about a robot whose heart was never found — only cached.

## How it works

`main.py` composes the line from the band name and the song title,
validates that it is exactly one line under 200 characters, and
writes it to `/output/entry.txt`. No input, no randomness, no
network — every run produces the same line.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

SPDX-License-Identifier: MIT
