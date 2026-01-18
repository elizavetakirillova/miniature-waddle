# while

# for

# for in collection

counter = 0
while True:
    print("1")
    counter += 1

    if counter > 5:
        break

elements = range(0, 5)
print(elements)

for idx in elements:
    print(idx)

coll = [1, 2, 3, 4, 5, 6]
for idx in coll:
    print(idx + 5)