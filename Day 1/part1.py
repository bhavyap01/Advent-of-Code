with open("Advent of Code/Day 1/input.txt", "r") as file:
    seen_ids = []
    id_count = dict()
    for id in file:
        if id not in seen_ids:
            seen_ids.append(id)
        elif id in seen_ids:
            if id not in id_count:
                id_count[id] = 2
            elif id in id_count:
                id_count[id] += 1

most_common_id = sorted(id_count, key=id_count.get, reverse=True)[:3]
print(int(most_common_id[0]) * int(most_common_id[1]) * int(most_common_id[2]))