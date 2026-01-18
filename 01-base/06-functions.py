# simple func

# func as var, aliases

# args пар-ры в сете, kwargs алиас для имен арг кот флап как справочник

# p1 позиционный param именованный,
def mufunc2(p1, *args, param=5, **kwargs):
    for idx in args:
        print(idx)
    for idx in args:
        print(p1, param)
        print(idx)
    print(args, kwargs)

mufunc2(100, 200, name1=5, name2="attr", param=1)