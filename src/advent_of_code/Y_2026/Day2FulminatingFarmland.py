from itertools import cycle
from pathlib import Path

_INPUT_DIR = Path(__file__).parent / "inputs"

def get_waypoints_sequence_to_travel() -> list[str]:
    ids_file_path = _INPUT_DIR / "day-2-input"
    with open(ids_file_path, 'r') as ids_file:
        sequence_as_str = ids_file.readlines()
        return list(sequence_as_str[0])

SEQUENCE = list("roygbv")

def travel(path_to_travel: list[str]):
    waypoint_sequence_cycle = cycle(SEQUENCE)
    path_to_travel = list(path_to_travel)
    road_traveled = 0
    next(waypoint_sequence_cycle)
    for waypoint_to_reach in path_to_travel:
        while next(waypoint_sequence_cycle) != waypoint_to_reach:
            road_traveled += 1
        road_traveled += 1
    print(f"{road_traveled=}")
    return road_traveled


def create_longest_route(program: list[str]):
    # robot starts at red, rearrange colors so that he has to travel the longest way possible
    # I need to find the longest way from each point in sequence, if there is no such, then -1
    # sequence is roygbv
    # program is rybryb
    # we have to change the program
    # we always start with r
    # furthest from r is r, so put all r at the beginning
    # there is no more r, so next furthest is v, no v, so next is b, put all bs
    # after b is g, no gs in program

    reversed_sequence = list(reversed("oygbvr"))
    sequence_cycle = cycle(reversed_sequence)

    new_program = []
    # current_furthest_waypoint = next(sequence_cycle)
    while len(program) > len(new_program):
        current_furthest_waypoint = next(sequence_cycle)
        for waypoint in program:
            if waypoint == current_furthest_waypoint:
                new_program.append(current_furthest_waypoint)

    return new_program

def travel_longest(program: list[str]):
    longest_route = create_longest_route(program)
    return travel(longest_route)

road_to_travel = get_waypoints_sequence_to_travel()
print(travel_longest(road_to_travel))