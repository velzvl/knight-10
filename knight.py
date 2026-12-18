from collections import deque
from typing import Tuple


def check_cell(cell):
    if not isinstance(cell, tuple) or len(cell) != 2:
        raise ValueError("Нужна пара координат")
    for coordinate in cell:
        if type(coordinate) is not int or not 1 <= coordinate <= 8:
            raise ValueError("Координаты должны быть целыми от 1 до 8")


def knight_move(start: Tuple[int, int], finish: Tuple[int, int]) -> int:
    check_cell(start)
    check_cell(finish)
    moves = [(1, 2), (2, 1), (-1, 2), (-2, 1),
             (1, -2), (2, -1), (-1, -2), (-2, -1)]
    queue = deque([start])
    distance = {start: 0}

    while queue:
        cell = queue.popleft()
        if cell == finish:
            return distance[cell]
        x, y = cell
        for dx, dy in moves:
            next_cell = (x + dx, y + dy)
            if not (1 <= x + dx <= 8 and 1 <= y + dy <= 8):
                continue
            if next_cell not in distance:
                distance[next_cell] = distance[cell] + 1
                queue.append(next_cell)
    return -1


def knights_collision(first: Tuple[int, int], second: Tuple[int, int]) -> int:
    """Оба коня ходят одновременно, без пропуска хода."""
    steps = knight_move(first, second)
    if steps % 2 == 1:
        return -1
    return steps // 2


if __name__ == "__main__":
    examples = [
        ((1, 1), (2, 3)),
        ((1, 1), (4, 4)),
        ((1, 1), (8, 8)),
        ((4, 4), (4, 4)),
    ]
    for start, finish in examples:
        print(start, finish)
        print("Один конь:", knight_move(start, finish))
        print("До встречи:", knights_collision(start, finish))
    try:
        knight_move((0, 1), (8, 8))
    except ValueError as error:
        print(error)
