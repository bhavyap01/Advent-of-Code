with open("Advent of Code/Day 1/input.txt", "r") as file:
    seen_ids = []
    for id in file:
        seen_ids.append(int(id))

    id_count = {}
    for id in seen_ids:
        id_count[id] = id_count.get(id, 0) + 1

least_common_id = sorted(id_count, key=id_count.get)[:3]
print(int(least_common_id[0]) * int(least_common_id[1]) * int(least_common_id[2]))