import copy
from typing import TextIO


def parse_input(fp: TextIO):
    data = []
    for raw in fp:
        raw = raw.strip()
        data.append(raw)
    return data


def main(data) -> tuple[int, int]:
    return (
        level1(data=copy.deepcopy(data)),
        # level2(data=copy.deepcopy(data))
    )


def level1(data) -> int:
    print(data)
    exit(0)


def level2(data) -> int: ...
