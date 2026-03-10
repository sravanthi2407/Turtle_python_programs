def add(x,y):
    return x+y
def sub(x,y):
    return x-y
def mul(x,y):
    return x*y
def div(x,y):
    return x/y
def calculator(other_def_func,x,y):
    output=other_def_func(x,y)
    print(output)
calculator(add,24,22)
calculator(sub,24,22)
calculator(mul,24,22)
calculator(div,24,22)