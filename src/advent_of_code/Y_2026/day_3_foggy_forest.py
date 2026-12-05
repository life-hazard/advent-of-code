from pathlib import Path

from sympy import Rational, solve
from sympy.abc import a, b

_INPUT_DIR = Path(__file__).parent / "inputs"
TREE = "#"


def get_input() -> str:
    forest_map_file = _INPUT_DIR / "day-3-input"
    with open(forest_map_file, "r") as forest_map:
        return "".join(forest_map.readlines())


def get_trees_coordinates(forest_map: list[list[str]]) -> list[tuple[int, int]]:
    tree_coordinates = []
    for row_index, row in enumerate(forest_map):
        for column_index, space in enumerate(row):
            if space == "#":
                tree_coordinates.append((row_index, column_index))
    return tree_coordinates


def find_coordinates_that_match_first_pair(
    tree_a: tuple[int, int], tree_b: tuple[int, int], tree_coordinates: list[tuple[int, int]]
) -> bool:
    distance_from_the_next_tree = tree_b[1] - tree_a[1]

    tree_candidates = [tree_a, tree_b]
    for tree_candidate in tree_coordinates:
        if tree_candidate[0] < tree_b[0]:
            continue
        # candidate for C
        if (
            tree_candidate[0] == tree_a[0] + distance_from_the_next_tree
            and tree_candidate[0] == tree_b[0] + distance_from_the_next_tree
            and tree_candidate[1] == tree_a[1]
            and tree_candidate[1] == tree_b[1] - distance_from_the_next_tree
        ):
            tree_candidates.append(tree_candidate)
        # candidate for D
        if (
            tree_candidate[0] == tree_a[0] + distance_from_the_next_tree
            and tree_candidate[0] == tree_b[0] + distance_from_the_next_tree
            and tree_candidate[1] == tree_b[1]
            and tree_candidate[1] == tree_a[1] + distance_from_the_next_tree
        ):
            tree_candidates.append(tree_candidate)
    unique_coordinates = {tuple(candidate) for candidate in tree_candidates}
    return len(unique_coordinates) == 4


def number_of_tree_squares_on_a_map(forest_map: str) -> int:
    forest_map_as_grid = [list(row) for row in forest_map.split("\n")]
    tree_coordinates = get_trees_coordinates(forest_map_as_grid)

    possible_squares = 0
    for row_number in range(len(forest_map_as_grid)):
        trees_in_row = [coordinate for coordinate in tree_coordinates if coordinate[0] == row_number]

        for tree_a_index in range(len(trees_in_row) - 1):  # we dont compare the last one with anything
            for tree_b_index in range(tree_a_index + 1, len(trees_in_row)):  # now we take second in row
                tree_a = trees_in_row[tree_a_index]
                tree_b = trees_in_row[tree_b_index]
                if find_coordinates_that_match_first_pair(tree_a, tree_b, tree_coordinates[row_number:]):
                    possible_squares += 1
    return possible_squares


def get_vector(point_a: tuple[int, int], point_b: tuple[int, int]) -> tuple[int, int]:
    x1, y1 = point_a
    x2, y2 = point_b
    vector_x, vector_y = (x2 - x1), (y2 - y1)
    return vector_x, vector_y


def flip_vector_90_degrees(vector: tuple[int, int]) -> tuple[int, int]:
    return -(vector[1]), (vector[0])


def apply_vector_to_find_new_point(point_a: tuple[int, int], vector: tuple[int, int]) -> tuple[int, int]:
    new_a = point_a[0] + vector[0]
    new_b = point_a[1] + vector[1]
    return new_a, new_b


def construct_function_going_through_two_points(point_a: tuple[int, int], point_b: tuple[int, int]) -> tuple[Rational, Rational]:
    x1, y1 = point_a
    x2, y2 = point_b
    solved_unknowns = solve([a * x1 + b - y1, a * x2 + b - y2], [a, b])

    return solved_unknowns[a], solved_unknowns[b]


def construct_perpendicular_function(original_function_parameters_a_b: tuple[Rational, Rational]) -> tuple[Rational, Rational]:
    original_a, original_b = original_function_parameters_a_b[0], original_function_parameters_a_b[1]
    perpendicular_a = Rational(-1 / original_a)
    return perpendicular_a, original_b


def find_square_for_given_coordinates(point_a: tuple[int, int], point_b: tuple[int, int]) -> list[tuple[int, int]]:
    distance_vector_a_c = flip_vector_90_degrees(get_vector(point_a, point_b))
    point_c = apply_vector_to_find_new_point(point_a, distance_vector_a_c)

    distance_vector_c_d = get_vector(point_a, point_b)
    point_d = apply_vector_to_find_new_point(point_c, distance_vector_c_d)

    points = [point_a, point_b, point_c, point_d]
    return points


def number_of_tree_squares_on_a_map_any_rotation(forest_map: str) -> int:
    forest_map_as_grid = [list(row) for row in forest_map.split("\n")]
    all_trees = get_trees_coordinates(forest_map_as_grid)

    unique_squares = set()

    for tree_a_index, tree_a in enumerate(all_trees):
        for tree_b in all_trees[tree_a_index + 1 :]:
            square_coordinates = find_square_for_given_coordinates(tree_a, tree_b)

            if all(tree in all_trees for tree in square_coordinates):
                unique_squares.add(tuple(sorted(square_coordinates)))

    return len(list(unique_squares))


def __main__() -> None:
    forest_map = get_input()

    print(f'PART 1: {number_of_tree_squares_on_a_map(forest_map)}')
    print(f'PART 2: {number_of_tree_squares_on_a_map_any_rotation(forest_map)}')

__main__()