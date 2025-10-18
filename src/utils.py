from typing import Iterable


def _flatten_args(*args) -> Iterable[float]:
    """Allow unlimited positional args OR a single iterable (list/tuple)."""
    if len(args) == 1 and hasattr(args[0], "__iter__") and not isinstance(args[0], (str, bytes)):
        return args[0]
    return args


def add(*args):
    return sum(_flatten_args(*args))


def subtract(*args):
    nums = list(_flatten_args(*args))
    if not nums:
        return 0
    head, *tail = nums
    for n in tail:
        head -= n
    return head


def multiply(*args):
    nums = list(_flatten_args(*args))
    if not nums:
        return 0
    result = 1
    for n in nums:
        result *= n
    return result


def divide(*args):
    nums = list(_flatten_args(*args))
    if not nums:
        return 0
    head, *tail = nums
    for n in tail:
        head /= n
    return head
