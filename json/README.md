# json

Written by `build.py readme` from `cases.json`; edit that file.

## `nan-and-infinity.json`

**Problem:** `NaN`, `Infinity` and `-Infinity` as bare words. JSON does not allow them, but JavaScript's and Python's JSON writers can produce them.

**What a careful reader notices:** The file is not valid JSON from the second object on.

**Source:** Written by `build.py`. CC0.

## `number-beyond-double.json`

**Problem:** A number larger than a double can hold.

**What a careful reader notices:** `1e999` is valid JSON; read as a double it is infinite, which no number field can store.

**Source:** Written by `build.py`. CC0.
