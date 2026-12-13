from enum import Enum
from typing import NamedTuple

from utils.utils import benchmark


class TilePattern(NamedTuple):
    top: bool
    right: bool
    bottom: bool
    left: bool


class TileType(Enum):
    TOP_BOTTOM = "|"
    LEFT_RIGHT = "-"
    BOTTOM_RIGHT = "F"
    BOTTOM_LEFT = "7"
    TOP_RIGHT = "L"
    TOP_LEFT = "J"
    EMPTY = "."
    BLOCK = "#"

    def isPipe(self) -> bool:
        return self in {
            TileType.TOP_BOTTOM,
            TileType.LEFT_RIGHT,
            TileType.BOTTOM_RIGHT,
            TileType.BOTTOM_LEFT,
            TileType.TOP_RIGHT,
            TileType.TOP_LEFT,
        }

    def getPipePrice(self) -> int:
        priceMap = {
            TileType.TOP_BOTTOM: 2,
            TileType.LEFT_RIGHT: 3,
            TileType.BOTTOM_RIGHT: 5,
            TileType.BOTTOM_LEFT: 7,
            TileType.TOP_RIGHT: 11,
            TileType.TOP_LEFT: 13,
        }
        return priceMap.get(self, 0)

    def getPipePattern(self) -> TilePattern:
        patternMap = {
            TileType.TOP_BOTTOM: TilePattern(
                top=True, right=False, bottom=True, left=False
            ),
            TileType.LEFT_RIGHT: TilePattern(
                top=False, right=True, bottom=False, left=True
            ),
            TileType.BOTTOM_RIGHT: TilePattern(
                top=False, right=True, bottom=True, left=False
            ),
            TileType.BOTTOM_LEFT: TilePattern(
                top=False, right=False, bottom=True, left=True
            ),
            TileType.TOP_RIGHT: TilePattern(
                top=True, right=True, bottom=False, left=False
            ),
            TileType.TOP_LEFT: TilePattern(
                top=True, right=False, bottom=False, left=True
            ),
        }
        return patternMap.get(
            self, TilePattern(top=False, right=False, bottom=False, left=False)
        )

    def getPipeNeighboursTiles(self, i: int, j: int) -> list[tuple[int, int]]:
        if not self.isPipe():
            raise ValueError("Not a pipe tile")
        neighboursMap = {
            TileType.TOP_BOTTOM: [(-1, 0), (1, 0)],
            TileType.LEFT_RIGHT: [(0, -1), (0, 1)],
            TileType.BOTTOM_RIGHT: [(1, 0), (0, 1)],
            TileType.BOTTOM_LEFT: [(1, 0), (0, -1)],
            TileType.TOP_RIGHT: [(-1, 0), (0, 1)],
            TileType.TOP_LEFT: [(-1, 0), (0, -1)],
        }
        return [(i + di, j + dj) for di, dj in neighboursMap[self]]


type Grid = list[list[TileType]]


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day9/input.txt")

    # print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


@benchmark
def solvePart1(input: list[str]) -> int:
    grid = extendedGrid([[TileType(ch) for ch in row] for row in input])
    emptyTiles = buildEmptyTiles(grid)
    multiUpdateGrid(grid, emptyTiles)
    return calcGridValue(grid)


@benchmark
def solvePart2(input: list[str]) -> int:
    grid = extendedGrid([[TileType(ch) for ch in row] for row in input])
    emptyTiles = buildEmptyTiles(grid)
    multiUpdateGrid(grid, emptyTiles)
    resGrid = backtrackMultiUpdateGrid(grid, emptyTiles)
    if not resGrid:
        raise ValueError("Solution grid is not found")
    return calcGridValue(resGrid)


@benchmark
def backtrackMultiUpdateGrid(
    grid: Grid, emptyTiles: dict[tuple[int, int], set[TileType]]
) -> Grid | None:
    _, i, j = min((len(emptyTiles[(i, j)]), i, j) for i, j in emptyTiles)
    pipes = list(emptyTiles[(i, j)])
    pipes.sort(key=lambda tile: tile.name)
    for pipe in pipes:
        newGrid = copyGrid(grid)
        newEmptyTiles = {c: set(p) for c, p in emptyTiles.items()}

        emptyTiles[(i, j)].remove(pipe)
        if not emptyTiles[(i, j)]:
            del emptyTiles[(i, j)]

        updateTile(newGrid, newEmptyTiles, i, j, pipe)
        multiUpdateGrid(newGrid, newEmptyTiles)
        if not newEmptyTiles:
            if validateFinalGrid(newGrid):
                return newGrid
            else:
                continue

        resGrid = backtrackMultiUpdateGrid(newGrid, newEmptyTiles)
        if resGrid:
            return resGrid

    return None


def validateFinalGrid(grid: Grid) -> bool:
    visited = set()
    toVisit = [(1, 1)]

    while toVisit:
        i, j = toVisit.pop()

        if not grid[i][j].isPipe():
            return False

        if (i, j) in visited:
            continue
        visited.add((i, j))

        toVisit.extend(grid[i][j].getPipeNeighboursTiles(i, j))

    blocksCount = sum(
        1 if grid[i][j] == TileType.BLOCK else 0
        for i in range(1, len(grid[0]) - 1)
        for j in range(1, len(grid[1]) - 1)
    )
    res = len(visited) + blocksCount == (len(grid) - 2) * (len(grid[0]) - 2)
    return res


def buildEmptyTiles(grid: Grid) -> dict[tuple[int, int], set[TileType]]:
    return {
        (i, j): getAvailablePipes(grid, i, j)
        for i in range(len(grid))
        for j in range(len(grid[0]))
        if grid[i][j] == TileType.EMPTY
    }


def calcGridValue(grid: Grid) -> int:
    res = 0
    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):
            res += grid[i][j].getPipePrice() * (1 + (i - 1) + 1000 * (j - 1))

    return res


@benchmark
def multiUpdateGrid(
    grid: Grid, emptyTiles: dict[tuple[int, int], set[TileType]]
) -> bool:
    isUpdated = updateGrid(grid, emptyTiles)
    if not isUpdated:
        return False

    while isUpdated:
        isUpdated = updateGrid(grid, emptyTiles)

    return True


@benchmark
def updateGrid(grid: Grid, emptyTiles: dict[tuple[int, int], set[TileType]]) -> bool:
    isUpdated = False

    tiles = [(i, j) for i, j in set(emptyTiles.keys()) if len(emptyTiles[(i, j)]) == 1]
    tiles.sort()

    for i, j in tiles:
        pipes = emptyTiles[(i, j)]
        pipe = next(iter(pipes))
        updateTile(grid, emptyTiles, i, j, pipe)
        isUpdated = True

    return isUpdated


def updateTile(
    grid: Grid,
    emptyTiles: dict[tuple[int, int], set[TileType]],
    i: int,
    j: int,
    pipe: TileType,
):
    grid[i][j] = pipe
    del emptyTiles[(i, j)]

    updateCoords = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
    for neighbourI, neighbourJ in updateCoords:
        if (neighbourI, neighbourJ) not in emptyTiles:
            continue
        neighbourPipes = getAvailablePipes(grid, neighbourI, neighbourJ)
        if neighbourPipes:
            emptyTiles[(neighbourI, neighbourJ)] = neighbourPipes
        else:
            del emptyTiles[(neighbourI, neighbourJ)]


def getAvailablePipes(grid: Grid, i: int, j: int) -> set[TileType]:
    if grid[i][j] != TileType.EMPTY:
        return set()

    return {
        tile for tile in TileType if tile.isPipe() and validatePipe(grid, i, j, tile)
    }


def validatePipe(grid: Grid, i: int, j: int, pipe: TileType) -> bool:
    TILES_AVAILABLE_FROM_TOP = {
        TileType.EMPTY,
        TileType.TOP_BOTTOM,
        TileType.BOTTOM_RIGHT,
        TileType.BOTTOM_LEFT,
    }
    TILES_AVAILABLE_FROM_BOTTOM = {
        TileType.EMPTY,
        TileType.TOP_BOTTOM,
        TileType.TOP_RIGHT,
        TileType.TOP_LEFT,
    }
    TILES_AVAILABLE_FROM_RIGHT = {
        TileType.EMPTY,
        TileType.LEFT_RIGHT,
        TileType.BOTTOM_LEFT,
        TileType.TOP_LEFT,
    }
    TILES_AVAILABLE_FROM_LEFT = {
        TileType.EMPTY,
        TileType.LEFT_RIGHT,
        TileType.BOTTOM_RIGHT,
        TileType.TOP_RIGHT,
    }

    TILES_BLOCKED_FROM_TOP = {
        TileType.EMPTY,
        TileType.BLOCK,
        TileType.LEFT_RIGHT,
        TileType.TOP_RIGHT,
        TileType.TOP_LEFT,
    }
    TILES_BLOCKED_FROM_BOTTOM = {
        TileType.EMPTY,
        TileType.BLOCK,
        TileType.LEFT_RIGHT,
        TileType.BOTTOM_RIGHT,
        TileType.BOTTOM_LEFT,
    }
    TILES_BLOCKED_FROM_RIGHT = {
        TileType.EMPTY,
        TileType.BLOCK,
        TileType.TOP_BOTTOM,
        TileType.BOTTOM_RIGHT,
        TileType.TOP_RIGHT,
    }
    TILES_BLOCKED_FROM_LEFT = {
        TileType.EMPTY,
        TileType.BLOCK,
        TileType.TOP_BOTTOM,
        TileType.BOTTOM_LEFT,
        TileType.TOP_LEFT,
    }

    pattern = pipe.getPipePattern()
    if pattern.top and not (grid[i - 1][j] in TILES_AVAILABLE_FROM_TOP):
        return False
    if not pattern.top and not (grid[i - 1][j] in TILES_BLOCKED_FROM_TOP):
        return False

    if pattern.right and not (grid[i][j + 1] in TILES_AVAILABLE_FROM_RIGHT):
        return False
    if not pattern.right and not (grid[i][j + 1] in TILES_BLOCKED_FROM_RIGHT):
        return False

    if pattern.bottom and not (grid[i + 1][j] in TILES_AVAILABLE_FROM_BOTTOM):
        return False
    if not pattern.bottom and not (grid[i + 1][j] in TILES_BLOCKED_FROM_BOTTOM):
        return False

    if pattern.left and not (grid[i][j - 1] in TILES_AVAILABLE_FROM_LEFT):
        return False
    if not pattern.left and not (grid[i][j - 1] in TILES_BLOCKED_FROM_LEFT):  # noqa: SIM103
        return False

    return True


def extendedGrid(grid: Grid) -> Grid:
    return (
        [[TileType.BLOCK] * (len(grid) + 2)]
        + [[TileType.BLOCK] + row + [TileType.BLOCK] for row in grid]
        + [[TileType.BLOCK] * (len(grid) + 2)]
    )


def printGrid(grid: Grid):
    for row in grid:
        print("".join([tile.value for tile in row]))
    print()


def copyGrid(grid: Grid) -> Grid:
    return [list(row) for row in grid]


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
