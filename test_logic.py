"""Run with:  python test_logic.py"""
from levels import LEVELS
from logic import can_move, is_adjacent, is_solved

# 1 . .
# . . .      numbers: 1 top-left, 2 top-right, 3 bottom-right
# . . 3      (2 is at row 0, col 2)
LEVEL = {"size": 3, "numbers": {(0, 0): 1, (0, 2): 2, (2, 2): 3}}
SOLUTION = [(0, 0), (1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 2), (1, 2), (2, 2)]


def test_is_adjacent():
    assert is_adjacent((0, 0), (0, 1))          # side by side
    assert is_adjacent((2, 1), (1, 1))          # one above the other
    assert not is_adjacent((0, 0), (1, 1))      # diagonal
    assert not is_adjacent((0, 0), (0, 2))      # too far
    assert not is_adjacent((1, 1), (1, 1))      # same cell


def test_can_move():
    assert can_move([], (0, 0), LEVEL)                  # start on 1
    assert not can_move([], (0, 1), LEVEL)              # cannot start elsewhere
    assert can_move([(0, 0)], (0, 1), LEVEL)            # normal step
    assert not can_move([(0, 0)], (1, 1), LEVEL)        # diagonal
    assert not can_move([(0, 0), (0, 1)], (0, 0), LEVEL)  # already on path
    assert can_move([(0, 0), (0, 1)], (0, 2), LEVEL)    # 2 is next
    assert not can_move([(0, 0)], (-1, 0), LEVEL)       # outside the grid
    assert not can_move([(0, 0), (1, 0), (2, 0), (2, 1)], (2, 2), LEVEL)  # 3 before 2


def test_is_solved():
    assert is_solved(SOLUTION, LEVEL)
    assert not is_solved([], LEVEL)                     # empty
    assert not is_solved(SOLUTION[:-1], LEVEL)          # one cell missing
    assert not is_solved(SOLUTION[::-1], LEVEL)         # backwards
    # fills every cell but does not end on the last number
    wrong_end = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0), (1, 1)]
    assert not is_solved(wrong_end, LEVEL)


def test_levels():
    assert len(LEVELS) >= 10
    sizes = [level["size"] for level in LEVELS]
    assert sizes == sorted(sizes)
    for level in LEVELS:
        assert is_solved(level["solution"], level)


if __name__ == "__main__":
    test_is_adjacent()
    test_can_move()
    test_is_solved()
    test_levels()
    print("All tests passed!")
