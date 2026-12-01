"""Коды операций и порядок полей из спецификации УВМ."""

OP_BITS = 6
INSTRUCTION_SIZE = 5
WIDTH = {"reg": 3, "const": 17, "offset": 13, "addr": 21}
SPECS = {
    "LOAD": (39, ("reg", "const")),
    "READ": (55, ("offset", "reg", "reg")),
    "WRITE": (56, ("reg", "addr")),
    "ROL": (31, ("reg", "reg", "addr")),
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
