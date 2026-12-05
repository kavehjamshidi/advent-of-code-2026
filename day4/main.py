## Goal: count minimum number of instructions to print barcode


from pathlib import Path
from typing import List

INPUT_PATH = Path(__file__).parent / "input.txt"


def load_input(path: Path) -> List[str]:
    result = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            result.append(line.strip())
    return result


def is_valid_length(barcode: str, length: int) -> bool:
    pattern = ["?"] * length

    for i in range(0, len(barcode), length):
        window = barcode[i : i + length]
        for j in range(len(window)):
            if window[j] == "?":
                continue
            if pattern[j] == "?" and window[j] != "?":
                pattern[j] = window[j]
            elif pattern[j] != "?" and window[j] != pattern[j]:
                return False

    return True


def calculate_minimum_instructions(barcodes: List[str]) -> int:
    result = 0

    for barcode in barcodes:
        for length in range(1, len(barcode) + 1):
            if is_valid_length(barcode=barcode, length=length):
                result += length
                break

    return result


if __name__ == "__main__":
    barcodes = load_input(path=INPUT_PATH)
    print(calculate_minimum_instructions(barcodes=barcodes))

    flattened_barcode = "".join(barcodes)
    print(calculate_minimum_instructions(barcodes=[flattened_barcode]))
