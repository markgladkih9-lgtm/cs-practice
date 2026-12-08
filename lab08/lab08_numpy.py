import numpy as np

# Задание 1. Создание векторов и матриц
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=int)
unknown_table = np.full((2, 3), -1)
identity = np.eye(3)

print("--- Задание 1 ---")
print("hours:", hours)
print("shape:", hours.shape, "ndim:", hours.ndim, "size:", hours.size, "dtype:", hours.dtype)

# Задание 2. Индексы и срезы в векторе
print("\n--- Задание 2 ---")
print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])

# Задание 3. Строки и столбцы таблицы
temperatures = np.array((
    (12, 14, 13, 15),
    (11, 13, 16, 17),
    (10, 12, 15, 18),
))

print("\n--- Задание 3 ---")
print("Форма:", temperatures.shape, "Измерений:", temperatures.ndim, "Элементов:", temperatures.size)
print("Вторая строка, третий столбец:", temperatures[1, 2])
print("Первая строка:", temperatures[0])
print("Последний столбец:", temperatures[:, -1])
print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])
central = temperatures[:2, 1:3]
print("Центральный фрагмент 2x2:\n", central)
print("Форма центрального фрагмента:", central.shape)

# Задание 4. Прямоугольные срезы
matrix = np.arange(1, 26).reshape(5, 5)

print("\n--- Задание 4 ---")
part1 = matrix[:3]
print("Первые три строки:\n", part1, "\nshape:", part1.shape)

part2 = matrix[-2:]
print("Последние две строки:\n", part2, "\nshape:", part2.shape)

part3 = matrix[:, :2]
print("Первые два столбца:\n", part3, "\nshape:", part3.shape)

part4 = matrix[1:4, 2:5]
print("Строки 1-3, столбцы 2-4:\n", part4, "\nshape:", part4.shape)

part5 = matrix[-2:, -2:]
print("Правый нижний блок 2x2:\n", part5, "\nshape:", part5.shape)

# Задание 5. Изменение массива с помощью срезов
print("\n--- Задание 5 ---")
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[1::2] = -1
# Метод .copy() создаёт независимую копию массива в памяти.
# Без .copy() обычное присваивание (changed_hours = hours) создало бы лишь ссылку
# на тот же объект, и изменения через срезы испортили бы исходный массив hours.
print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100
print("changed_matrix:\n", changed_matrix)
print("исходная matrix:\n", matrix)

# Задание 6. Изменение формы
print("\n--- Задание 6 ---")
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T
print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)
# reshape(3, 4) работает, потому что общее число элементов совпадает: 3 * 4 = 12.
# reshape(5, 3) вызовет ошибку ValueError, так как для формы (5, 3) требуется 5 * 3 = 15 элементов,
# а в исходном массиве numbers их только 12.
