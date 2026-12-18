from collections import Counter

with open("Advent of Code/Day 2/input.txt", "r") as file:
    waypoints = file.read().strip()

distance_values = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
distance_traveled = 0
current_position = "r"

remaining_instructions = dict(Counter(waypoints))

def farthest_position(current):
    distances = sorted(
        distance_values.keys(),
        key=lambda target: ((distance_values[target] - distance_values[current] - 1) % 6) + 1,
        reverse=True
    )

    for index in distances:
        if index in remaining_instructions and remaining_instructions[index] > 0:
            return index

while any(val > 0 for val in remaining_instructions.values()):
    target_position = farthest_position(current_position)
    distance_traveled += ((distance_values[farthest_position(target_position)] - distance_values[current_position] - 1) % 6) + 1
    remaining_instructions[farthest_position(current_position)] -= 1
    current_position = target_position

print(distance_traveled)
