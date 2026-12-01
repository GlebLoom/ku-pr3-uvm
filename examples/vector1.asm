; Первый вектор: M[100..106]. Второй вектор: M[200..206].
LOAD r3, 1
WRITE r3, 100
LOAD r3, 2
WRITE r3, 101
LOAD r3, 3
WRITE r3, 102
LOAD r3, 4
WRITE r3, 103
LOAD r3, 5
WRITE r3, 104
LOAD r3, 6
WRITE r3, 105
LOAD r3, 7
WRITE r3, 106

LOAD r3, 1
WRITE r3, 200
LOAD r3, 2
WRITE r3, 201
LOAD r3, 3
WRITE r3, 202
LOAD r3, 4
WRITE r3, 203
LOAD r3, 5
WRITE r3, 204
LOAD r3, 6
WRITE r3, 205
LOAD r3, 7
WRITE r3, 206

; Записываем результат на место элемента первого вектора.
LOAD r0, 100
READ 0, r0, r1
LOAD r2, 200
ROL r2, r1, 100
READ 1, r0, r1
LOAD r2, 201
ROL r2, r1, 101
READ 2, r0, r1
LOAD r2, 202
ROL r2, r1, 102
READ 3, r0, r1
LOAD r2, 203
ROL r2, r1, 103
READ 4, r0, r1
LOAD r2, 204
ROL r2, r1, 104
READ 5, r0, r1
LOAD r2, 205
ROL r2, r1, 105
READ 6, r0, r1
LOAD r2, 206
ROL r2, r1, 106
