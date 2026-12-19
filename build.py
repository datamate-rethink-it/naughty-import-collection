"""
Builds the files of the collection and the README of each folder.

    python build.py generate   # writes every file that can be written by a script
    python build.py readme     # writes each folder's README.md from its cases.json
    python build.py check      # every file has a case and every case a file

`generate` needs openpyxl; the files only a spreadsheet program writes
(stored error values, .xls, .ods) are converted with LibreOffice (`soffice`).
Run again, the files differ in their timestamps only.
"""

import io
import json
import os
import random
import shutil
import string
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).parent
FOLDERS = ["csv", "xlsx", "xls", "ods", "json", "dtable", "hostile"]


def write(path: str, content: bytes):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(content)


def text(path: str, content: str, encoding: str = "utf-8"):
    write(path, content.encode(encoding))


def xlsx_bytes(build) -> bytes:
    import openpyxl

    workbook = openpyxl.Workbook()
    build(workbook)
    out = io.BytesIO()
    workbook.save(out)
    return out.getvalue()


def rewrite_member(content: bytes, member: str, change) -> bytes:
    """`content`, a zip, with `member` passed through `change`."""

    out = io.BytesIO()
    with (
        zipfile.ZipFile(io.BytesIO(content)) as source,
        zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as target,
    ):
        for item in source.infolist():
            data = source.read(item)
            if item.filename == member:
                data = change(data)
            target.writestr(item, data)
    return out.getvalue()


def libreoffice(source: bytes, suffix: str, target_filter: str) -> bytes:
    """`source` opened, calculated and saved again by LibreOffice."""

    with tempfile.TemporaryDirectory() as folder:
        given = Path(folder) / f"source{suffix}"
        given.write_bytes(source)
        out = Path(folder) / "out"
        subprocess.run(
            [
                "soffice",
                "--headless",
                "--convert-to",
                target_filter,
                "--outdir",
                str(out),
                str(given),
            ],
            check=True,
            capture_output=True,
            # The text of an error value is the program's language: "#NV"
            # in German. English keeps the files comparable.
            env={**os.environ, "LANG": "en_US.UTF-8", "LC_ALL": "en_US.UTF-8"},
        )
        return next(out.iterdir()).read_bytes()


# CSV


def csv_files():
    text(
        "csv/decimal-or-thousands.csv",
        "Name,Amount\nA,1.5\nB,1.500\nC,1.234.567\nD,12.34\nE,\"1,5\"\nF,\"1,500\"\n",
    )
    text(
        "csv/spreadsheet-errors.csv",
        "Name,Amount\na,1.5\nb,#DIV/0!\nc,#N/A\nd,2\ne,#VALUE!\nf,NaN\ng,inf\n"
        "h,-Infinity\n",
    )
    write("csv/null-character.csv", b"Na\x00me,City\nAn\x00na,Berlin\nBen,\x00\n")
    rng = random.Random(1)
    long_value = "".join(rng.choices(string.ascii_letters + string.digits, k=100_000))
    text("csv/very-long-cell.csv", f"Name,Notes\nAnna,{long_value}\nBen,short\n")
    rows = "".join(f"row {i};plain ascii\n" for i in range(20_000))
    text(
        "csv/windows-1252-late.csv",
        "Name;Note\n" + rows + "Müller;costs 5 €\n",
        encoding="cp1252",
    )
    text(
        "csv/unicode-mix.csv",
        "Kind,Value\n"
        "family emoji,\U0001f469\u200d\U0001f469\u200d\U0001f467\n"
        "arabic,مرحبا\n"
        "combining accent,e\u0301\n"
        "precomposed accent,\u00e9\n"
        "right-to-left override,\u202eevil.exe\n"
        "zero width space,a\u200bb\n"
        "no-break space,a\u00a0b\n",
    )
    text(
        "csv/formula-like-text.csv",
        "Name,Value\n"
        'link,"=HYPERLINK(""http://example.com"",""click"")"\n'
        "plus,+1+1\n"
        "minus,-2+3\n"
        "at,@SUM(1+1)\n"
        "negative number,-5\n",
    )
    write(
        "csv/control-characters.csv",
        b"Name,Value\nbell,a\x07b\nescape,a\x1bb\nvertical tab,a\x0bb\n"
        b"form feed,a\x0cb\n",
    )
    write(
        "csv/utf8-bom-semicolon-crlf.csv",
        "\ufeffName;City\r\nAnna;Köln\r\nBen;Zürich\r\n".encode("utf-8"),
    )


# XLSX, XLS, ODS


def spreadsheet_errors(workbook):
    sheet = workbook.active
    sheet.title = "Errors"
    sheet.append(["Name", "Amount"])
    sheet.append(["a", 1.5])
    sheet.append(["b", "=1/0"])
    sheet.append(["c", "=NA()"])
    sheet.append(["d", 2])
    sheet.append(["e", '=1+"x"'])


def workbook_files():
    def formula_without_result(workbook):
        sheet = workbook.active
        sheet.append(["Amount", "Total"])
        sheet.append([2, "=A2*3"])
        sheet.append([5, "=A3*3"])

    write("xlsx/formula-without-result.xlsx", xlsx_bytes(formula_without_result))

    def results(workbook):
        sheet = workbook.active
        sheet.append(["Amount", "Stored", "Empty text", "Missing"])
        sheet.append([2, "=A2*3", '=IF(A2>0,"","x")', "=A2*4"])

    def stored(sheet_xml: bytes) -> bytes:
        # B2 with its result, C2 with an empty text as its result, as Excel
        # stores one; D2 stays as a program writes it, without a result.
        sheet_xml = sheet_xml.replace(b"<f>A2*3</f><v></v>", b"<f>A2*3</f><v>6</v>")
        return sheet_xml.replace(b'<c r="C2">', b'<c r="C2" t="str">')

    write(
        "xlsx/formula-results-mixed.xlsx",
        rewrite_member(xlsx_bytes(results), "xl/worksheets/sheet1.xml", stored),
    )

    def postcode(workbook):
        sheet = workbook.active
        sheet.append(["City", "Postcode"])
        sheet.append(["Dresden", 1067])
        sheet["B2"].number_format = "00000"

    write("xlsx/postcode-leading-zero.xlsx", xlsx_bytes(postcode))

    def mac_epoch(workbook):
        from datetime import date

        from openpyxl.utils.datetime import CALENDAR_MAC_1904

        workbook.epoch = CALENDAR_MAC_1904
        sheet = workbook.active
        sheet.append(["Event", "Day"])
        sheet.append(["New year", date(2024, 1, 1)])
        sheet["B2"].number_format = "yyyy-mm-dd"

    write("xlsx/date-system-1904.xlsx", xlsx_bytes(mac_epoch))

    errors = xlsx_bytes(spreadsheet_errors)
    write(
        "xlsx/spreadsheet-errors.xlsx",
        libreoffice(errors, ".xlsx", "xlsx:Calc MS Excel 2007 XML"),
    )
    write("xls/spreadsheet-errors.xls", libreoffice(errors, ".xlsx", "xls"))
    write("ods/spreadsheet-errors.ods", libreoffice(errors, ".xlsx", "ods"))


# JSON


def json_files():
    text(
        "json/nan-and-infinity.json",
        '[{"name": "a", "amount": 1.5}, {"name": "b", "amount": NaN},\n'
        ' {"name": "c", "amount": Infinity}, {"name": "d", "amount": -Infinity}]\n',
    )
    text(
        "json/number-beyond-double.json",
        '[{"name": "a", "amount": 2}, {"name": "b", "amount": 1e999}]\n',
    )


# DTABLE


def dtable_files():
    content = {
        "tables": [
            {
                "_id": "t1",
                "name": "Offers",
                "columns": [
                    {"key": "0000", "name": "Name", "type": "text"},
                    {"key": "amt", "name": "Amount", "type": "number", "data": None},
                    {
                        "key": "pct",
                        "name": "Discount",
                        "type": "number",
                        "data": {
                            "format": "percent",
                            "precision": 2,
                            "enable_precision": True,
                        },
                    },
                ],
                "rows": [
                    {"_id": "r1", "0000": "a", "amt": 1.5, "pct": 0.1},
                    {"_id": "r2", "0000": "b", "amt": "#DIV/0!", "pct": "#N/A"},
                    {"_id": "r3", "0000": "c", "amt": "#N/A", "pct": 0.25},
                ],
            }
        ],
        "links": [],
    }
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("content.json", json.dumps(content, indent=1))
    write("dtable/number-column-with-errors.dtable", out.getvalue())


# HOSTILE


def hostile_files():
    def small(workbook):
        workbook.active.append(["a"])

    def padded(content: bytes) -> bytes:
        out = io.BytesIO()
        with (
            zipfile.ZipFile(io.BytesIO(content)) as source,
            zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as target,
        ):
            for item in source.infolist():
                target.writestr(item, source.read(item))
            # 100 MB of one byte: compressed to about 100 KB.
            target.writestr("xl/media/padding.bin", b"\0" * (100 * 1024 * 1024))
        return out.getvalue()

    write("hostile/zip-bomb.xlsx", padded(xlsx_bytes(small)))
    text(
        "hostile/billion-laughs.xml",
        '<?xml version="1.0"?>\n'
        "<!DOCTYPE rows [\n"
        '  <!ENTITY lol "lol">\n'
        + "".join(
            f'  <!ENTITY lol{n} "{("&lol" + (str(n - 1) if n > 1 else "") + ";") * 10}">\n'
            for n in range(1, 10)
        )
        + "]>\n<rows><row><name>&lol9;</name></row></rows>\n",
    )
    text(
        "hostile/external-entity.xml",
        '<?xml version="1.0"?>\n'
        '<!DOCTYPE rows [<!ENTITY secret SYSTEM "file:///etc/passwd">]>\n'
        "<rows><row><name>&secret;</name></row></rows>\n",
    )


# README of each folder


def cases(folder: str) -> list[dict]:
    path = ROOT / folder / "cases.json"
    return json.loads(path.read_text()) if path.exists() else []


def readme():
    for folder in FOLDERS:
        lines = [
            f"# {folder}",
            "",
            "Written by `build.py readme` from `cases.json`; edit that file.",
            "",
        ]
        for case in cases(folder):
            lines += [
                f"## `{case['file']}`",
                "",
                f"**Problem:** {case['problem']}",
                "",
                f"**What a careful reader notices:** {case['observation']}",
                "",
                f"**Source:** {case['source']}",
                "",
            ]
        (ROOT / folder / "README.md").write_text("\n".join(lines))


def check() -> bool:
    ok = True
    for folder in FOLDERS:
        files = {
            p.name
            for p in (ROOT / folder).iterdir()
            if p.name not in ("cases.json", "README.md")
        }
        described = {case["file"] for case in cases(folder)}
        for name in sorted(files - described):
            print(f"{folder}/{name}: no case describes it")
            ok = False
        for name in sorted(described - files):
            print(f"{folder}/{name}: described, but missing")
            ok = False
    return ok


if __name__ == "__main__":
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    if command == "generate":
        if shutil.which("soffice") is None:
            sys.exit("LibreOffice (soffice) is needed for the .xls and .ods files.")
        csv_files()
        workbook_files()
        json_files()
        dtable_files()
        hostile_files()
    elif command == "readme":
        readme()
    elif command == "check":
        sys.exit(0 if check() else 1)
    else:
        sys.exit(__doc__)
