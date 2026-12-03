from typing import Counter, List, Tuple

COLOUR_TO_POS = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def main() -> None:
    lines = read_input("src/advent_of_code_2026/day2/input.txt")

    print(f"1 -> {solve_part1(lines)}")
    print(f"2 -> {solve_part2(lines)}")


def solve_part1(input: List[str]) -> int:
    program = input[0]
    res = 0
    currentColour = "r"
    for programColour in program:
        programColourPos = COLOUR_TO_POS[programColour]
        currentColourPos = COLOUR_TO_POS[currentColour]
        if programColourPos > currentColourPos:
            res += programColourPos - currentColourPos
        else:
            res += len(COLOUR_TO_POS) - currentColourPos + programColourPos

        currentColour = programColour

    return res


def solve_part2(input: List[str]) -> int:
    program = input[0]
    colourCounter = Counter(program)

    res = len(COLOUR_TO_POS) * colourCounter['r']
    currentColour = 'r'
    for colour in "vbgyo":
        if colour not in colourCounter:
            continue

        colourPos = COLOUR_TO_POS[colour]
        currentColourPos = COLOUR_TO_POS[currentColour]
        if currentColour == 'r':
            res += (
                colourPos - currentColourPos  
                + len(COLOUR_TO_POS) * (colourCounter[colour] - 1)
            )
        else:
            res += (
                len(COLOUR_TO_POS) - currentColourPos + colourPos
                + len(COLOUR_TO_POS) * (colourCounter[colour] - 1)
            )
        currentColour = colour
    
    return res

def read_input(file_name: str) -> List[str]:
    with open(file_name) as f:
        return [line.strip() for line in f]


if __name__ == "__main__":
    main()
