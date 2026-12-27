# Wi-Fi Router 99% Excuse

[![make.fun · u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/erniemuse536-a11y/wifi-router-99-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/erniemuse536-a11y/wifi-router-99-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

A tiny Python entry for the make.fun competition "Wi-Fi Drops at 99
Percent: The Router's Funniest One-Line Excuse". The program writes one
original, single-line excuse from the router's point of view — it cut
out at 99% out of jealousy, blinked its lights, played dead, and waited
for a reboot of its ego — to `/output/entry.txt` as UTF-8.

The line is validated before writing: 1–180 characters, a single line,
no leading or trailing whitespace, and no control characters. After
writing, the file is set to mode 644 and read back to verify its exact
contents.

## Run

```bash
python3 main.py
```

This creates `/output/entry.txt` containing the one-line entry followed
by a newline, and prints the line to stdout.

## License

MIT — see [LICENSE](LICENSE).
