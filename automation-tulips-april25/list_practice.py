# # how to remove dublicate number in list
# number = [2,3,4,2,3,4,2,3,4,12,12,3,4,5,44,5,65,3,]
# unique = []
# for num in number:
#     if num not in unique:
#         unique.append(num)
# print(unique)

# student_name = ["Ravi", "sachin","Ravi", "Asit","Arun","Asit","sachin"]
# unique =[]
# for student in student_name:
#       if student not in  unique:
#          unique.append(student)
# print(unique)        


# fruits = ["apple", "banana", "mango", "grape", "orange","orange"]
# unique = []
# for fruit in fruits:
#     if fruit not in unique:
#         unique.append(fruit)
# print(unique)        


# *********************************************************************************************************************************************

#  Indexing 


# numbers = [10, 20, 30, 40, 50]
# print(numbers[0:2])

# numbers = [10, 20, 30, 40, 50]
# print("First:", numbers[0])
# print("Middle:", numbers[len(numbers)//2])
# print("Last:", numbers[-1])

# SUM

# numbers = [1, 2, 3, 4, 5]
# total = sum(numbers)
# print(total)
 
# find the even and odd number 

# nums = [1, 2, 3, 4, 5, 6, 7]
# even = []
# odd  = []
# for num in nums:
#     if num%2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)
# print(even)
# print(odd)        

# Strip method 

# user_input = "   python\n"

# print(user_input.strip())

# text = "   Hello, World!"
# print(text.strip())

# text = "***Important!!!"
# print(text.lstrip("*").rstrip("!"))

# lines = ["  line1  ", "\tline2\n", "\nline3\t"]
# clean = []
# for line in lines:
#     clean.append(line.strip())
# print(clean) 


# lines = ["  Hello World  ", "\tPython\t", "\nCoding\n"]
# new_line = []
# for line in lines:
#     new_line.append(line.strip())
# print(new_line)    

# lines = ["  spaceStart", "\t tabStart", "noSpace"]
# new_line = []
# for item in lines:
#     new_line.append(item.strip())
# print(new_line)