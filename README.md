# Wi-Fi Router 99% Excuse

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
