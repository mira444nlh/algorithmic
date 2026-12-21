def _check(a, b):
    for x in (a, b):
        if isinstance(x, bool) or not isinstance(x, int):
            raise TypeError(
                f"gcd принимает только int, получено {type(x).__name__}"
            )

def gcd_recursive(a: int, b: int) -> int:
    """НОД рекурсивно."""
    _check(a, b)

    if b == 0:
        return abs(a)
    return gcd_recursive(b, a%b)

def gcd_iterative(a: int, b: int) -> int:
    """НОД итеративно."""
    _check(a, b)
    while b:
        a, b = b, a % b
    return abs(a)
