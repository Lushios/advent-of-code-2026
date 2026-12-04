from itertools import product

def calculate_barcode_score(code):
    for i in range(1, len(code)):
        substr = code[:i]
        new_str = substr * (len(code) // i) + substr[:len(code) % i]
        if new_str == code:
            return i
    return len(code)

def find_optimal_barcode_score(code):
    chars = set(code)
    if chars == {'?'}:
        return 1
    if '?' in chars:
        chars.remove('?')
    questions_number = code.count('?')
    combos = product(chars, repeat=questions_number)
    barcode_score = 999999
    for combo in combos:
        new_str = code
        for i in range(questions_number):
            new_str = new_str.replace('?', combo[i], count=1)
        score = calculate_barcode_score(new_str)
        if score < barcode_score:
            barcode_score = score
    return barcode_score



with open("input.txt") as file:
    data = file.read().splitlines()


result = 0

for barcode in data:
    score = find_optimal_barcode_score(barcode)
    result += score

print(result)
