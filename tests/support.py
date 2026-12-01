"""Сборка и запуск текстовой программы в тестах."""

from src.assembler import parse
from src.isa import encode
from src.vm import execute


def run_source(text):
    """Собирает программу и исполняет именно полученный байткод."""
    return execute(b"".join(encode(cmd) for cmd in parse(text)))
