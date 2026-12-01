from collections import defaultdict

ids_file_path = ".\\input"

id_to_count_map = defaultdict(int)

with open(ids_file_path, 'r') as ids_file:
    for line in ids_file.readlines():
        line = line[:-1]
        if line in id_to_count_map:
            id_to_count_map[line] += 1
        else:
            id_to_count_map[line] = 1


sorted_map = dict(sorted(id_to_count_map.items(), key=lambda item: item[1]))
max_repeats = max(sorted_map.values())
most_repeated = {key: value for key, value in sorted_map.items() if value==max_repeats}
if len(most_repeated) < 3:
    most_repeated.update({key: value for key, value in sorted_map.items() if value == max_repeats - 1})

ids_multiplication_value = 1
for key in most_repeated.keys():
    ids_multiplication_value *= int(key)

print(ids_multiplication_value)