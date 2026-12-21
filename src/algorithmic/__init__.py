"""Алгоритмический мини-пакет."""
from .gcd import gcd_iterative, gcd_recursive
from .generators import (
    many_duplicates,
    nearly_sorted,
    random_list,
    reversed_list,
    sorted_list,
)
from .sorting import bubble_sort, merge_sort
from .stack import EmptyStackError, Stack

__all__ = [
    "EmptyStackError",
    "Stack",
    "bubble_sort",
    "gcd_iterative",
    "gcd_recursive",
    "many_duplicates",
    "merge_sort",
    "nearly_sorted",
    "random_list",
    "reversed_list",
    "sorted_list",
]
