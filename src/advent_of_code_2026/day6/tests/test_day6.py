from advent_of_code_2026.day6.day6 import mirrorGrid2, multiRotateGrid, rotateGrid, mirrorGrid

GRID = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def testRotate():
    assert rotateGrid(GRID) == [
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3]
    ]


def testDoubleRotate():
    assert multiRotateGrid(GRID, 2) == [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]
    

def testMirror():
    assert mirrorGrid(GRID) == [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]
    
    
def testMirror2():
    assert mirrorGrid2(GRID) == [
        [9, 6, 3],
        [8, 5, 2],
        [7, 4, 1]
    ]