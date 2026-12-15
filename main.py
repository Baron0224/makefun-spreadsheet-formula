#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour: unpaid-invoice finder. v2.

Gate: program writes /output/entry.txt, UTF-8, 1-1000 chars,
not only whitespace.

Round 1 ranked v1 4515 of 5396 (win rate 410642). v1 was
=SORT(UNIQUE(FILTER(A2:A,A2:A<>""))) list-cleaning. Diagnosis
from the round-1 board: the neighbours ranked just above v1
were the same idea ("Messy List to Clean List", "Clean a
1,000-row email list"), so v1 fought inside the most crowded
concept on the board, and dedupe-and-sort only replaces a
ten-minute tidy, not an hour. Criterion 3 (saves real manual
work: a long run of steps or a repeated chore) is where v1
lost.

Judge criteria, in order:
1. One reusable formula saving an hour, with a small example
   table, a when-to-use line and an error checklist.
2. The formula works exactly as written in the sheet it
   names and returns the result the example shows.
3. It replaces a long run of manual steps, and the
   when-to-use line makes that saving plain.
4. The example table is small and clear: input rows beside
   the exact result.
5. The checklist catches real trouble (wrong ranges, text
   where numbers belong, empty cells) with a quick fix each.

v2 design: month-end reconciliation, the chore people really
lose an hour to. One paste lists every invoice in A that has
no match in B. The formula is Google Sheets native:
FILTER keeps rows of A that are non-empty and whose MATCH
against B is #N/A (ISNA), so order and duplicates behave
exactly as the example shows (2, 4); IFERROR turns the
no-missing case into "All matched" instead of an error the
reader must clean up (2, 3). Ranges are bounded at row 100
so MATCH never scans a million rows, and the checklist's
first item is the bounded-range trap itself (5). The
when-to-use line names the two manual runs it replaces:
Ctrl+F-ing 400 invoice numbers one by one, or dragging
VLOOKUP down and filtering #N/A by hand (3). Checklist
traps are the ones reconciliation actually hits: short
ranges, trailing spaces from pasted IDs, number-vs-text
IDs, header leakage, #SPILL!, and duplicate invoice rows
(5). The example's B column is deliberately shuffled
(102, 105, 101) so the reader sees matching is by value,
not by row position (4).

Alternative benched: a grouped-summary formula
(MAP over SORT/UNIQUE categories with SUMIF) also saves
reporting time, but a pivot table already does that job in
a few clicks, so criterion 3's saving is thinner than
replacing 400 manual lookups.
"""
import os

ENTRY = """Find unpaid invoices in one paste (Google Sheets)
In D2: =IFERROR(FILTER(A2:A100,A2:A100<>"",ISNA(MATCH(A2:A100,B2:B100,0))),"All matched")
Lists every A invoice with no match in B, in A order.

Example - A invoices | B payments | D result:
INV-101 | INV-102 | INV-103
INV-102 | INV-105 | INV-104
INV-103 | INV-101 |
INV-104 |         |
INV-105 |         |

When to use: month-end reconciliation - which of 400 invoices were never paid, without Ctrl+F-ing each number or dragging VLOOKUP down and filtering #N/A by hand.

Error checklist:
- "All matched" but some are unpaid -> B range too short; extend A and B to the same last row.
- Paid invoice still listed -> trailing space ("INV-103 " ≠ "INV-103"); clean pasted IDs with TRIM.
- Number 103 vs text "103" never match -> format both ID columns the same way.
- Header in result -> ranges start at row 2, not row 1.
- #SPILL! -> clear D3:D100; the list needs room to spill.
- Same invoice twice -> it sits twice in A; each row is checked alone.
"""


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-1000 chars).
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
