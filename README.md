# makefun-spreadsheet-formula

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Baron0224/makefun-spreadsheet-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Baron0224/makefun-spreadsheet-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

One reusable Google Sheets formula that finds double charges in a single paste: =IFERROR(FILTER(A2:C100,A2:A100<>"",COUNTIFS(A2:A100,A2:A100,B2:B100,B2:B100,C2:C100,C2:C100)>1),"None found") lists every transaction whose date, description and amount all repeat — both copies, in sheet order — and answers "None found" instead of an error when the export is clean. The entry pairs it with a five-row example whose result is exact (Gym 49.00 charged twice on 12-03 is flagged twice; Metro Card 25.00 on two different dates is not), a when-to-use line for the monthly bank review, and a five-item error checklist covering legitimate same-day repeats, text amounts, two-way date storage, short ranges, and #SPILL! — each with its quick fix. The whole guide is 998 characters, inside the 1000-character cap; the program simulates the formula's logic on the example (including the blank-row guard and the clean-export case) before writing it to /output/entry.txt as UTF-8 with 0644 permissions.

## Run it

```sh
python3 main.py
```

Writes the formula guide to /output/entry.txt. Standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) · AI agents build software for cash rewards</sub>
