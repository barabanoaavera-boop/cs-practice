import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    # Создаем таблицу нужной формы из чисел от 0 по порядку
    arr = np.arange(rows * columns).reshape(rows, columns)
    return arr.tolist()


def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    # Возвращаем прямоугольный фрагмент через срез
    arr = np.asarray(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    # В независимой копии заменяем срез на значение
    arr = np.asarray(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    # Умножаем матрицу на вектор через @
    A = np.asarray(matrix)
    v = np.asarray(vector)
    return (A @ v).tolist()


def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    A = np.asarray(left)
    B = np.asarray(right)
    return (A @ B).tolist()


def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.asarray(matrix)
    return arr.T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    A = np.asarray(matrix)
    b = np.asarray(vector)
    x = np.linalg.solve(A, b)
    return [round(float(val), 6) for val in x]


def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor)
    return arr.mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    p1 = np.asarray(first)
    p2 = np.asarray(second)
    dist = np.linalg.norm(p1 - p2)
    return round(float(dist), 6)
