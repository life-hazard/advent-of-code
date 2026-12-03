import pytest

from advent_of_code.Y_2026.day_3_foggy_forest import number_of_tree_squares_on_a_map


@pytest.mark.parametrize(
    "forest_map, expected_number_of_squares",
    (
        [
            """#...#
.....
.....
.....
#...#""",
            1,
        ],
        [
            """.#..#
.....
.....
.#..#
.....""",
            1,
        ],
        [
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            1,
        ],
        [
            """#..#
.##.
.##.
#..#""",
            2,
        ],
        [
            """#...#
.....
..#.#
.....
#.#.#""",
            2,
        ],
        [
            """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
            2,
        ],
        [
            """.##..
.##.#
.....
#.##.
..##.""",
            2,
        ],
        [
            """#.#.#
.....
#.#.#
.....
#.#.#""",
            5,
        ],
        [
            """#####
#####
#####
#####
#####""",
            30,
        ],
    ),
)
def test_number_of_tree_squares_on_a_map(forest_map, expected_number_of_squares):
    assert number_of_tree_squares_on_a_map(forest_map) == expected_number_of_squares
