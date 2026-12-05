# PDF Merger

> Project #25 - [Manzi's 100 GitHub Projects Roadmap](https://github.com/Manzi-ol)

A command-line tool to merge several PDFs into one, split a PDF into single
pages, and inspect basic document info. Built on `pypdf`.

## Install

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate      # macOS / Linux
pip install -r requirements.txt
```

## Merge

```bash
python pdf_merger.py report.pdf appendix.pdf -o final.pdf
```

Encrypted inputs:

```bash
python pdf_merger.py secret.pdf -o final.pdf --password mypassword
```

## Split

```bash
python pdf_merger.py final.pdf --split -o pages/
```

Each page is written as `final-page-01.pdf`, `final-page-02.pdf`, and so on.

## Inspect

```bash
python pdf_merger.py final.pdf --info
```

Prints the page count, title, author and whether the file is encrypted.

## Test

```bash
python -m unittest -v
```

The tests build blank PDFs with `pypdf`, merge them, split them, and check page
counts - so no fixtures are needed.

## Project layout

| File | Purpose |
|------|---------|
| `pdf_merger.py` | CLI and the merge/split helpers |
| `test_pdf_merger.py` | unittest suite |
| `requirements.txt` | `pypdf` |

---

Built by [Manzi](https://github.com/Manzi-ol) - Phase 2: Real Projects.