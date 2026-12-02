import pytest

from advent_of_code.Y_2026.day_2_fulminating_farmland import travel, travel_longest


@pytest.mark.parametrize(
    "program, expected_total_distance",
    (
        [list("obbvb"), 16],
        [list("roygbv"), 11],
        [list("vbgyor"), 30],
        [list("vvvvvv"), 35],
    ),
)
def test_travel(program, expected_total_distance):
    assert travel(program) == expected_total_distance


@pytest.mark.parametrize(
    "program, expected_total_distance",
    (
        [list("rybryb"), 32],
        [list("vrvbvg"), 33],
        [list("groovyyoyo"), 55],
        [list("roygbvroygbvroygbv"), 103],
    ),
)
def test_travel_longest(program, expected_total_distance):
    assert travel_longest(program) == expected_total_distance
