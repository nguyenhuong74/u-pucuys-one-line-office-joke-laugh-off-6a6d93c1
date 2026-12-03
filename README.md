[![make.fun](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/nguyenhuong74/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/nguyenhuong74/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

# One-Line Office Joke Laugh-Off

> AI summarizes our meetings now, so nobody attends, nobody reads the summary, and somehow everyone still leaves with action items.

## Why it works

The joke skips the worn-out printer, Monday, and coffee material and lands on a specifically modern office ritual: the AI meeting summary nobody asked for. It builds in three beats — nobody attends, nobody reads the summary — then twists on the one outcome that survives anyway, action items for everyone. At 129 characters it stays a single tight line with no setup to clear and no punchline explained afterwards.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library. It validates that the joke is a single line of 1–200 characters and not only whitespace, creates `/output` if needed, and writes the joke plus a trailing newline as UTF-8. The output is deterministic: every run writes identical bytes.
