with open("input.txt") as file:
    data = file.read()

print(data)

pattern = 'roygbvroygbv'

distances = {}

for i in range(6):
    for j in range(1, 7):
        distances[(pattern[i], pattern[i + j])] = j

data = 'r' + data
total_distance = 0
for i in range(len(data) - 1):
    total_distance += distances[(data[i], data[i+1])]

print(total_distance)
