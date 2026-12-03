import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:

    arr = np.arange(rows * columns).reshape(rows, columns)
    return arr.tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    result_array = np.array(left) @ np.array(right)
    return result_array.tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.array(matrix).T.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    solution = np.linalg.solve(np.array(matrix), np.array(vector))
    # Округляем до шести знаков, как требует условие
    return [round(float(x), 6) for x in solution]

def tensor_channel_mean(tensor: list) -> list:
    arr = np.array(tensor)
    mean_arr = arr.mean(axis=-1)
    return mean_arr.tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    dist = np.linalg.norm(np.array(first) - np.array(second))
    return round(float(dist), 6)

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_mat = np.array(matrix)
    arr_vec = np.array(vector)
    result = arr_mat @ arr_vec
    return result.tolist()
