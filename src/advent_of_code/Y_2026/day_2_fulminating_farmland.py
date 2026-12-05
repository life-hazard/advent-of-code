from itertools import cycle
from pathlib import Path

_INPUT_DIR = Path(__file__).parent / "inputs"
SEQUENCE = list("roygbv")


def get_waypoints_sequence_to_travel() -> list[str]:
    ids_file_path = _INPUT_DIR / "day-2-input"
    with open(ids_file_path, "r") as ids_file:
        sequence_as_str = ids_file.readlines()
        return list(sequence_as_str[0])


def travel(path_to_travel: list[str]) -> int:
    waypoint_sequence_cycle = cycle(SEQUENCE)
    path_to_travel = list(path_to_travel)
    road_traveled = 0
    next(waypoint_sequence_cycle)
    for waypoint_to_reach in path_to_travel:
        while next(waypoint_sequence_cycle) != waypoint_to_reach:
            road_traveled += 1
        road_traveled += 1
    return road_traveled


def create_longest_route(program: list[str]) -> list[str]:
    reversed_sequence = list(reversed("oygbvr"))  # 'r' moved by hand, because it's a starting point
    sequence_cycle = cycle(reversed_sequence)

    new_program: list[str] = []
    while len(program) > len(new_program):
        current_furthest_waypoint = next(sequence_cycle)
        for waypoint in program:
            if waypoint == current_furthest_waypoint:
                new_program.append(current_furthest_waypoint)

    return new_program


def travel_longest(program: list[str]) -> int:
    longest_route = create_longest_route(program)
    return travel(longest_route)


road_to_travel = get_waypoints_sequence_to_travel()
print(travel_longest(road_to_travel))
