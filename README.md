# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), written in Python.

## Structure

Each day has its own directory containing the solution:

```
day1/
├── main.py      # solution
└── input.txt    # local puzzle input (not committed)
```

Puzzle inputs and puzzle text are intentionally **not** committed, per
[Advent of Code's request](https://adventofcode.com/about). To run a
solution, save your own input as `input.txt` in that day's directory.

## Running

No third-party dependencies — Python 3.9+ is enough.

```sh
python3 day1/main.py
```

## Progress

| Day | Part 1 | Part 2 | Notes |
|----:|:------:|:------:|-------|
| 1   | ✅     | ✅     | Frequency count: product of the three least/most common values |
| 2   | ✅     | ✅     | Robot distance along the color road, before and after rearranging |
| 3   | ✅     | ✅     | Count squares on a grid: axis-aligned, then including rotated ones |
| 4   | ✅     | ✅     | Shortest repeating barcode pattern, per barcode and for the concatenated input |

## License

The solution code in this repository is released under the MIT License.

This repository is not affiliated with or endorsed by Advent of Code.
Puzzles, code, and design are © [Eric Wastl](https://was.tl/) — see
[adventofcode.com](https://adventofcode.com).
