import sys

def get_size(obj):
    return sys.getsizeof(obj)

# primitives

var_int = 1099999999999
var_float = 2.2
var_str = "Some text" * 4

for obj in [var_int, var_float, var_str]:
    print(get_size(obj))

# id, type, str, print

print(id(var_int))
print(type(var_float))
print(str(get_size))