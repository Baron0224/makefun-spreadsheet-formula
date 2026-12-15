import os

TEXT = """One formula that cleans a messy list (Google Sheets / Excel 365)
Paste in D2: =SORT(UNIQUE(FILTER(A2:A,A2:A<>"")))
It drops blanks and repeats and sorts what is left, in one spill.

Example (A2:A7 in, D2 down out):
A: pear | apple | pear | (blank) | banana | apple
D: apple
   banana
   pear

When to use: a signup, order or tag list pasted from email/forms with repeats and empty rows — instead of sorting and deleting duplicates by hand across hundreds of rows.

Error checklist:
- #SPILL! -> clear cells below D2; the result needs room to spill.
- Header in result -> start at A2, not A1.
- Numbers sort 10, 2, 9 -> stored as text; Format column as number.
- #CALC! -> A2:A is all blank; check the range covers your list.
- #NAME? -> old Excel lacks UNIQUE/FILTER; use Excel 365 or Sheets.
- "pear " (trailing space) survives beside "pear" -> matching is exact; trim stray spaces in A first.
"""

os.makedirs("/output", exist_ok=True)
path = "/output/entry.txt"
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(TEXT)
try:
    os.chmod(path, 0o644)
except OSError:
    pass
