from advent_of_code_2026.day8.day8 import binSearchIteration, findLetter


def testBinSearchIteration1():
    assert binSearchIteration(1) == 1


def testBinSearchIteration2():
    assert binSearchIteration(2) == 2
    assert binSearchIteration(3) == 2

def testBinSearchIteration3():
    assert binSearchIteration(4) == 3
    assert binSearchIteration(5) == 3
    assert binSearchIteration(6) == 3
    
def testBinSearchIterationLarge():
    assert binSearchIteration(100000000000000) == 14142136


def testFindLetter1():
    assert findLetter("12345678", 10) == "3"
    
def testFindLetter2():
    assert findLetter("12345678", 20) == "8"
    assert findLetter("12345678", 21) == "7"
    
def testFindLetter3():
    assert findLetter("12345678", 50) == "5"
    assert findLetter("12345678", 51) == "2"
    assert findLetter("12345678", 52) == "3"
    
    
# 12345678.1.32.543.7654.18765.231876.5423187.73252318.567345231