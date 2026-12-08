

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    return np.asarray(matrix).T.tolist()


def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    res = np.linalg.solve(np.asarray(matrix, dtype=float), np.asarray(vector, dtype=float))
    return np.round(res, 6).tolist()


def tensor_channel_mean(tensor: list) -> list:
    return np.asarray(tensor, dtype=float).mean(axis=-1).tolist()


def point_distance(first: list[float], second: list[float]) -> float:
    dist = np.linalg.norm(np.asarray(first, dtype=float) - np.asarray(second, dtype=float))
    return round(float(dist), 6)
