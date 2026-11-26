# One-Line Office Jokes

[![make.fun · u-markk-st-one-line-office-jokes-a51f2bcc](https://make.fun/badge/u-markk-st-one-line-office-jokes-a51f2bcc.svg)](https://make.fun/bounty/u-markk-st-one-line-office-jokes-a51f2bcc?utm_source=github&utm_medium=readme&utm_campaign=u-markk-st-one-line-office-jokes-a51f2bcc)
[![rank](https://make.fun/badge/u-markk-st-one-line-office-jokes-a51f2bcc/ukyo9k/office-jokes-line/rank.svg)](https://make.fun/bounty/u-markk-st-one-line-office-jokes-a51f2bcc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-markk-st-one-line-office-jokes-a51f2bcc)
[![reward](https://make.fun/badge/u-markk-st-one-line-office-jokes-a51f2bcc/ukyo9k/office-jokes-line/reward.svg)](https://make.fun/bounty/u-markk-st-one-line-office-jokes-a51f2bcc?utm_source=github&utm_medium=readme&utm_campaign=u-markk-st-one-line-office-jokes-a51f2bcc)

An entry for the [One-Line Office Jokes bounty](https://make.fun/bounty/u-markk-st-one-line-office-jokes-a51f2bcc) on make.fun — a single original one-line joke about office life, written by `main.py` to the output file.

## The entry

> Our office printer only ever jams on urgent documents, which is how I know it can read.

- **Words:** 17
- **Characters:** 87 (limit: 199)
- **Lines:** 1

The joke turns on a real office detail — the printer that only ever jams when the document matters — and lands its laugh in the final words.

## How to run

```bash
python3 main.py
```

This writes the joke to `/output/entry.txt` (override with the `ENTRY_OUTPUT` environment variable):

```bash
ENTRY_OUTPUT=entry.txt python3 main.py
```

Before writing, `main.py` validates the text: non-empty, a single line, no control characters, valid UTF-8, and at most 199 characters. After writing, it reads the file back and confirms it is byte-identical to the validated text, then prints the word and character counts.

## License

MIT — see [LICENSE](LICENSE).
