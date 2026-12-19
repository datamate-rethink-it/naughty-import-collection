# hostile

Written by `build.py readme` from `cases.json`; edit that file.

## `zip-bomb.xlsx`

**Problem:** A valid workbook that also holds 100 MB of zeros, compressed to about 100 KB: a thousandfold. A reader that unpacks without a limit fills memory or disk.

**What a careful reader notices:** `xl/media/padding.bin` unpacks to 104,857,600 bytes; the sheet itself holds one cell.

**Source:** Written by `build.py`. CC0.

## `billion-laughs.xml`

**Problem:** Nested entities that expand to a billion times `lol`, about 3 GB, from under 1 KB. An XML parser that expands entities without a limit runs out of memory.

**What a careful reader notices:** The file declares entities in a `DOCTYPE`; `&lol9;` expands to 10⁹ copies of `lol`.

**Source:** Written by `build.py`. CC0.

## `external-entity.xml`

**Problem:** An external entity that points to a file of the machine that reads it (XXE). A parser that resolves it puts the content of `/etc/passwd` into the imported data.

**What a careful reader notices:** The file declares `SYSTEM "file:///etc/passwd"` in a `DOCTYPE` and uses it as a value.

**Source:** Written by `build.py`. CC0.
