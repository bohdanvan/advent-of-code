from abc import abstractmethod

# Operations

class Operation:
    @abstractmethod
    def execute(self, val: int) -> int:
        pass


class AppendOperation(Operation):
    def __init__(self, digit: int):
        self.digit = digit

    def execute(self, val: int) -> int:
        return val * 10 + self.digit


class MultiplyOperation(Operation):
    def __init__(self, digit: int):
        self.digit = digit

    def execute(self, val: int) -> int:
        return val * self.digit


class DivideOperation(Operation):
    def __init__(self, digit: int):
        self.digit = digit

    def execute(self, val: int) -> int:
        return val // self.digit


class ReplaceOperation(Operation):
    def __init__(self, fromDigit: int, toDigit: int):
        self.fromDigit = str(fromDigit)
        self.toDigit = str(toDigit)

    def execute(self, val: int) -> int:
        return int(str(val).replace(self.fromDigit, self.toDigit))


class OctOperation(Operation):
    def execute(self, val: int) -> int:
        if val == 0:
            return 0
        return int(oct(val).lstrip("0o"))


class RemoveOperation(Operation):
    def execute(self, val: int) -> int:
        return val // 10

# Execution

def main() -> None:
    lines = read_input("src/advent_of_code_2026/day5/input.txt")

    print(f"1 -> {solve_part1(lines)}")
    print(f"2 -> {solve_part2(lines)}")


def solve_part1(input: list[str]) -> int:
    ops = parseOps(input[0])
    visited = {0}

    candidates = {0}
    for _ in range(3):
        nextCandidates = set()

        for val in candidates:
            nextVals = [
                val for val in (op.execute(val) for op in ops) if val not in visited
            ]
            nextCandidates.update(nextVals)
            visited.update(nextVals)

        candidates = nextCandidates

    return sum(visited)


def solve_part2(input: list[str]) -> int:
    ops = parseOps(input[0])
    visited = {0}

    candidates = {0}
    while candidates:
        nextCandidates = set()

        for val in candidates:
            nextVals = [
                val for val in (op.execute(val) for op in ops) if val not in visited and val < 10000
            ]
            nextCandidates.update(nextVals)
            visited.update(nextVals)

        candidates = nextCandidates

    return sum(visited)


def parseOps(s: str) -> list[Operation]:
    return list(map(parseOp, s.split(" ")))


def parseOp(s: str) -> Operation:
    opStr = s.lstrip("[").rstrip("]")
    if opStr.isdigit():
        return AppendOperation(int(opStr))

    if opStr.startswith("*"):
        return MultiplyOperation(int(opStr.lstrip("*")))

    if opStr.startswith("/"):
        return DivideOperation(int(opStr.lstrip("/")))

    if "->" in opStr:
        parts = opStr.split("->")
        return ReplaceOperation(int(parts[0]), int(parts[1]))

    if opStr == "oct":
        return OctOperation()

    if opStr == "bksp":
        return RemoveOperation()

    raise ValueError(f"Unsupported operation: {s}")


def read_input(file_name: str) -> list[str]:
    with open(file_name) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
