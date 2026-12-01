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
