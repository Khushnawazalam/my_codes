
# Posination Argument 
# def add(a,b,c,d):
#     e=a+b+c+d
#     return e


# x=10
# y=10
# z=10
# l=10

# output=add(x,y,z,l)
# print(output)


# taking input from user and typecasting it into int else getting concatinate
# def add(a,b,c,d):
#     e=a+b+c+d
#     return e


# x=int(input("Enter value of x:"))
# y=int(input("Enter value of y:"))
# z=int(input("Enter value of z:"))
# l=int(input("Enter value of l:"))

# output=add(x,y,z,l)
# print(output)

####### Variable Argument

# def add(*arg):
#     sum=0
#     for item in arg:
#         sum=sum+item
#     return sum
  
# x=int(input("Enter Value of x:"))
# y=int(input("Enter Value of y:"))
# z=int(input("Enter Value of z:"))
# output=add(x,y,z,11,10,1,2)
# print(output)


########Keyword Argument


# def add_values(p,q):
#     add=p+q
#     return add

# sum=add_values(p="x",q="x")
# print(sum)


####keyword variable aruguments

# def add(**kwargs):
#     print(kwargs)

# add(timeout="100",ssl="10",port="1200")

def add(a,b,c,*arg,p,q,**kwarg):
   print(a,b,c,arg,p,q,kwarg)
   return add
a=300
b=400
c=500
add(a,b,c,1,1,1,1,1,1,1,0,21,p=100,q=200,port=22,timeout=100,ssl=12)