## Goal: find distance travel of the robot

from collections import Counter
from pathlib import Path

INPUT_PATH = Path(__file__).parent / "input.txt"
ROAD_PATTERN = "roygbv"


def load_input(path: Path) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return file.readline()


def calculate_distance(program: str) -> int:
    pattern_index_map = {color: index for index, color in enumerate(ROAD_PATTERN)}

    result = 0
    current_position = 0

    for color in program:
        target_position = pattern_index_map[color]
        if target_position == current_position:
            result += len(ROAD_PATTERN)
        elif target_position > current_position:
            result += target_position - current_position
        else:
            result += target_position + len(ROAD_PATTERN) - current_position

        current_position = target_position

    return result


def calculate_distance_with_rearrange(program: str) -> int:
    desired_order = ROAD_PATTERN[0] + ROAD_PATTERN[::-1][:-1]
    desired_order_index_map = {
        color: index for index, color in enumerate(desired_order)
    }
    sorted_program = "".join(sorted(program, key=lambda x: desired_order_index_map[x]))
    return calculate_distance(sorted_program)


if __name__ == "__main__":
    robot_program = load_input(path=INPUT_PATH)
    distance = calculate_distance(program=robot_program)
    print(distance)

    distance_with_rearrange = calculate_distance_with_rearrange(program=robot_program)
    print(distance_with_rearrange)
