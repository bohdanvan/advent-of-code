from typing import NamedTuple


class PassInput(NamedTuple):
    seed: str
    passStart: int
    passLength: int


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day8/input.txt")

    print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


def solvePart1(input: list[str]) -> str:
    passInput = parse(input)
    return solve(passInput)


def solvePart2(input: list[str]) -> str:
    passInput = parse(input)
    passInput = PassInput(
        seed=passInput.seed,
        passStart=passInput.passStart + 100000000000000,
        passLength=passInput.passLength,
    )
    return solve(passInput)


def solve(passInput: PassInput) -> str:
    seed, passStart, passLength = passInput

    res = []
    for i in range(passStart, passStart + passLength):
        res.append(findLetter(seed, i))

    return "".join(res)


def findLetter(seed: str, idx: int) -> str:
    while idx > len(seed):
        iteration = binSearchIteration(idx - len(seed))
        lengthBefore = len(seed) + (iteration - 1) * iteration // 2
        idxInNewIteration = idx - lengthBefore
        prevIdx = 2 * iteration - idxInNewIteration
        idx = prevIdx
    return seed[idx - 1]


def binSearchIteration(extraLength: int) -> int:
    lo = 1
    hi = extraLength
    while lo < hi:
        mid = (lo + hi) // 2
        val = (mid + 1) * mid // 2
        if val < extraLength:
            lo = mid + 1
        elif val > extraLength:
            hi = mid
        else:
            return mid
    return lo


def parse(input: list[str]) -> PassInput:
    return PassInput(
        seed=input[0].removeprefix("Seed: "),
        passStart=int(input[1].removeprefix("Password start: ")),
        passLength=int(input[2].removeprefix("Password length: ")),
    )


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
