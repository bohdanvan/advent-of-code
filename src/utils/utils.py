import datetime
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")

def benchmark(function):
    name = function.__name__
    counter = [0]
    
    def wrapper(*args, **kwargs):
        counter[0] += 1
        
        start = datetime.datetime.now()
        res = function(*args, **kwargs)
        end = datetime.datetime.now()
        
        print(f"{name} ({counter[0]}): {end - start}")
        return res
    return wrapper

def split_to_chunks(list: list[T], chunk_size: int) -> list[list[T]]:
    return [list[i : i + chunk_size] for i in range(0, len(list), chunk_size)]


def flatten(list: list[list[T]]) -> list[T]:
    return [item for sublist in list for item in sublist]


def create_array(size: int, filler: T) -> list[T]:
    return [filler for i in range(size)]


def create_matrix(rows: int, cols: int, filler: T) -> list[list[T]]:
    return [[filler for j in range(cols)] for i in range(rows)]


def create_3d_grid(
    x_size: int, y_size: int, z_size: int, filler: T
) -> list[list[list[T]]]:
    return [
        [[filler for k in range(z_size)] for j in range(y_size)] for i in range(x_size)
    ]


def deep_copy_matrix(matrix: list[list[T]]) -> list[list[T]]:
    return [row.copy() for row in matrix]


def split_list(list: list[T], separator: T) -> list[list[T]]:
    sep_idxs: list[int] = (
        [-1] + [idx for idx, s in enumerate(list) if s == separator] + [len(list)]
    )
    res: list[list[T]] = []
    for i in range(len(sep_idxs) - 1):
        res.append(list[sep_idxs[i] + 1 : sep_idxs[i + 1]])
    return res


def bin_search(a: list[T], verify_func: Callable[[T], bool]) -> T:
    lo = 0
    hi = len(a) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if verify_func(a[mid]):
            hi = mid
        else:
            lo = mid + 1
    return a[lo]

# similar to bisect_left from bisect module
def bisect_left_lambda(a: list[T], lo=0, hi=None, verifier=None) -> int:
    if not verifier:
        raise ValueError("Undefined verifier")

    if lo < 0:
        raise ValueError("lo must be non-negative")
    if hi is None:
        hi = len(a)

    while lo < hi:
        mid = (lo + hi) // 2
        if verifier(mid):
            lo = mid + 1
        else:
            hi = mid

    return lo
