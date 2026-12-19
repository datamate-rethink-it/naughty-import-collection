# ods

Written by `build.py readme` from `cases.json`; edit that file.

## `spreadsheet-errors.ods`

**Problem:** Error values in OpenDocument, which has no error type: LibreOffice stores them as text cells with an empty value and marks them in its own namespace. The text is the language of the program that saved the file: German LibreOffice writes `#NV` and `Fehler:502`.

**What a careful reader notices:** Three cells are `office:value-type="string"` with `office:string-value=""` and `calcext:value-type="error"`; what they show is `#DIV/0!`, `#N/A` and `#VALUE!`.

**Source:** Written by `build.py` and calculated and saved by LibreOffice (English). CC0.
