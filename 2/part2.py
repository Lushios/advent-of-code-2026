with open("input.txt") as file:
    data = file.read()

print(data)

number = (
        data.count('r') * 6 + 5 + (data.count('v') - 1) * 6 + 5 + (data.count('b') - 1) * 6 + 5 +
        (data.count('g') - 1 ) * 6 + 5 + (data.count('y') - 1) * 6 + 5 + (data.count('o') - 1) * 6
)
print(number)
