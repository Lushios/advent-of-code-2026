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
    lambda x: x[0][0] != x[1][0] and x[0][1] != x[1][1] and abs(x[1][1] - x[0][1]) == abs(x[1][0] - x[0][0]),
    combos
))

print(filtered_combos)
square_counter = 0

for combo in filtered_combos:
    if (combo[0][0], combo[1][1]) in trees and (combo[1][0], combo[0][1]) in trees:
        square_counter += 1

print(square_counter / 2)
