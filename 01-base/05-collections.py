# list

# set

# tuple

# dict (справочник)

# list конвертирует некоторую кол-ю в список
l1 = list([1, 2, 3, 4, 5, 6])
# неизменяемый
l2 = [1, 2, 3, 4, 5, 6, 1, 2, 3]

s1 = {1, }
s2 = set(l2)
print(s2)

t1 = (1, 2, 3, 4, 5)
t2 = tuple(s2)
# t2 изменять не можем

#l2.append(50)
#t2 = tuple(l2) # старый tuple перезатрется
#t2[0] = 5

m1 = {1: 100, "100": 200, "200": "300"}
m2 = dict([(1, 2), (2, 2), (3, 3)])

print(m2)

for idx in l2:
    print(idx)

for k, v in m2.items():
    print(k, v)
for k in m2:
    print(k)