from itertools import cycle


def get_waypoints_sequence_to_travel() -> list[str]:
    ids_file_path = "inputs/day-2-input"
    with open(ids_file_path, 'r') as ids_file:
        sequence_as_str = ids_file.readlines()
        return list(sequence_as_str[0])

SEQUENCE = list("roygbv")
waypoint_sequence_cycle = cycle(SEQUENCE)

def travel(path_to_travel: list[str]):
    path_to_travel = list(path_to_travel)
    road_traveled = 0
    for waypoint_to_reach in path_to_travel:
        while next(waypoint_sequence_cycle) != waypoint_to_reach:
            road_traveled += 1
        road_traveled += 1
    road_traveled += -1
    print(f"{road_traveled=}")

road_to_travel = get_waypoints_sequence_to_travel()
travel(road_to_travel)

