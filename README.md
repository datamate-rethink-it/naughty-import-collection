# naughty-import-collection

Files that are valid enough to be imported and tricky enough to break importers.

This collection is a basis for testing import parsers in several formats: CSV, Excel
(XLSX and XLS), OpenDocument (ODS), JSON, XML and SeaTable (`.dtable`). Each file holds
one problem that has broken a real importer, or easily could: an error value where a
number should be, a formula without its result, a null character, a date in the wrong
calendar, a file that unpacks to a thousand times its size.

The name follows the [Big List of Naughty Strings](https://github.com/minimaxir/big-list-of-naughty-strings),
which does the same for single strings.

## What is in it

| Folder | Format |
|---|---|
| [`csv/`](csv/) | Comma or semicolon separated text, in several encodings |
| [`xlsx/`](xlsx/) | Excel workbooks |
| [`xls/`](xls/) | Excel workbooks in the old binary format |
| [`ods/`](ods/) | OpenDocument spreadsheets |
| [`json/`](json/) | JSON arrays of objects |
| [`dtable/`](dtable/) | SeaTable bases |
| [`hostile/`](hostile/) | Files that attack the reader: zip bomb, entity expansion, external entities |

Each folder has a `README.md` that says, for every file:

- **Problem:** what makes the file tricky, and how a reader goes wrong with it.
- **What a careful reader notices:** what is really in the file, cell by cell where it matters.
- **Source:** who made it and under which license.

The same in machine-readable form is in the folder's `cases.json`, so a test suite can run
through the collection.

## What it does not say

The collection describes the files, not what an importer should do with them. Whether a
cell that holds `#N/A` stays empty, is reported or refuses the whole file is a rule of the
program that imports it. Keep those expectations in your own tests and use the files here
as their input.

## The hostile folder

The files in [`hostile/`](hostile/) are small and harmless on disk, but they are made to
exhaust or trick the program that reads them. Do not open them in a tool you do not
trust to resist them, and run tests with them where running out of memory does no harm.

## Rules for new files

- **No real data.** A problem found in a customer's or colleague's file is rebuilt with
  made-up content that shows the same problem. Not even a cleaned copy goes in.
- **Small.** A file shows one problem with as few rows as it needs.
- **Built by script where possible.** [`build.py`](build.py) writes every file that a script
  can write, so it is visible what is in a file instead of trusting a binary. A file that
  only a particular program writes (stored error values, `.xls`, `.ods`) is converted by
  that program, which is named in the source.
- **Described.** Every file has its entry in the folder's `cases.json`; `python build.py check`
  fails otherwise. `python build.py readme` writes the folder's `README.md` from it.
- **Licensed.** Files of this collection are CC0. A file taken from elsewhere keeps its
  license, and its source says where it came from.

## Building the files

```sh
pip install openpyxl
python build.py generate   # needs LibreOffice (soffice) for the .xls and .ods files
python build.py readme
python build.py check
```

Generated again, the files differ in their timestamps only.

## Found a file that broke your importer?

Tell us with the form [Report a naughty file](../../issues/new?template=naughty-file.yml),
or send a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) says how; the short version: made-up
content only, and say what is in the file.

## License

[CC0 1.0](LICENSE): no rights reserved. Use the files in any test suite, open or closed,
without asking and without attribution.
