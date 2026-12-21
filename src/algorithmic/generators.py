import random


def _check_n(n: int) -> None:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должно быть int")
    if n < 0:
        raise ValueError("n должно быть >= 0")


def random_list(n: int, seed: int | None = None,
                low: int = -10_000, high: int = 10_000) -> list[int]:
    _check_n(n)
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(n)]


def sorted_list(n: int, seed: int | None = None) -> list[int]:
    return sorted(random_list(n, seed))


def reversed_list(n: int, seed: int | None = None) -> list[int]:
    return sorted(random_list(n, seed))[::-1]


def nearly_sorted(n: int, seed: int | None = None,
                  swap_fraction: float = 0.01) -> list[int]:
    _check_n(n)
    rng = random.Random(seed)
    data = sorted(random_list(n, seed))
    if n >= 2:
        for _ in range(max(1, int(n * swap_fraction))):
            i, j = rng.randrange(n), rng.randrange(n)
            data[i], data[j] = data[j], data[i]
    return data


def many_duplicates(n: int, seed: int | None = None,
                    distinct: int = 10) -> list[int]:
    _check_n(n)
    if distinct < 1:
        raise ValueError("distinct должно быть >= 1")
    rng = random.Random(seed)
    low = -(distinct // 2)
    return [rng.randint(low, low + distinct - 1) for _ in range(n)]


GENERATORS = {
    "random": random_list,
    "sorted": sorted_list,
    "reversed": reversed_list,
    "nearly_sorted": nearly_sorted,
    "duplicates": many_duplicates,
}
