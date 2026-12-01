"""Проверки разбора команд и ошибок во входном тексте."""

import unittest
from pathlib import Path

from src.assembler import fields, parse

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
COMMANDS = [(39, 1, 197), (55, 376, 6, 0), (56, 0, 807), (31, 2, 1, 958)]


class ParserTests(unittest.TestCase):
    def test_specification_fields(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        self.assertEqual(parse(source), COMMANDS)
        self.assertEqual(fields(COMMANDS[1]), "A=55, B=376, C=6, D=0")

    def test_comments_spaces_and_hex(self):
        source = " ; тест\n load R7, 0x12 ; число"
        self.assertEqual(parse(source), [(39, 7, 18)])

    def test_errors_show_line_number(self):
        for line in ("BAD r0", "LOAD r1", "LOAD 1, 1", "LOAD r8, 0",
                     "LOAD r1, 131072", "WRITE r0, -1", "READ , r0, r1",
                     "LOAD r1, abc"):
            with self.subTest(line=line), self.assertRaisesRegex(
                ValueError, "строка 2"
            ):
                parse("\n" + line)
