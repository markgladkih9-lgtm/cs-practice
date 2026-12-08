Python 3.13.3 (v3.13.3:6280bb54784, Apr  8 2025, 10:47:54) [Clang 15.0.0 (clang-1500.3.9.4)] on darwin
Enter "help" below or click "Help" above for more information.
>>> 
..def count_by_extension(paths: list[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for path in paths:
        filename = path.rsplit("/", 1)[-1]
        if "." in filename:
            ext = filename.rsplit(".", 1)[-1].lower()
        else:
            ext = ""
        counts[ext] = counts.get(ext, 0) + 1
    return counts


def deepest_path(paths: list[str]) -> str:
    if not paths:
        return ""
    return min(paths, key=lambda p: (-p.count("/"), p))


def human_size(n_bytes: int) -> str:
    if n_bytes < 1024:
        return f"{n_bytes} Б"
    
    units = ["КБ", "МБ", "ГБ", "ТБ"]
    size = float(n_bytes)
    for unit in units:
        size /= 1024.0
        if size < 1024.0 or unit == "ТБ":
            return f"{size:.1f} {unit}"
    return f"{size:.1f} ТБ"
