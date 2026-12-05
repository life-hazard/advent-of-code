import pytest

from advent_of_code.Y_2026.day_4_perilous_pier import get_sequence_length

"""
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

@pytest.mark.parametrize('barcode, expected_length', (
    ['rgbrgbrgbr', 3],
    ['?rv', 2],
    ['o??v???y', 5],
    ['??bg?v??', 4],
    ['??b?????', 1],
    ['???', 1],
))
def test_get_sequence_length(barcode, expected_length):
    assert get_sequence_length(barcode) == expected_length




# def test_get_total_number_of_instructions(barcode, expected_number):
#     assert get_total_number_of_instructions(barcode) == expected_number