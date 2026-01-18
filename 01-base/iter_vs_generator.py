import sys
# Итеретор, генератор

def get_size(obj):
    return sys.getsizeof(obj)

max_value = 10000000

t1 = [idx for idx in range(1, max_value)]
t2 = (idx + 10 for idx in range(1, max_value))

print(get_size(t1))
print(get_size(t2))

l1 = [idx for idx in range(1, 5)]
l2 = [idx + 10 for idx in range(1, 5)]

it = iter(l1)
print(type(it))
print(next(it))
print(next(it))

for idx in it:
    print(f"elem: {idx}")

# это все итератор
# генератор отличается тем, что выпол один раз
# чтобы пол значение снова, нужно создать его еще раз
# не хранит, а высчитвает в кажд ед времени значение