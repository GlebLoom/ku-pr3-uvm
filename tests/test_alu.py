"""Циклический сдвиг и ошибки вычисляемых адресов."""

import unittest
from pathlib import Path

from src.vm import rotate_left
from tests.support import run_source

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class RotateTests(unittest.TestCase):
    def test_wraps_high_bit(self):
        self.assertEqual(rotate_left(0x80000001, 1), 3)
        self.assertEqual(rotate_left(0xffffffff, 7), 0xffffffff)

    def test_shift_modulo_word_size(self):
        for count, result in ((0, 9), (32, 9), (64, 9), (65, 18)):
            with self.subTest(count=count):
                self.assertEqual(rotate_left(9, count), result)

    def test_rotate_program(self):
        memory = run_source((EXAMPLES / "rotate.asm").read_text())
        self.assertEqual(memory, {12: 31, 13: 0x80000001})

    def test_computed_address_out_of_range(self):
        setup = (EXAMPLES / "rotate.asm").read_text()
        setup += "\nLOAD r0, 13\nREAD 0, r0, r1\n"
        for access in ("READ 4, r1, r3", "ROL r1, r0, 0"):
            with self.subTest(access=access), self.assertRaisesRegex(
                ValueError, "адрес вне памяти"
            ):
                run_source(setup + access)
