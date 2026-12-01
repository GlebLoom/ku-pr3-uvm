; Исходный массив M[30..32] = [7, 0, 11].
LOAD r0, 7
WRITE r0, 30
LOAD r0, 0
WRITE r0, 31
LOAD r0, 11
WRITE r0, 32

; Копия в M[40..42]. Регистр r1 хранит базовый адрес.
LOAD r1, 30
READ 0, r1, r2
WRITE r2, 40
READ 1, r1, r2
WRITE r2, 41
READ 2, r1, r2
WRITE r2, 42
