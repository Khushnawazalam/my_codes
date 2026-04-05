
class calc:
    # function definition
    def sub(a, b):
        # operation
        s = a - b
        return s
    def addition(a, b):
        # operation
        s = a + b
        return s
    def multiplication(a, b):
        # operation
        s = a * b
        return s

obj1 = calc()
output = obj1.addition(10,20)
print(output)

obj2 = calc()
output = obj2.addition(100,200)
print(output)