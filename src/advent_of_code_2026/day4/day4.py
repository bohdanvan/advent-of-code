def main() -> None:
    lines = read_input("src/advent_of_code_2026/day4/input.txt")

    print(f"1 -> {solve_part1(lines)}")
    print(f"2 -> {solve_part2(lines)}")


def solve_part1(input: list[str]) -> int:
    return sum(solve(s) for s in input)


def solve(s: str) -> int:
    for length in range(1, len(s) + 1):
        if verify(s, length):
            return length

    return 0


def solve_part2(input: list[str]) -> int:
    s = "".join(input)
    return solve(s)


def verify(s: int, length: int) -> bool:
    template = list(s[0:length])

    for i in range(len(s)):
        template = s[i]

        for j in range(i + length, len(s), length):
            if template != "?" and s[j] != "?" and s[j] != template:
                return False

            if template == "?" and s[i] != "?":
                template = s[i]

    return True


def read_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
