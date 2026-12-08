from collections import defaultdict

type Pos = tuple[int, int]


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day6/input.txt")

    print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


def solvePart1(input: list[str]) -> int:
    adjMap = parseAdjMap(input)
    grid = buildGrid(adjMap)
    print(f"rows = {len(grid)}, cols = {len(grid[0])}")
    return grid[len(grid) // 2][len(grid[0]) // 2]


def solvePart2(input: list[str]) -> tuple[int, int]:
    adjMap = parseAdjMap(input)
    grid = buildGrid(adjMap)
    gridVariant = findGridVariant(grid)
    x1, y1 = findCell(gridVariant, 1)
    xStart = 47 - x1
    yStart = 30 - y1

    x, y = findCell(gridVariant, 2026)
    return (xStart + x, yStart + y)


def findGridVariant(grid: list[list[int]]) -> list[list[int]]:
    gridVariants = buildGridVariations(grid)

    for gridVariant in gridVariants:
        if verifyGridVariant(gridVariant):
            return gridVariant

    raise ValueError("No proper grid variant")


def verifyGridVariant(grid: list[list[int]]) -> bool:
    x1, y1 = findCell(grid, 1)
    x2, y2 = findCell(grid, 2)
    x3, y3 = findCell(grid, 3)

    return x2 < x1 < x3 and y1 < y3 < y2


def findCell(grid: list[list[int]], val: int) -> tuple[int, int]:
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == val:
                return (i, j)
    raise ValueError(f"Val ${val} is not found")


def buildGridVariations(grid: list[list[int]]) -> list[list[list[int]]]:
    res = []
    res.append(grid)

    res.append(multiRotateGrid(grid, 1))
    res.append(multiRotateGrid(grid, 2))
    res.append(multiRotateGrid(grid, 3))

    res.append(multiRotateGrid(mirrorGrid(grid), 1))
    res.append(multiRotateGrid(mirrorGrid(grid), 2))
    res.append(multiRotateGrid(mirrorGrid(grid), 3))

    res.append(multiRotateGrid(mirrorGrid2(grid), 1))
    res.append(multiRotateGrid(mirrorGrid2(grid), 2))
    res.append(multiRotateGrid(mirrorGrid2(grid), 3))

    return res


def rotateGrid(grid: list[list[int]]) -> list[list[int]]:
    size = len(grid)

    res = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            res[j][size - i - 1] = grid[i][j]
    return res


def multiRotateGrid(grid: list[list[int]], times: int) -> list[list[int]]:
    res = grid
    for i in range(times):
        res = rotateGrid(res)
    return res


def mirrorGrid(grid: list[list[int]]) -> list[list[int]]:
    size = len(grid)

    res = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            res[j][i] = grid[i][j]

    return res


def mirrorGrid2(grid: list[list[int]]) -> list[list[int]]:
    size = len(grid)

    res = [[0] * size for _ in range(size)]
    for i in range(size):
        for j in range(size):
            res[size - j - 1][size - i - 1] = grid[i][j]

    return res


def buildGrid(adjMap: dict[int, set[int]]) -> list[list[int]]:
    adjMap = dict(adjMap)

    grid = [[0, 0], [0, 0]]

    grid[0][0] = next(node for node, adjNodes in adjMap.items() if len(adjNodes) == 2)

    topLeftAdj = list(adjMap[grid[0][0]])

    grid[0][1] = topLeftAdj[0]
    adjMapRemove(adjMap, grid[0][1], grid[0][0])

    grid[1][0] = topLeftAdj[1]
    adjMapRemove(adjMap, grid[1][0], grid[0][0])

    grid[1][1] = firstElem(adjMap[grid[0][1]].intersection(adjMap[grid[1][0]]))
    adjMapRemove(adjMap, grid[1][1], grid[0][1])
    adjMapRemove(adjMap, grid[1][1], grid[1][0])

    print(grid)

    layer = 2
    while len(adjMap[grid[-1][-1]]) > 0:
        grid[0].append(firstElem(adjMap[grid[0][layer - 1]]))
        adjMapRemove(adjMap, grid[0][layer], grid[0][layer - 1])
        for i in range(1, layer):
            grid[i].append(
                firstElem(
                    adjMap[grid[i - 1][layer]].intersection(adjMap[grid[i][layer - 1]])
                )
            )
            adjMapRemove(adjMap, grid[i][layer], grid[i - 1][layer])
            adjMapRemove(adjMap, grid[i][layer], grid[i][layer - 1])

        grid.append([firstElem(adjMap[grid[layer - 1][0]])])
        adjMapRemove(adjMap, grid[layer][0], grid[layer - 1][0])
        for j in range(1, layer):
            grid[layer].append(
                firstElem(
                    adjMap[grid[layer][j - 1]].intersection(adjMap[grid[layer - 1][j]])
                )
            )
            adjMapRemove(adjMap, grid[layer][j], grid[layer][j - 1])
            adjMapRemove(adjMap, grid[layer][j], grid[layer - 1][j])

        grid[layer].append(
            firstElem(
                adjMap[grid[layer][layer - 1]].intersection(
                    adjMap[grid[layer - 1][layer]]
                )
            )
        )
        adjMapRemove(adjMap, grid[layer][layer], grid[layer][layer - 1])
        adjMapRemove(adjMap, grid[layer][layer], grid[layer - 1][layer])

        layer += 1

    return grid


def adjMapRemove(adjMap: dict[int, set[int]], nodeA: int, nodeB: int):
    adjMap[nodeA].remove(nodeB)
    adjMap[nodeB].remove(nodeA)


def firstElem(s: set[int]) -> int:
    if len(s) != 1:
        raise ValueError(f"Set has more than 1 elem: {s}")
    return next(iter(s))


def parseAdjMap(input: list[str]) -> dict[int, set[int]]:
    adjMap = defaultdict(set)

    for line in input:
        parts = line.split("-")
        nodeA = int(parts[0])
        nodeBs = list(map(int, parts[1].split(",")))

        for nodeB in nodeBs:
            adjMap[nodeA].add(nodeB)
            adjMap[nodeB].add(nodeA)

    return adjMap


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
