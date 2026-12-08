def main() -> None:
    lines = readInput("src/advent_of_code_2026/day_/input.txt")

    print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


def solvePart1(input: list[str]) -> int:
    return 0


def solvePart2(input: list[str]) -> int:
    return 0


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
