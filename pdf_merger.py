#!/usr/bin/env python3
"""Merge, split and inspect PDF files.

Project #25 - Manzi's 100 GitHub Projects Roadmap
"""
from __future__ import annotations

import argparse
from pathlib import Path

from pypdf import PdfReader, PdfWriter


def merge_pdfs(
    paths: list[str | Path], output: str | Path, password: str | None = None
) -> Path:
    """Merge ``paths`` in order into ``output`` and return the output path."""
    paths = [Path(path) for path in paths]
    if not paths:
        raise ValueError("At least one input PDF is required")
    for path in paths:
        if not path.exists():
            raise FileNotFoundError(f"Input not found: {path}")

    writer = PdfWriter()
    for path in paths:
        reader = PdfReader(str(path))
        if reader.is_encrypted:
            if not password:
                raise ValueError(f"{path} is encrypted; pass --password")
            reader.decrypt(password)
        for page in reader.pages:
            writer.add_page(page)

    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("wb") as handle:
        writer.write(handle)
    return output


def split_pdf(path: str | Path, output_dir: str | Path) -> list[Path]:
    """Split a PDF into one file per page and return the created paths."""
    reader = PdfReader(str(path))
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    created: list[Path] = []
    stem = Path(path).stem
    for index, page in enumerate(reader.pages, start=1):
        writer = PdfWriter()
        writer.add_page(page)
        target = output_dir / f"{stem}-page-{index:02d}.pdf"
        with target.open("wb") as handle:
            writer.write(handle)
        created.append(target)
    return created


def describe(path: str | Path) -> dict[str, object]:
    """Return basic metadata for a PDF."""
    reader = PdfReader(str(path))
    info = reader.metadata or {}
    return {
        "path": str(path),
        "pages": len(reader.pages),
        "encrypted": reader.is_encrypted,
        "title": info.get("/Title"),
        "author": info.get("/Author"),
        "creator": info.get("/Creator"),
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Merge or split PDF files.")
    parser.add_argument("inputs", nargs="+", help="Input PDF file(s)")
    parser.add_argument("-o", "--output", default="merged.pdf", help="Output file or directory")
    parser.add_argument("--split", action="store_true", help="Split the first input into single pages")
    parser.add_argument("--info", action="store_true", help="Print metadata for the first input")
    parser.add_argument("--password", help="Password for encrypted input files")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.info:
        info = describe(args.inputs[0])
        for key, value in info.items():
            print(f"{key}: {value}")
        return 0

    if args.split:
        created = split_pdf(args.inputs[0], args.output)
        print(f"Split into {len(created)} page(s) in {args.output}")
        return 0

    output = merge_pdfs(args.inputs, args.output, password=args.password)
    pages = len(PdfReader(str(output)).pages)
    print(f"Merged {len(args.inputs)} file(s) into {output} ({pages} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())