"""Pure game logic. There is no pygame code in this file.

A cell is a (row, col) tuple. A path is a list of cells.
A level is a dict: "size" (grid width/height) and "numbers" ({cell: number}).
"""


def is_adjacent(a, b):
    """Return True if cells a and b share a side."""
    row_diff = abs(a[0] - b[0])
    col_diff = abs(a[1] - b[1])
    return row_diff + col_diff == 1


def can_move(path, cell, level):
    """Return True if the path can be extended to cell."""
    size = level["size"]
    numbers = level["numbers"]
    row, col = cell

    if not (0 <= row < size and 0 <= col < size):
        return False
    if len(path) == 0:
        return numbers.get(cell) == 1
    if cell in path:
        return False
    if not is_adjacent(path[-1], cell):
        return False
    if cell in numbers:
        visited = 0
        for step in path:
            if step in numbers:
                visited += 1
        return numbers[cell] == visited + 1
    return True


def is_solved(path, level):
    """Return True if the path is a complete and legal solution."""
    size = level["size"]
    numbers = level["numbers"]

    if len(path) != size * size:
        return False
    checked = []
    for cell in path:
        if not can_move(checked, cell, level):
            return False
        checked.append(cell)
    return numbers.get(path[-1]) == len(numbers)
