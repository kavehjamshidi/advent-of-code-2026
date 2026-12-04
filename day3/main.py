## Goal: Count squares

from collections import Counter
from pathlib import Path
from typing import List

INPUT_PATH = Path(__file__).parent / "input.txt"


def load_input(path: Path) -> List[str]:
    result = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            result.append(line.strip())
    return result


def count_squares(input_map: List[str]) -> int:
    result = 0
    num_columns = len(input_map[0])
    num_rows = len(input_map)

    for i in range(num_rows):
        for j in range(num_columns):
            if input_map[i][j] == "#":
                for x in range(j + 1, num_columns):
                    if input_map[i][x] == "#":
                        distance = x - j
                        if (
                            i + distance < num_rows
                            and input_map[i + distance][x] == "#"
                            and input_map[i + distance][j] == "#"
                        ):
                            result += 1

    return result


def count_squares_including_rotations(input_map: List[str]) -> int:
    result = 0

    num_columns = len(input_map[0])
    num_rows = len(input_map)

    for i in range(num_rows):
        for j in range(num_columns):
            if input_map[i][j] == "#":
                A = (i, j)
                for y in range(i, num_rows):
                    for x in range(0, num_columns):
                        if y == i and x <= j:
                            continue

                        if input_map[y][x] == "#":
                            B = (y, x)
                            dx = x - j
                            dy = y - i

                            ## To rotate vector clockwise
                            # rotate x = - dy
                            # rotate y = dx
                            C = (y + dx, x - dy)
                            if (
                                0 <= y + dx < num_rows
                                and 0 <= x - dy < num_columns
                                and input_map[y + dx][x - dy] == "#"
                            ):
                                D = (i + dx, j - dy)
                                if (
                                    0 <= i + dx < num_rows
                                    and 0 <= j - dy < num_columns
                                    and input_map[i + dx][j - dy] == "#"
                                ):
                                    ## Ensure A is the top corner to avoid duplicates
                                    if min((A, B, C, D)) == A:
                                        result += 1

    return result


if __name__ == "__main__":
    input_map = load_input(INPUT_PATH)
    squares = count_squares(input_map=input_map)
    print(squares)

    squares_including_rotation = count_squares_including_rotations(input_map)
    print(squares_including_rotation)
