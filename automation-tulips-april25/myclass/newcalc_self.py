
class calc:

    def __init__(self, a, b):
        self.a = a
        self.b = b
    # function definition
    def sub(self, a, b):
        # operation
        s = a - b
        return s
    def addition(self):
        # operation
        s = self.a + self.b
        return s
    def multiplication(self):
        # operation
        s = self.a * self.b
        return s



class newcalc(calc):

    def div(self):
        return self.a / self.b

# print(__name__)

if __name__ == "__main__":
    obj_a = newcalc(400, 500)

    output1 = obj_a.addition()
    print(output1)

    output2 = obj_a.div()
    print(output2)

    output2 = obj_a.sub(3, 4)
    print(output2)













# obj1 = calc(10, 20)
# output = obj1.addition()
# print(output)

# output = obj1.sub()
# print(output)






# obj2 = calc(100, 200)
# output = obj2.addition()
# print(output)