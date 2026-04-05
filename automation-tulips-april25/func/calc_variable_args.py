
# function definition
def calc_func(sub, m, *hp):
    # operation
    print(hp)
    s = 0
    for item in hp:
        # s = s + item
        s += item
        
    # m = 1
    for item in hp:
        # s = s * item
        m *= item
        
    # sub = 400
    for item in hp:
        # s = s - item
        sub -= item
        
    # return s, m, sub
    return [s, m, sub]

# inputs
a = 10
b = 20
c = 30
d = 60


# Calling function
# output = addition(a, b, c, d, 10, 20, 39, 49)
# print(output)

# sum , mul, subst = calc_func(a, b, c, d, 10, 20, 39, 49)
# print(sum, mul, subst)

output = calc_func(300, 100, 10, 20, 30, 10, 20, 39, 49)

print(output)