def calculate(action, a, b):
    result = action(a, b)
    action_name = action.__name__
    print(f"{action_name}({a}, {b}) = {result}")
    return result

def add(a, b): return a + b

def mul(a, b): return a * b

foo = calculate(add, 2, 3)
print(f"{foo=}")
bar = calculate(mul, 2, 3)
print(f"{bar=}")
