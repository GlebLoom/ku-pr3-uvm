"""Разбор программы на языке ассемблера УВМ."""

import argparse
from pathlib import Path

from .isa import SPECS, WIDTH, encode


def operand(token, kind):
    """Переводит операнд в число и проверяет ширину поля."""
    if kind == "reg":
        if not token.lower().startswith("r"):
            raise ValueError(f"ожидался регистр, получено {token!r}")
        token = token[1:]
    try:
        value = int(token, 0)
    except ValueError as error:
        raise ValueError(f"неверная запись числа {token!r}") from error
    if not 0 <= value < (1 << WIDTH[kind]):
        raise ValueError(f"значение {value} не помещается в поле {kind}")
    return value


def parse_line(line):
    """Порядок чисел в кортеже совпадает с полями инструкции."""
    name, *tail = line.split(maxsplit=1)
    name = name.upper()
    if name not in SPECS:
        raise ValueError(f"неизвестная команда {name}")
    code, kinds = SPECS[name]
    args = tail[0].split(",") if tail else []
    if len(args) != len(kinds):
        raise ValueError(f"{name} ожидает {len(kinds)} операнда")
    values = [operand(arg.strip(), kind) for arg, kind in zip(args, kinds)]
    return (code, *values)


def parse(text):
    """Пропускает пустые строки и добавляет номер строки к ошибке."""
    program = []
    for number, line in enumerate(text.splitlines(), start=1):
        line = line.partition(";")[0].strip()
        if line:
            try:
                program.append(parse_line(line))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return program


def fields(command):
    return ", ".join(f"{key}={value}" for key, value in zip("ABCD", command))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("binary", type=Path)
    cli.add_argument("--test", action="store_true",
                     help="показать поля и байты")
    args = cli.parse_args()
    try:
        program = parse(args.source.read_text(encoding="utf-8"))
        binary = [encode(command) for command in program]
        args.binary.write_bytes(b"".join(binary))
        print(f"Команд: {len(program)}")
        if args.test:
            for command, data in zip(program, binary):
                row = ", ".join(f"0x{byte:02X}" for byte in data)
                print(f"{fields(command)} | {row}")
    except (OSError, ValueError) as error:
        cli.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
