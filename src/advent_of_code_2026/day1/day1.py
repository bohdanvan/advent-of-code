from typing import Counter, List, Tuple


def main() -> None:
    lines = read_input("src/advent_of_code_2026/day1/input.txt")

    print(f"1 -> {solve_part1(lines)}")
    print(f"2 -> {solve_part2(lines)}")


def solve_part1(input: List[str]) -> int:
    return solve(input, True)


def solve_part2(input: List[str]) -> int:
    return solve(input, False)

def solve(input: List[str], moreFirst: bool) -> int:
    ids = [int(n) for n in input]
    counter = Counter(ids)
    idToCount = list(counter.items())
    idToCount.sort(key=lambda x: x[1], reverse=moreFirst)
    return idToCount[0][0] * idToCount[1][0] * idToCount[2][0]


def parse(lines: List[str]) -> Tuple[List[int], List[int]]:
    (left, right) = map(list, zip(*(map(int, s.split()) for s in lines)))
    return (left, right)


def read_input(file_name: str) -> List[str]:
    with open(file_name) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
