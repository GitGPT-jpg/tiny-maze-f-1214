"""Readable reference solver: breadth-first search over each ASCII maze.

The shipped entrypoint (main.py) is a golfed version of exactly this logic:
rows joined with newlines so a step off either side lands on a newline wall,
a frontier set expanded one step at a time, and a seen set so every cell is
processed once. Keeping this readable copy beside it documents the method.
"""

from collections import deque


def shortest_path(rows):
    """Fewest 4-direction steps from 'S' to 'E', or -1 when unreachable."""
    height = len(rows)
    width = len(rows[0])
    start = exit_cell = None
    for r, row in enumerate(rows):
        for c, cell in enumerate(row):
            if cell == "S":
                start = (r, c)
            elif cell == "E":
                exit_cell = (r, c)
    if start is None or exit_cell is None:
        raise ValueError("each maze holds exactly one S and one E")
    distance = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        if (r, c) == exit_cell:
            return distance[(r, c)]
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if (
                0 <= nr < height
                and 0 <= nc < width
                and rows[nr][nc] != "#"
                and (nr, nc) not in distance
            ):
                distance[(nr, nc)] = distance[(r, c)] + 1
                queue.append((nr, nc))
    return -1


def solve_text(text):
    """Parse the whole input (T, then R C and R rows per maze) to answers."""
    tokens = text.split()
    count = int(tokens[0])
    index = 1
    answers = []
    for _ in range(count):
        rows_count = int(tokens[index])
        index += 2  # skip R and C; each row token is already C characters
        rows = tokens[index : index + rows_count]
        index += rows_count
        answers.append(shortest_path(rows))
    return answers
