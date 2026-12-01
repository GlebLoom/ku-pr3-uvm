"""Исполнение байткода УВМ и запись выбранного диапазона памяти."""

import argparse
from pathlib import Path

from .isa import INSTRUCTION_SIZE, SPECS, WIDTH, decode

WORD_BITS = 32
WORD_MASK = (1 << WORD_BITS) - 1
REGISTERS = 1 << WIDTH["reg"]
MEMORY_SIZE = 1 << WIDTH["addr"]
LOAD, READ, WRITE, ROL = (SPECS[name][0] for name in
                          ("LOAD", "READ", "WRITE", "ROL"))


def address(value):
    """Проверяет границы памяти и возвращает адрес."""
    if not 0 <= value < MEMORY_SIZE:
        raise ValueError(f"адрес вне памяти: {value}")
    return value


def rotate_left(value, count):
    """Циклически сдвигает 32-битное слово влево."""
    count %= WORD_BITS
    return ((value << count) | (value >> (WORD_BITS - count))) & WORD_MASK


def step(command, registers, memory):
    """Выполняет одну команду над регистрами и памятью данных."""
    code, *args = command
    if code == LOAD:
        reg, value = args
        registers[reg] = value
    elif code == READ:
        offset, base, dest = args
        index = address(registers[base] + offset)
        registers[dest] = memory.get(index, 0)
    elif code == WRITE:
        reg, dest = args
        memory[dest] = registers[reg]
    elif code == ROL:
        pointer, source, dest = args
        count = memory.get(address(registers[pointer]), 0)
        memory[dest] = rotate_left(registers[source], count)


def execute(binary):
    """Читает инструкции по пять байтов и возвращает память данных."""
    registers = [0] * REGISTERS
    memory = {}
    for offset in range(0, len(binary), INSTRUCTION_SIZE):
        chunk = binary[offset:offset + INSTRUCTION_SIZE]
        try:
            step(decode(chunk), registers, memory)
        except ValueError as error:
            raise ValueError(f"байт {offset}: {error}") from error
    return memory


def dump(memory, path, start, end):
    """Записывает в XML обе границы диапазона и все ячейки между ними."""
    address(start)
    address(end)
    if start > end:
        raise ValueError("начало диапазона больше конца")
    with path.open("w", encoding="utf-8") as out:
        out.write('<?xml version="1.0" encoding="utf-8"?>\n')
        out.write(f'<memory start="{start}" end="{end}">\n')
        for index in range(start, end + 1):
            value = memory.get(index, 0)
            out.write(f'  <cell address="{index}">{value}</cell>\n')
        out.write("</memory>\n")


def main():
    """Читает байткод и сохраняет дамп в указанный файл."""
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("binary", type=Path)
    cli.add_argument("xml", type=Path)
    cli.add_argument("start", type=int)
    cli.add_argument("end", type=int)
    args = cli.parse_args()
    try:
        memory = execute(args.binary.read_bytes())
        dump(memory, args.xml, args.start, args.end)
    except (OSError, ValueError) as error:
        cli.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
