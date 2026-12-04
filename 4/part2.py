with open("input.txt") as file:
    data = file.read().splitlines()


barcode = ''.join(data)
print(barcode)

for i in range(1, len(barcode)):
    clean = True
    for j in range(i):
        slice = barcode[j::i]
        slice_set = set(slice)
        if '?' in slice_set:
            slice_set.remove('?')
        if len(slice_set) > 1:
            clean = False
    if clean:
        print(i)
        break
