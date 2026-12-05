import tempfile
import unittest
from pathlib import Path

from pypdf import PdfReader, PdfWriter

from pdf_merger import describe, merge_pdfs, split_pdf


def make_pdf(path: Path, pages: int) -> Path:
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width=200, height=200)
    with path.open("wb") as handle:
        writer.write(handle)
    return path


class PdfMergerTests(unittest.TestCase):
    def test_merges_pages_in_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            first = make_pdf(tmp / "first.pdf", 2)
            second = make_pdf(tmp / "second.pdf", 3)

            output = merge_pdfs([first, second], tmp / "merged.pdf")

            self.assertTrue(output.exists())
            self.assertEqual(len(PdfReader(str(output)).pages), 5)

    def test_split_writes_one_file_per_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            source = make_pdf(tmp / "source.pdf", 3)

            created = split_pdf(source, tmp / "pages")

            self.assertEqual(len(created), 3)
            for path in created:
                self.assertEqual(len(PdfReader(str(path)).pages), 1)

    def test_describe_reports_page_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = make_pdf(Path(tmp) / "source.pdf", 4)
            info = describe(source)
            self.assertEqual(info["pages"], 4)
            self.assertFalse(info["encrypted"])

    def test_missing_input_raises(self):
        with self.assertRaises(FileNotFoundError):
            merge_pdfs(["does-not-exist.pdf"], "out.pdf")


if __name__ == "__main__":
    unittest.main()