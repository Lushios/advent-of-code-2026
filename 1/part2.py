from collections import Counter
from math import prod

with open("input.txt") as file:
    data = file.read().splitlines()

id_counter = Counter(data)
top_3 = id_counter.most_common()[:-3-1:-1]
top_3_ints = list(map(lambda x: int(x[0]), top_3))
result = prod(top_3_ints)
print(result)