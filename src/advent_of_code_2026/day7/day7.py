from collections import defaultdict, deque
import re
from abc import abstractmethod
from typing import NamedTuple
from unionfind import unionfind


class Coord(NamedTuple):
    x: int
    y: int


class InstructionNode:
    @abstractmethod
    def execute(self, store: dict[str, Coord]) -> Coord | None:  # type: ignore
        pass

    @abstractmethod
    def getResName(self) -> str:
        pass

    @abstractmethod
    def getDepNames(self) -> list[str]:
        pass

    @abstractmethod
    def getOriginalLine(self) -> str:
        pass

    @abstractmethod
    def getSiblingInstructions(self) -> list[InstructionNode]:  # noqa: F821
        pass
    
    @abstractmethod
    def getIdentityKey(self) -> str | None:
        pass


class ExactPositionNode(InstructionNode):
    PATTERN = re.compile(r"^(\w+) is at (\d+),(\d+)$")

    def __init__(self, originalLine: str, name: str, coord: Coord):
        self.originalLine = originalLine
        self.name = name
        self.coord = coord

    @staticmethod
    def parse(s: str) -> ExactPositionNode | None:  # noqa: F821
        match = ExactPositionNode.PATTERN.match(s)
        if not match:
            return None
        return ExactPositionNode(
            s, match.group(1), Coord(int(match.group(2)), int(match.group(3)))
        )

    def execute(self, store: dict[str, Coord]) -> Coord | None:  # type: ignore
        return self.coord

    def getResName(self) -> str:
        return self.name

    def getDepNames(self) -> list[str]:
        return []

    def getOriginalLine(self) -> str:
        return self.originalLine

    def getSiblingInstructions(self) -> list[InstructionNode]:
        return []
    
    def getIdentityKey(self) -> str | None:
        return None


class RelativePositionNode(InstructionNode):
    PATTERN = re.compile(r"^(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)$")

    def __init__(
        self, originalLine: str, name: str, relativeName: str, relativeCoord: Coord
    ):
        self.originalLine = originalLine
        self.name = name
        self.relativeName = relativeName
        self.relativeCoord = relativeCoord

    @staticmethod
    def parse(s: str) -> RelativePositionNode | None:  # noqa: F821
        match = RelativePositionNode.PATTERN.match(s)
        if not match:
            return None
        return RelativePositionNode(
            s,
            match.group(1),
            match.group(4),
            Coord(int(match.group(2)), int(match.group(3))),
        )

    def execute(self, store: dict[str, Coord]) -> Coord | None:  # type: ignore
        if self.relativeName not in store:
            return None
        x, y = store[self.relativeName]
        dx, dy = self.relativeCoord

        return Coord(x + dx, y + dy)

    def getResName(self) -> str:
        return self.name

    def getDepNames(self) -> list[str]:
        return [self.relativeName]

    def getOriginalLine(self) -> str:
        return self.originalLine

    def getSiblingInstructions(self) -> list[InstructionNode]:
        dx, dy = self.relativeCoord

        return [
            RelativePositionNode(
                f"[Sibling]: {self.originalLine}",
                self.relativeName,
                self.name,
                Coord(-dx, -dy),
            )
        ]
        
    def getIdentityKey(self) -> str | None:
        dx, dy = self.relativeCoord
        return f"is {dx},{dy} from {self.relativeName}"
        


class BetweenPositionNode(InstructionNode):
    PATTERN = re.compile(r"^(\w+) is between (\w+) and (\w+)$")

    def __init__(
        self, originalLine: str, name: str, nameA: str, nameB: str, nameC: str
    ):
        self.originalLine = originalLine
        self.name = name
        self.nameA = nameA
        self.nameB = nameB
        self.nameC = nameC

    @staticmethod
    def parse(s: str) -> BetweenPositionNode | None:  # noqa: F821
        match = BetweenPositionNode.PATTERN.match(s)
        if not match:
            return None
        return BetweenPositionNode(
            s,
            match.group(1),
            match.group(2),
            match.group(1),
            match.group(3),
        )

    def execute(self, store: dict[str, Coord]) -> Coord | None:  # type: ignore
        deps = self.getDepNames()
        if deps[0] not in store or deps[1] not in store:
            return None

        if self.nameB == self.name:
            x1, y1 = store[self.nameA]
            x2, y2 = store[self.nameC]
            return Coord((x1 + x2) // 2, (y1 + y2) // 2)
        if self.nameA == self.name:
            x1, y1 = store[self.nameB]
            x2, y2 = store[self.nameC]
            return Coord(x1 + (x1 - x2), y1 + (y1 - y2))
        if self.nameC == self.name:
            x1, y1 = store[self.nameB]
            x2, y2 = store[self.nameA]
            return Coord(x1 + (x1 - x2), y1 + (y1 - y2))

    def getResName(self) -> str:
        return self.name

    def getDepNames(self) -> list[str]:
        deps = []
        if self.nameA != self.name:
            deps.append(self.nameA)
        if self.nameB != self.name:
            deps.append(self.nameB)
        if self.nameC != self.name:
            deps.append(self.nameC)
        return deps

    def getOriginalLine(self) -> str:
        return self.originalLine

    def getSiblingInstructions(self) -> list[InstructionNode]:
        if self.nameB != self.name:
            raise ValueError("Don't support sibling instructions for siblings")

        return [
            BetweenPositionNode(
                f"[Sibling]: {self.originalLine}",
                self.nameB,
                self.nameC,
                self.nameB,
                self.nameA,
            ),
            BetweenPositionNode(
                f"[Sibling]: {self.originalLine}",
                self.nameA,
                self.nameA,
                self.nameB,
                self.nameC,
            ),
            BetweenPositionNode(
                f"[Sibling]: {self.originalLine}",
                self.nameC,
                self.nameA,
                self.nameB,
                self.nameC,
            ),
        ]

    def getIdentityKey(self) -> str | None:
        if self.nameB != self.name:
            return None

        return f"is between {self.nameA} and {self.nameC}"
    
    def getJoinIdentityKeys(self) -> list[str]:
        if self.nameB != self.name:
            return []
        return [f"{self.nameB} -> {self.nameA}", f"{self.nameB} -> {self.nameC}"]
        


class IdenticalNode(InstructionNode):
    def __init__(self, identityKey: str, name: str, otherName: str):
        self.identityKey = identityKey
        self.name = name
        self.otherName = otherName

    def execute(self, store: dict[str, Coord]) -> Coord | None:  # type: ignore
        if self.otherName not in store:
            return None
        return store[self.otherName]

    def getResName(self) -> str:
        return self.name

    def getDepNames(self) -> list[str]:
        return [self.otherName]

    def getOriginalLine(self) -> str:
        return f"[Identical] {self.name} <- {self.otherName} ({self.identityKey})"

    def getSiblingInstructions(self) -> list[InstructionNode]:
        return [IdenticalNode(self.identityKey, self.otherName, self.name)]


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day7/input.txt")

    # print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


def solvePart1(input: list[str]) -> Coord:
    store = resolve(input)
    return store["SHOVEL"]


def solvePart2(input: list[str]) -> Coord:
    store = resolve(input)
    return store["X"]

    # traverse(input)
    # return None


def traverse(input: list[str]):
    instructions = list(map(parse, input))
    instructions = extendWithSiblingInstructions(instructions)

    nameToInstructions: dict[str, list[InstructionNode]] = defaultdict(list)
    for instruction in instructions:
        nameToInstructions[instruction.getResName()].append(instruction)

    visited = set()

    queue = deque(
        [
            instruction.getResName()
            for instruction in instructions
            if instruction.getResName() == "X"
        ]
    )

    while queue:
        name = queue.pop()
        if name in visited:
            continue
        visited.add(name)
        if name in nameToInstructions:
            for instruction in nameToInstructions[name]:
                print(f"{name} - {instruction.getOriginalLine()}")

                for dep in instruction.getDepNames():
                    if dep not in visited:
                        queue.appendleft(dep)
        else:
            print(f"{name} - UNKNOWN")


def resolve(input: list[str]) -> dict[str, Coord]:
    instructions = list(map(parse, input))
    instructions = extendWithSiblingInstructions(instructions)

    nameToInstructions: dict[str, list[InstructionNode]] = defaultdict(list)
    for instruction in instructions:
        nameToInstructions[instruction.getResName()].append(instruction)

    depToRes: dict[str, list[str]] = defaultdict(list)
    for instruction in instructions:
        name = instruction.getResName()
        for depName in instruction.getDepNames():
            depToRes[depName].append(name)

    store: dict[str, Coord] = {}

    candidates = deque(
        [ins.getResName() for ins in instructions if not ins.getDepNames()]
    )

    while candidates:
        name = candidates.pop()
        # if name in store:
        #     continue
        for instruction in nameToInstructions[name]:
            res = instruction.execute(store)
            if not res:
                continue
            store[name] = res

            for nextName in depToRes[name]:
                if nextName not in store:
                    candidates.appendleft(nextName)

    print("===== RESOLVED ======")
    for name, coord in store.items():
        print(f"{name} -> {coord}")

    print("===== UNRESOLVED ======")
    for name in nameToInstructions:
        if name not in store:
            print(f"{name}")

    return store


def extendWithSiblingInstructions(
    instructions: list[InstructionNode],
) -> list[InstructionNode]:
    res = []
    for instruction in instructions:
        res.append(instruction)
        res.extend(instruction.getSiblingInstructions())
        
    identical = findIdentical(res)
    for name, otherName, key in identical:
        instruction = IdenticalNode(key, name, otherName)
        res.append(instruction)
        res.extend(instruction.getSiblingInstructions())
        
    return res


# def join(instructions: list[InstructionNode]) -> list[InstructionNode]:
#     instruction = [instruction for instruction in instructions if isinstance(instruction, BetweenPositionNode)]
#     instructionWithId = list(zip(instruction, range(10**10)))
    
#     keyToInstructionId = {}
#     union = unionfind(len(instruction) * 2)
    
#     for instruction, id in instructionWithId:
#         for joinKey in instruction.getJoinIdentityKeys():
#             if joinKey in keyToInstructionId:
#                 union.unite(keyToInstructionId[joinKey], id)
#             else:
#                 keyToInstructionId[joinKey] = id
                
    
            
        
            
    

def findIdentical(instructions: list[InstructionNode]) -> list[tuple[str, str, str]]:
    res = []

    identityToName: dict[str, str] = {}
    for instruction in instructions:
        name = instruction.getResName()
        key = instruction.getIdentityKey()
        if not key:
            continue

        if key in identityToName:
            res.append((identityToName[key], name, key))
        else:
            identityToName[key] = name

    return res


def parse(s: str) -> InstructionNode:
    exact = ExactPositionNode.parse(s)
    if exact:
        return exact

    relative = RelativePositionNode.parse(s)
    if relative:
        return relative

    between = BetweenPositionNode.parse(s)
    if between:
        return between

    raise ValueError(f"Can't parse: {s}")


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
