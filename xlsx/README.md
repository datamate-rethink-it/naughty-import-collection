# xlsx

Written by `build.py readme` from `cases.json`; edit that file.

## `formula-without-result.xlsx`

**Problem:** Formulas without a stored result, as a program that cannot calculate writes a workbook (here openpyxl). Excel shows the values only because it calculates when it opens the file; a reader of stored values sees empty cells.

**What a careful reader notices:** `B2` and `B3` hold the formulas `=A2*3` and `=A3*3` and an empty `<v></v>`; the file holds no 6 and no 15.

**Source:** Written by `build.py`. CC0.

## `formula-results-mixed.xlsx`

**Problem:** A formula with a stored result, one whose result is an empty text, and one without a result, side by side. The empty text and the missing result look almost the same in the XML.

**What a careful reader notices:** `B1` stores 6. `C1` is marked `t="str"` and stores an empty text: a result. `D1` stores nothing: no result.

**Source:** Written by `build.py`. CC0.

## `postcode-leading-zero.xlsx`

**Problem:** A postcode stored as a number and shown with its leading zero by a number format.

**What a careful reader notices:** `B2` stores 1067 with the format `00000`, so a spreadsheet shows `01067`.

**Source:** Written by `build.py`. CC0.

## `date-system-1904.xlsx`

**Problem:** A workbook in the 1904 date system of old Mac versions of Excel. A reader that ignores it puts every date 1,462 days (four years and a day) too early.

**What a careful reader notices:** The workbook says `date1904="1"`; `B2` stores 43830, which is 2024-01-01 in the 1904 system and 2019-12-31 in the usual one.

**Source:** Written by `build.py`. CC0.

## `spreadsheet-errors.xlsx`

**Problem:** Error values of formulas that failed, stored as such.

**What a careful reader notices:** `B3`, `B4` and `B6` are cells of type `e` with `#DIV/0!`, `#N/A` and `#VALUE!`; `B2` and `B5` are the numbers 1.5 and 2.

**Source:** Written by `build.py` and calculated and saved by LibreOffice (English). CC0.
