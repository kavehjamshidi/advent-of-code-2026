## Goal: find most common three numbers. Input file must be provided and it is not committed in git.

from collections import Counter
from pathlib import Path
from typing import List


INPUT_PATH = Path(__file__).parent / "input.txt"

def load_input(path: Path) -> List[int]:
    result = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            result.append(int(line.strip()))
    return result


def sort_by_count(nums: List[int]) -> List[int]:
    counter = Counter(nums)
    sorted_tuples = sorted(counter.items(), key=lambda x: x[1])
    return [item[0] for item in sorted_tuples]
    


if __name__ == "__main__":
    input = load_input(path=INPUT_PATH)
    sorted_data = sort_by_count(nums=input)
    print(f"Least common: {sorted_data[0] * sorted_data[1] * sorted_data[2]}")
    print(f"Most common: {sorted_data[-1] * sorted_data[-2] * sorted_data[-3]}")
