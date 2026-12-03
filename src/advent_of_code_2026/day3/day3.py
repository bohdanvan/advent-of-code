from typing import Counter, List, Tuple


TREE = "#"
GROUND = "."


def main() -> None:
    lines = read_input("src/advent_of_code_2026/day3/input.txt")

    print(f"1 -> {solve_part1(lines)}")
    print(f"2 -> {solve_part2(lines)}")


def solve_part1(grid: List[str]) -> int:
    squares = 0

    rows = len(grid)
    cols = len(grid[0])

    for i in range(rows - 1):
        for j in range(cols - 1):
            if grid[i][j] != TREE:
                continue

            for squareLen in range(2, min(rows - i, cols - j) + 1):
                sides = [
                    (i, j + squareLen - 1),
                    (i + squareLen - 1, j + squareLen - 1),
                    (i + squareLen - 1, j)
                ]
                
                if (all(grid[sideI][sideJ] == TREE for sideI, sideJ in sides)):
                    squares += 1

    return squares


def solve_part2(grid: List[str]) -> int:
    squares = 0
    
    rows = len(grid)
    cols = len(grid[0])

    visited = set()

    for i in range(rows - 1):
        for j in range(cols - 1):
            if grid[i][j] != TREE:
                continue

            for squareLen in range(2, min(rows, cols) + 1):
                for rotation in range(0, squareLen):
                    sidesList = [
                        (i, j),
                        (i + rotation, j - rotation + squareLen - 1),
                        (i + squareLen - 1, j - 2 * rotation + squareLen - 1),
                        (i - rotation + squareLen - 1, j - rotation)
                    ]
                    sidesList.sort()

                    sides = (sidesList[0], sidesList[1], sidesList[2], sidesList[3])

                    if (sides not in visited
                        and all(
                            0 <= sideI < rows and 0 <= sideJ < cols and grid[sideI][sideJ] == TREE 
                            for sideI, sideJ in sides
                        )
                    ):
                        visited.add(sides)             
                        squares += 1

    return squares



def read_input(file_name: str) -> List[str]:
    with open(file_name) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
