"""Сквозные проверки двух CLI, примеров и итогового XML."""

import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
ANSWERS = [
    [2, 8, 24, 64, 160, 384, 896],
    [2147483648, 1, 2147483649, 1, 1, 7, 0],
    [0, 18, 40, 240, 8, 62, 4294836227],
]
COUNTS = [
    [1, 2, 3, 4, 5, 6, 7],
    [31, 31, 31, 16, 32, 0, 9],
    [64, 33, 34, 36, 63, 65, 17],
]


def cli(folder, *args):
    """Запускает обычную команду проекта во временной рабочей папке."""
    return subprocess.run(
        [str(ROOT / "run.sh"), *map(str, args)], cwd=folder,
        capture_output=True, text=True, check=False,
    )


class VectorTests(unittest.TestCase):
    def test_three_vector_programs(self):
        for number, answer in enumerate(ANSWERS, start=1):
            with self.subTest(number=number), TemporaryDirectory() as folder:
                source = ROOT / "examples" / f"vector{number}.asm"
                build = cli(folder, "asm", source, "program.bin")
                self.assertEqual(build.returncode, 0, build.stderr)
                self.assertEqual(build.stdout.strip(), "Команд: 50")
                run = cli(folder, "vm", "program.bin", "dump.xml", 100, 206)
                self.assertEqual(run.returncode, 0, run.stderr)
                root = ElementTree.parse(Path(folder) / "dump.xml").getroot()
                data = {int(c.get("address")): int(c.text) for c in root}
                self.assertEqual([data[i] for i in range(100, 107)], answer)
                shifts = [data[i] for i in range(200, 207)]
                self.assertEqual(shifts, COUNTS[number - 1])

    def test_bad_input_preserves_output(self):
        with TemporaryDirectory() as folder:
            source = Path(folder) / "bad.asm"
            target = Path(folder) / "test.bin"
            source.write_text("LOAD r8, 0")
            target.write_bytes(b"saved")
            run = cli(folder, "asm", source, target)
            self.assertNotEqual(run.returncode, 0)
            self.assertIn("строка 1", run.stderr)
            self.assertEqual(target.read_bytes(), b"saved")
