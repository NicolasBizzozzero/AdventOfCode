import copy
from itertools import combinations
from typing import TextIO

from src.common.grid import grid_index
from src.common.maths import is_odd


def parse_input(fp: TextIO):
    data = []
    for raw in fp:
        raw = raw.strip()
        data.append(list(raw))
    return data


def main(grid: list[list[str]]) -> tuple[int, int]:
    return (
        count_squares(grid=copy.deepcopy(grid), rotated=False),
        count_squares(grid=copy.deepcopy(grid), rotated=True),
    )


def count_squares(grid: list[list[str]], rotated: bool) -> int:
    """The main idea is that we iterate over all trees, and for each combination of two trees, we will draw the diagonal
    between them and rotate it by 90° wrt to its center. If this new diagonal fall on two trees, we have a square.

    To compute this diagonal :
    - Either the squares cannot be rotated, so all diagonals should be |other_treex - treex| == |other_treey - treey|
    - Or the squares can be rotated. In this case we draw all diagonals but filter the diagonals that falls outside
    the grid (between two cells).
    """
    all_squares = set()
    all_trees = _find_all_trees(grid=grid)  # {(x, y), ...}

    for tree, other_tree in combinations(all_trees, 2):
        Δx, Δy = other_tree[0] - tree[0], other_tree[1] - tree[1]  # Diagonal

        if is_odd(Δx + Δy):
            continue  # The rotation of the diagonal fall between two cells

        # Part 1 ignore all rotated squares
        if not rotated and abs(Δx) != abs(Δy):
            continue

        # Compute the rotated diagonal and check that it falls on two existing trees
        corner_a, corner_b = _rotate_diagonal(
            x_0=tree[0], x_1=other_tree[0], y_0=tree[1], y_1=other_tree[1]
        )
        if corner_a in all_trees and corner_b in all_trees:
            # We need to sort the points otherwise the same square can be counted twice
            square = tuple(sorted((tree, other_tree, corner_a, corner_b)))
            all_squares.add(square)
    return len(all_squares)


def _rotate_diagonal(
    x_0: int, x_1: int, y_0: int, y_1: int
) -> tuple[tuple[int, int], tuple[int, int]]:
    Δx, Δy = x_1 - x_0, y_1 - y_0  # Diagonal
    corner_a = (x_0 + (Δx - Δy) // 2, y_0 + (Δx + Δy) // 2)
    corner_b = (x_0 + (Δx + Δy) // 2, y_0 + (Δy - Δx) // 2)
    return corner_a, corner_b


def _find_all_trees(grid: list[list[str]]) -> set[tuple[int, int]]:
    return set(grid_index(grid=grid, element="#"))
