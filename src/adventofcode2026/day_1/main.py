from functools import reduce
import sys
from pathlib import Path
from collections import defaultdict


class AdventOfCodeError(Exception):
    pass


def _parse_num(item: str) -> int:
    try:
        return int(item.strip())
    except ValueError:
        raise AdventOfCodeError(f"Could not parse item {item} as a number")


def _get_puzzle_input() -> list[int]:
    input = Path(__file__).parents[0] / Path("./input.txt")
    return [_parse_num(line.rstrip()) for line in input.read_text().splitlines()]


def _create_freq_map(items: list[int]) -> dict[int, int]:
    freq_map: dict[int, int] = {}
    for item in items:
        freq_map.setdefault(item, 0)
        freq_map[item] += 1
    return freq_map


def main():
    input = _get_puzzle_input()
    grouped = defaultdict(list)
    freq_map = _create_freq_map(input)
    for item, count in freq_map.items():
        grouped[count].append(item)

    result = [
        item
        for count in sorted(grouped.keys(), reverse=True)
        for item in grouped[count]
    ]
    multiply = lambda x, y: x * y
    print(reduce(multiply, result[:3]))

    # part 2
    result_reversed = [
        item
        for count in sorted(grouped.keys(), reverse=False)
        for item in grouped[count]
    ]
    print(reduce(multiply, result_reversed[:3]))


if __name__ == "__main__":
    sys.exit(main())
