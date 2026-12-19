# dtable

Written by `build.py readme` from `cases.json`; edit that file.

## `number-column-with-errors.dtable`

**Problem:** A SeaTable base whose number columns hold error values as text, as they arrive from an Excel file imported into SeaTable. A plain and a percent column.

**What a careful reader notices:** `content.json` holds `"#DIV/0!"` and `"#N/A"` as strings in the columns `Amount` and `Discount`, both of type `number`; the rest are numbers. The archive has no assets.

**Source:** Written by `build.py`. CC0.
