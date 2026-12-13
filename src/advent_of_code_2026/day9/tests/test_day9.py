from advent_of_code_2026.day9.day9 import solvePart1, solvePart2


def testSolvePart1_1():
    assert solvePart1(["...", ".#.", "..."]) == 50104


def testSolvePart1_2():
    assert (
        solvePart1(
            [
                "..........",
                ".|.F..|...",
                "..|....-..",
                "...L.F-..J",
                "L...#...-.",
                ".....-...|",
                "..7#L..|..",
                "|.........",
                "..||..-.-.",
                "..........",
            ]
        )
        == 1853455
    )


def testSolvePart2_1():
    assert (
        solvePart2(["F-7#F7", "L.....", "F..JF.", "L..7..", "F.....", "L-J#LJ"])
        == 662985
    )


def testSolvePart2_2():
    assert (
        solvePart2(
            [
                "..........",
                ".|.F..|...",
                "..|....-..",
                "...L.F-..J",
                "L...#...-.",
                ".....-...|",
                "..7#L..|..",
                "|.........",
                "..||..-.-.",
                "..........",
            ]
        )
        == 2663193
    )
