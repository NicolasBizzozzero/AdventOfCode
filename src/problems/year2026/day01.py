import _io
import math
from collections import Counter

import numpy as np


def parse_input(fp: _io.FileIO):
    sequence = []
    for row in fp.readlines():
        identifier = int(row.strip())
        sequence.append(identifier)
    return sequence


def main(sequence: list[tuple[str, int]]) -> tuple[int, int]:
    most_used, least_used = find_things_used_a_lot(sequence), find_things_not_used(sequence)
    return math.prod(most_used), math.prod(least_used)

def find_things_used_a_lot(sequence: list[tuple[str, int]]) -> list[int]:
    return [identifier[0] for identifier in Counter(sequence).most_common(3)]


def find_things_not_used(sequence: list[tuple[str, int]]) -> list[int]:
    occurrences = Counter(sequence)
    least_used = []
    for identifier, occurrence in sorted(occurrences.items(), key=lambda x: x[1]):
        least_used.append(identifier)
        if len(least_used) >= 3:
            break
    return least_used
