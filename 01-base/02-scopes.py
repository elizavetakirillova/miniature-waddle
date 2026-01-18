a = 100
print(id(a))

def display(obj):
    a = 400
    print(id(a))
    print(obj, a)
'''
display(a)

dd = display
dd(a)
'''

# global, local, __name__

# closure

def mul(a):
    def helper(b):
        return a * b
    return helper

print(mul(5)(2))
print(mul(10)(5))

mul_diff = lambda a, b: a*b

print(mul_diff(1, 3))
print(mul_diff(7, 4))

def fun1(param1):
    def add(param1, param2=100):
        return param1 + param2

    def add1(param1, param2=100):
        return param1 + param2

    def add2(param1, param2=100):
        return param1 + param2

    result = add(param1)
    return result

res = mul(5)