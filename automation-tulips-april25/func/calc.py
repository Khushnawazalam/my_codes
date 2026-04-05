# # function definition
# def addition(a, b):
#     # operation
#     s = a + b
#     return s

# # inputs
# c = 10
# d = 20

# # Calling function
# output = addition(c, d)
# print(output)
# # print(a)
# print(c)


# function definition
def addition(a, b):
    # operation
    a = a + 30
    print("Value of a inside function", a)
    s = a + b
    return s

# inputs
a = 10
b = 20

# Calling function
output = addition(a, b) 
print(output)
print("Value of a outside of the function", a)
