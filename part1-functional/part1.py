"""
Part 1: Functional Programming - Remove Duplicates
Author: Junyan Dai

Implements a pure function that removes duplicate elements from a list
while preserving the original order of first occurrences.

Run with:
    python3 part1.py
"""

from typing import Iterable, TypeVar, Callable, List, Any

T = TypeVar("T")


def remove_duplicates(items: Iterable[T], key: Callable[[T], Any] | None = None) -> List[T]:
    """
    Return a new list with duplicates removed, preserving the first occurrence order.

    Args:
        items: Iterable of elements (e.g., list, tuple).
        key: Optional function applied to each element for comparison.
             Useful for case-insensitive or custom deduplication.

    Returns:
        A new list containing unique elements in original order.
    """
    seen = set()
    result = []

    for item in items:
        value = key(item) if key else item
        if value not in seen:
            seen.add(value)
            result.append(item)

    return result


if __name__ == "__main__":
    # Example runs
    print(remove_duplicates([1, 2, 3, 2, 4, 1, 5]))          # [1, 2, 3, 4, 5]
    print(remove_duplicates([1, 1, 1]))                      # [1]
    print(remove_duplicates([]))                             # []
    print(remove_duplicates(["A", "a", "B"], key=str.lower)) # ['A', 'B']
