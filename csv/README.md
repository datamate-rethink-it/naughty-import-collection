# csv

Written by `build.py readme` from `cases.json`; edit that file.

## `decimal-or-thousands.csv`

**Problem:** A point is the decimal mark in English and the thousands separator in German, a comma the other way round. A reader that drops every thousands separator turns `1.5` into 15.

**What a careful reader notices:** Only `1.500`, `1.234.567` and `"1,500"` are written as groups of three. `1.5`, `12.34` and `"1,5"` are not: each is a decimal number in one language and no number in the other.

**Source:** Written by `build.py`. CC0.

## `spreadsheet-errors.csv`

**Problem:** Error values of failed formulas, as a spreadsheet exports them, and the non-numbers of programming languages, in a column of numbers.

**What a careful reader notices:** `#DIV/0!`, `#N/A`, `#VALUE!`, `NaN`, `inf` and `-Infinity` are text, not numbers; `1.5` and `2` are the only numbers in the column.

**Source:** Written by `build.py`. CC0.

## `null-character.csv`

**Problem:** Null characters (`\x00`), as old systems export them. Many databases cannot store one in a text.

**What a careful reader notices:** The header `Na\x00me` and the value `An\x00na` hold a null character; the City of Ben is nothing but one.

**Source:** Written by `build.py`. CC0.

## `very-long-cell.csv`

**Problem:** One cell with 100,000 characters of random text, beyond the length limit of many text fields and the size limit of many database indexes.

**What a careful reader notices:** Anna's Notes are 100,000 characters long, without a line break; random text does not compress, so a database that compresses long values cannot shrink it.

**Source:** Written by `build.py`. CC0.

## `windows-1252-late.csv`

**Problem:** A Windows-1252 file whose first character outside ASCII comes after 20,000 rows. A reader that guesses the encoding from the start of the file takes it for UTF-8.

**What a careful reader notices:** The last row holds `ü` and `€` as single Windows-1252 bytes (`0xFC`, `0x80`); they are no valid UTF-8.

**Source:** Written by `build.py`. CC0.

## `unicode-mix.csv`

**Problem:** Characters that look simple and are not: an emoji made of several code points, right-to-left script, a combining accent beside a precomposed one, a right-to-left override, invisible spaces.

**What a careful reader notices:** The two accented `é` look the same and differ in their bytes; the override reverses how the text after it is shown; the zero width space and the no-break space look like nothing and like a space.

**Source:** Written by `build.py`. CC0.

## `formula-like-text.csv`

**Problem:** Text starting with `=`, `+`, `-` or `@`. Harmless as a value, but a spreadsheet runs it as a formula when the data is exported again and opened there (CSV injection).

**What a careful reader notices:** Every value is text; only `-5` is a number.

**Source:** Written by `build.py`. CC0.

## `control-characters.csv`

**Problem:** Control characters inside values: bell, escape, vertical tab, form feed.

**What a careful reader notices:** Each value is `a`, one control character, `b`.

**Source:** Written by `build.py`. CC0.

## `utf8-bom-semicolon-crlf.csv`

**Problem:** The way Excel writes a CSV in many European settings: UTF-8 with a byte order mark, semicolons, Windows line endings. A reader that keeps the mark names the first column `\ufeffName`.

**What a careful reader notices:** The first three bytes are the byte order mark; the first column is called `Name`.

**Source:** Written by `build.py`. CC0.
