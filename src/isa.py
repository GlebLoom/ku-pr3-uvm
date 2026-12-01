"""Коды операций и порядок полей из спецификации УВМ."""

OP_BITS = 6
INSTRUCTION_SIZE = 5
WIDTH = {"reg": 3, "const": 17, "offset": 13, "addr": 21}
LOAD = 39
READ = 55
WRITE = 56
ROL = 31

SPECS = {
    "LOAD": (LOAD, ("reg", "const")),
    "READ": (READ, ("offset", "reg", "reg")),
    "WRITE": (WRITE, ("reg", "addr")),
    "ROL": (ROL, ("reg", "reg", "addr")),
}

BY_OPCODE = {code: kinds for code, kinds in SPECS.values()}


def encode(command):
    """Упаковывает поля команды в пять байтов младшим байтом вперёд."""
    code, *values = command
    word = code
    offset = OP_BITS
    for value, kind in zip(values, BY_OPCODE[code]):
        word |= value << offset
        offset += WIDTH[kind]
    return word.to_bytes(INSTRUCTION_SIZE, "little")


def decode(data):
    """Извлекает поля команды и проверяет её служебные биты."""
    if len(data) != INSTRUCTION_SIZE:
        raise ValueError("неполная команда")
    word = int.from_bytes(data, "little")
    code = word & ((1 << OP_BITS) - 1)
    if code not in BY_OPCODE:
        raise ValueError(f"неизвестный код операции {code}")
    word >>= OP_BITS
    values = []
    for kind in BY_OPCODE[code]:
        width = WIDTH[kind]
        values.append(word & ((1 << width) - 1))
        word >>= width
    if word:
        raise ValueError("ненулевые резервные биты")
    return (code, *values)
