"""Сверка байтов и размеров команд с методичкой."""

import unittest
from pathlib import Path

from src.assembler import parse
from src.isa import encode

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "spec.asm"
EXPECTED = [
    "67 8a 01 00 00",
    "37 5e 30 00 00",
    "38 4e 06 00 00",
    "9f e2 3b 00 00",
]


class BinaryTests(unittest.TestCase):
    def test_reference_bytes(self):
        for command, expected in zip(parse(EXAMPLE.read_text()), EXPECTED):
            with self.subTest(command=command):
                self.assertEqual(encode(command), bytes.fromhex(expected))

    def test_fifth_byte_is_used(self):
        command = parse("ROL r7, r7, 0x1fffff")[0]
        self.assertEqual(encode(command), bytes.fromhex("df ff ff ff 01"))
