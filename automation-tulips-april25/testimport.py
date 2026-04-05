# import myclass.newcalc_self

from myclass.newcalc_self import calc

############################################
# obj1 = myclass.newcalc_self.calc(100,200)

# obj1.sub(30, 20)
############################################

objnew = calc(300, 200)

output = objnew.sub(30, 20)
addvalue = objnew.addition()
print(output)
print(addvalue)