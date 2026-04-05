def addition(s,m,*chiku):
    print(chiku)
    # s = 0
    for item in chiku:
        # s = s + item
        s += item
    # m = 1
    for item in chiku:
        m *= item    
    return [s , m]

a = 10
b = 20
c = 30
d = 40

# output = addition (a,b,c,d)
# print(output)

s , m = addition(1000,100,a,b,c,d)
print(s , m)
