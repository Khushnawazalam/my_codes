class calc:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        return self.a+self.b
    def sub(self):
        return self.a-self.b
class mycalc(calc):
    def mul(self,c):
        return self.a*self.b*c
    def add(self,d):
        return self.a+self.b+d
obj1=mycalc(10,20)
var=obj1.add(2)
var3=obj1.sub()
var2=obj1.mul(3)
print(var)
print(var2)
print(var3)



