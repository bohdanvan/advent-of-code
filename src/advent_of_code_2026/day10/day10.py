from collections import deque
from functools import reduce

from utils.utils import split_list

ROBOT_CELL = "@"
SHELTER_CELL = "S"
EMPTY_CELL = "."
CRYSTAL_CELL = "#"


def main() -> None:
    lines = readInput("src/advent_of_code_2026/day10/input.txt")

    print(f"1 -> {solvePart1(lines)}")
    print(f"2 -> {solvePart2(lines)}")


def solvePart1(input: list[str]) -> int:
    grids = split_list(input, "")
    results = [shortestPath(grid) for grid in grids]
    return reduce(lambda a, b: a * b, results)


def shortestPath(grid: list[str]) -> int:
    startPositions = [
        (i, j)
        for i in range(len(grid))
        for j in range(len(grid[0]))
        if grid[i][j] == ROBOT_CELL
    ] 
    results = [shortestPathFromStart(grid, pos) for pos in startPositions]
    return sum(results)


def shortestPathFromStart(grid: list[str], start: tuple[int, int]) -> int:
    candidates = [start]
    
    visited = set()
    
    iteration = 0
    while candidates:
        nextCandidates = []
        
        for i, j in candidates:
            if grid[i][j] == SHELTER_CELL:
                return iteration
            
            if (i, j) in visited:
                continue
            visited.add((i, j))
            
            nextPos = list(filter(
                lambda pos: grid[pos[0]][pos[1]] != CRYSTAL_CELL and (pos[0], pos[1]) not in visited,
                [
                    (i - 1, j),
                    (i + 1, j),
                    (i, j - 1),
                    (i, j + 1)
                ]
            ))
            nextCandidates.extend(nextPos)

        candidates = nextCandidates
        iteration += 1
    
    raise ValueError("Shelter is not found")


def solvePart2(input: list[str]) -> int:
    return 0


def readInput(fileName: str) -> list[str]:
    with open(fileName) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
