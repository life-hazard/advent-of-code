from pathlib import Path

_INPUT_DIR = Path(__file__).parent / "inputs"
TREE = "#"


def get_input() -> str:
    forest_map_file = _INPUT_DIR / "day-3-input"
    with open(forest_map_file, "r") as forest_map:
        return "".join(forest_map.readlines())


def get_trees_coordinates(forest_map: list[list[str]]) -> list[list[int]]:
    tree_coordinates = []
    for row_index, row in enumerate(forest_map):
        for column_index, space in enumerate(row):
            if space == "#":
                tree_coordinates.append([row_index, column_index])
    return tree_coordinates


def find_coordinates_that_match_first_pair(
    tree_A: list[int], tree_B: list[int], tree_coordinates: list[list[int]]
) -> bool:
    distance_from_the_next_tree = tree_B[1] - tree_A[1]

    tree_candidates = [tree_A, tree_B]
    for tree_candidate in tree_coordinates:
        if tree_candidate[0] < tree_B[0]:
            continue
        # candidate for C
        if (
            tree_candidate[0] == tree_A[0] + distance_from_the_next_tree
            and tree_candidate[0] == tree_B[0] + distance_from_the_next_tree
            and tree_candidate[1] == tree_A[1]
            and tree_candidate[1] == tree_B[1] - distance_from_the_next_tree
        ):
            tree_candidates.append(tree_candidate)
        # candidate for D
        if (
            tree_candidate[0] == tree_A[0] + distance_from_the_next_tree
            and tree_candidate[0] == tree_B[0] + distance_from_the_next_tree
            and tree_candidate[1] == tree_B[1]
            and tree_candidate[1] == tree_A[1] + distance_from_the_next_tree
        ):
            tree_candidates.append(tree_candidate)
    unique_coordinates = {tuple(candidate) for candidate in tree_candidates}
    return len(unique_coordinates) == 4


def number_of_tree_squares_on_a_map(forest_map: str) -> int:
    forest_map_as_grid = [list(row) for row in forest_map.split("\n")]
    tree_coordinates = get_trees_coordinates(forest_map_as_grid)

    possible_squares = 0
    for row_number in range(len(forest_map_as_grid)):
        trees_in_row = [
            coordinate for coordinate in tree_coordinates if coordinate[0] == row_number
        ]

        for tree_a_index in range(
            len(trees_in_row) - 1
        ):  # we dont compare the last one with anything
            for tree_b_index in range(
                tree_a_index + 1, len(trees_in_row)
            ):  # now we take second in row
                tree_a = trees_in_row[tree_a_index]
                tree_b = trees_in_row[tree_b_index]
                if find_coordinates_that_match_first_pair(
                    tree_a, tree_b, tree_coordinates[row_number:]
                ):
                    possible_squares += 1
    print(f"{possible_squares} trees squared on a map")
    return possible_squares


forest_map_ = get_input()
number_of_tree_squares_on_a_map(forest_map_)
