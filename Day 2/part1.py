with open("Advent of Code/Day 2/input.txt", "r") as file:
    waypoints = file.read().strip()

distance_values = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
distance_traveled = 0
current_position = "r"

for waypoint in waypoints:
    if distance_values[waypoint] > distance_values[current_position]:
        distance_traveled += distance_values[waypoint] - distance_values[current_position]
    elif distance_values[waypoint] < distance_values[current_position]:
        distance_traveled += (6 - distance_values[current_position]) + distance_values[waypoint]
    else:
        distance_traveled += 6
    current_position = waypoint

print(distance_traveled)