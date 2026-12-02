from collections import defaultdict
from pathlib import Path

_INPUT_DIR = Path(__file__).parent / "inputs"


def get_ids_map() -> dict[str, int]:
    ids_file_path = _INPUT_DIR / "day-1-input"
    id_to_count_map = defaultdict(int)
    with open(ids_file_path, "r") as ids_file:
        for line in ids_file:
            line = line[:-1]
            if line in id_to_count_map:
                id_to_count_map[line] += 1
            else:
                id_to_count_map[line] = 1

    return id_to_count_map


def get_repeating_ids(id_to_count_map: dict, *, is_max: bool) -> int:
    sorted_map = dict(sorted(id_to_count_map.items(), key=lambda item: item[1]))
    repeats = max(sorted_map.values()) if is_max else min(sorted_map.values())
    next_repeats = repeats - 1 if is_max else repeats + 1
    repeated_pairs = {
        key: value for key, value in sorted_map.items() if value == repeats
    }

    if len(repeated_pairs) < 3:
        repeated_pairs.update(
            {key: value for key, value in sorted_map.items() if value == next_repeats}
        )

    ids_multiplication_value = 1
    for key in repeated_pairs:
        ids_multiplication_value *= int(key)

    return ids_multiplication_value


ids_to_count_map = get_ids_map()

print(get_repeating_ids(ids_to_count_map, is_max=True))
print(get_repeating_ids(ids_to_count_map, is_max=False))
