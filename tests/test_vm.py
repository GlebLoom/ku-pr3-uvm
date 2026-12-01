"""Память данных, границы адресов и повреждённый байткод."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from src.assembler import parse
from src.isa import decode, encode
from src.vm import MEMORY_SIZE, dump, execute

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def run_source(text):
    """Собирает программу и исполняет именно полученный байткод."""
    return execute(b"".join(encode(cmd) for cmd in parse(text)))


class MachineTests(unittest.TestCase):
    def test_copy_array(self):
        memory = run_source((EXAMPLES / "copy.asm").read_text())
        for base in (30, 40):
            self.assertEqual([memory[base + i] for i in range(3)], [7, 0, 11])

    def test_empty_memory_and_last_cell(self):
        memory = run_source("READ 0, r0, r1\nWRITE r1, 0x1fffff")
        self.assertEqual(memory, {MEMORY_SIZE - 1: 0})
        self.assertEqual(execute(b""), {})

    def test_unknown_truncated_and_reserved_bits(self):
        for binary in (bytes(5), b"\x27", bytes.fromhex("27 00 00 00 80")):
            with self.subTest(binary=binary), self.assertRaises(ValueError):
                execute(binary)

    def test_round_trip(self):
        for line in ("LOAD r7, 131071", "READ 8191, r7, r7",
                     "WRITE r7, 2097151", "ROL r7, r7, 2097151"):
            command = parse(line)[0]
            self.assertEqual(decode(encode(command)), command)

    def test_inclusive_dump_and_zero_cells(self):
        with TemporaryDirectory() as folder:
            xml = Path(folder) / "dump.xml"
            dump({7: 4}, xml, 6, 8)
            root = ElementTree.parse(xml).getroot()
            rows = [(int(c.get("address")), int(c.text)) for c in root]
            self.assertEqual(rows, [(6, 0), (7, 4), (8, 0)])

    def test_invalid_ranges(self):
        for bounds in ((-1, 0), (0, MEMORY_SIZE), (3, 2)):
            with self.subTest(bounds=bounds), self.assertRaises(ValueError):
                dump({}, None, *bounds)
