import re

from utils.utils import benchmark


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day11/input.txt")

    print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


@benchmark
def solvePart1(instructions: list[str]) -> int:
    acc = 2026
    for instruction in instructions:
        acc = eval(instruction, acc)
    return acc


@benchmark
def solvePart2(instructions: list[str]) -> int:
    accOutputRanges = [(2026, 2026)]
    for instruction in reversed(instructions):
        accOutputRanges = evalReversedMultipleRanges(instruction, accOutputRanges)
    return sum(accOutput[1] - accOutput[0] + 1 for accOutput in accOutputRanges)


def evalReversedMultipleRanges(
    instruction: str, accOutputRanges: list[tuple[int, int]]
) -> list[tuple[int, int]]:
    newAccOutputRanges = []
    for accOutput in accOutputRanges:
        accInputs = evalReversedRange(instruction, accOutput)
        newAccOutputRanges.extend(accInputs)
    return joinRanges(newAccOutputRanges)


def evalReversedRange(
    instruction: str, accOutput: tuple[int, int]
) -> list[tuple[int, int]]:
    plusMatch = re.search(r"acc = acc \+ ([-]?\d*)", instruction)
    minusMatch = re.search(r"acc = ([-]?\d*) \- acc", instruction)
    ifLessMatch = re.search(r"if acc < ([-]?\d*)", instruction)
    ifMoreMatch = re.search(r"if acc > ([-]?\d*)", instruction)

    accInput = None
    if plusMatch:
        arg = int(plusMatch.group(1))
        accInput = (accOutput[0] - arg, accOutput[1] - arg)

    if minusMatch:
        arg = int(minusMatch.group(1))
        accInput = (arg - accOutput[1], arg - accOutput[0])

    if accInput is None:
        raise ValueError(f"Can't parse: {instruction}")

    if ifLessMatch:
        accInputs = []
        arg = int(ifLessMatch.group(1))
        if accInput[0] < arg:
            accInputs.append((accInput[0], min(accInput[1], arg - 1)))
        if accOutput[1] >= arg:
            accInputs.append((max(accOutput[0], arg), accOutput[1]))

        return accInputs

    if ifMoreMatch:
        accInputs = []
        arg = int(ifMoreMatch.group(1))
        if accInput[1] > arg:
            accInputs.append((max(accInput[0], arg - 1), accInput[1]))
        if accOutput[0] <= arg:
            accInputs.append((accOutput[0], min(accOutput[1], arg)))

        return accInputs

    return [accInput]


def joinRanges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ranges.sort()
    joinedRanges = [ranges[0]]
    for i in range(1, len(ranges)):
        currRange = ranges[i]
        prevRange = joinedRanges[-1]

        if prevRange[1] + 1 >= currRange[0]:
            joinedRanges.pop()
            joinedRanges.append((prevRange[0], max(prevRange[1], currRange[1])))
        else:
            joinedRanges.append(currRange)

    return joinedRanges


def eval(instruction: str, acc: int) -> int:
    plusMatch = re.search(r"acc = acc \+ ([-]?\d*)", instruction)
    minusMatch = re.search(r"acc = ([-]?\d*) \- acc", instruction)
    ifLessMatch = re.search(r"if acc < ([-]?\d*)", instruction)
    ifMoreMatch = re.search(r"if acc > ([-]?\d*)", instruction)

    if ifLessMatch:
        arg = int(ifLessMatch.group(1))
        if acc >= arg:
            return acc

    if ifMoreMatch:
        arg = int(ifMoreMatch.group(1))
        if acc <= arg:
            return acc

    if plusMatch:
        arg = int(plusMatch.group(1))
        return acc + arg

    if minusMatch:
        arg = int(minusMatch.group(1))
        return arg - acc

    raise ValueError(f"Can't parse: {instruction}")


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
