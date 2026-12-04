from itertools import combinations

with open("input.txt") as file:
    data = file.read().splitlines()

trees = []

for y in range(len(data)):
    for x in range(len(data[0])):
         if data[y][x] == '#':
             trees.append((x, y))

combos = combinations(trees, 2)
filtered_combos = list(filter(
    lambda x: x[0][0] < x[1][0] and x[0][1] < x[1][1],
    combos
))

print(filtered_combos) #(1, 0), (4, 1), (3, 4), (0, 3)
square_counter = 0


for combo in filtered_combos:
    x_diff = combo[1][0] - combo[0][0]
    y_diff = combo[1][1] - combo[0][1]

    point1 = (combo[0][0] - y_diff, combo[0][1] + x_diff)
    point2 = (combo[1][0] - y_diff, combo[1][1] + x_diff)
    if point1 in trees and point2 in trees:
        square_counter += 1

# do not judge for you yourself will be judged someday
combos = combinations(trees, 2)
filtered_combos2 = list(filter(
    lambda x: x[0][0] != x[1][0] and x[0][1] != x[1][1] and abs(x[1][1] - x[0][1]) == abs(x[1][0] - x[0][0]),
    combos
))

for combo in filtered_combos2:
    if (combo[0][0], combo[1][1]) in trees and (combo[1][0], combo[0][1]) in trees:
        square_counter += 0.5

print(square_counter)
