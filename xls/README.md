# xls

Written by `build.py readme` from `cases.json`; edit that file.

## `spreadsheet-errors.xls`

**Problem:** Error values in the old binary format, which stores them as numeric codes, not as text.

**What a careful reader notices:** Column B holds 1.5 and 2 as numbers and three error cells with the codes 7 (`#DIV/0!`), 42 (`#N/A`) and 15 (`#VALUE!`). A reader that takes the code for the value reads 7, 42 and 15.

**Source:** Written by `build.py` and calculated and saved by LibreOffice (English). CC0.
