"""Tests for txt2md-cli."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from txt2md_cli.cli import convert_file, line_to_md


class TestLinesToMd(unittest.TestCase):
    def test_empty_line(self):
        self.assertEqual(line_to_md(""), "")
        self.assertEqual(line_to_md("   "), "")

    def test_heading_detection(self):
        self.assertEqual(line_to_md("INTRODUCTION"), "# Introduction")
        self.assertEqual(line_to_md("MY CHAPTER"), "# My Chapter")

    def test_no_heading_with_period(self):
        result = line_to_md("SOME.THING")
        self.assertNotStartsWith_hash(result)

    def test_bullet_list(self):
        self.assertEqual(line_to_md("- item one"), "- item one")
        self.assertEqual(line_to_md("* another"), "* another")

    def test_numbered_list(self):
        self.assertEqual(line_to_md("1. First"), "1. First")
        self.assertEqual(line_to_md("42. Answer"), "42. Answer")

    def test_inline_code(self):
        result = line_to_md("/usr/local/bin/python3")
        self.assertEqual(result, "`/usr/local/bin/python3`")

    def test_plain_paragraph(self):
        line = "This is a normal sentence with spaces."
        self.assertEqual(line_to_md(line), line)

    def assertNotStartsWith_hash(self, s):
        self.assertFalse(s.startswith("#"), f"Expected no heading, got: {s!r}")


class TestConvertFile(unittest.TestCase):
    def test_basic_conversion(self):
        with tempfile.TemporaryDirectory() as tmp:
            infile = os.path.join(tmp, "input.txt")
            outfile = os.path.join(tmp, "output.md")
            with open(infile, "w") as f:
                f.write("TITLE\n\nSome normal text here.\n- item\n")
            count = convert_file(infile, outfile)
            self.assertEqual(count, 4)
            with open(outfile) as f:
                content = f.read()
            self.assertIn("# Title", content)
            self.assertIn("- item", content)

    def test_missing_input_exits(self):
        with self.assertRaises(SystemExit):
            convert_file("/nonexistent/file.txt", "/tmp/out.md")


if __name__ == "__main__":
    unittest.main()
