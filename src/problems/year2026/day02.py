from collections import Counter
from typing import TextIO


def parse_input(fp: TextIO):
    data = fp.read().strip()
    return data


def main(program: str) -> tuple[int, int]:
    return distance_travelled(program), distance_travelled(rearrange_program(program))


def distance_travelled(program: str) -> int:
    distance = 0
    current_waypoint = "r"
    for next_waypoint in program:
        distance += distance_waypoints(start=current_waypoint, target=next_waypoint)
        current_waypoint = next_waypoint
    return distance


def distance_waypoints(start: str, target: str) -> int:
    if start == target:
        return 6

    # Advance cycle until encountering the target waypoint
    cycle = "roygbv"
    while (waypoint := cycle[0]) != start:
        cycle = cycle[1:] + cycle[0]
    return cycle.find(target)


def rearrange_program(program: str) -> str:
    """The longest program seems to always be the one starting by r and iterating over the original cycle in reverse.
    Beware of the case where some char are not presents in the original program.
    """
    cycle = "roygbv"
    repartition = Counter(program)

    program = ""
    for step in "r" + "".join(reversed(cycle[1:])):
        if step in repartition.keys():
            program += step * repartition[step]
    return program
