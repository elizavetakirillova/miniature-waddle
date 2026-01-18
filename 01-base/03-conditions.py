# if

# if-else

# ternary operation

cond = 100 > 150

def is_true(param1):
    if param1 > 100:
        return True
    if param1 > 200:
        return False
    if param1 > 500:
        return False

    return False

if cond:
    print("yes")
elif cond + 5 < 200:
    print("elif")
else:
    print("no")

param = 100 if cond else (200 if cond else 300)
print(param)