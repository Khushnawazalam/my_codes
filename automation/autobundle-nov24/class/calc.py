class calc:
    def add(a,b):
        sum = a+b
        return sum
    def sub(a,b):
        sub=a-b
        return sub
    def mul(a,b):
        mul=a*b
        return mul
    def div(a,b):
        div=a/b
        return div
    
# s= calc.add(10,125)
# print(s)
# sub = calc.sub(10 , 125)
# print(sub)
# mul=calc.mul(10,125)
# print(mul)
# div=calc.div(10 , 125)
# print(div)

obj1=calc
s=obj1.add(10,50)
print(s)

obj2=calc
s=obj2.add(20,20)
print(s)

obj3=calc
s=obj1.div(10,10)
print(s)