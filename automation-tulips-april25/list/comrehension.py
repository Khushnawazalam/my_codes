


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# even = []
# for num in numbers:
#     if num % 2 == 1:
#         even.append(num)

even = [num for num in numbers if num % 2 == 0]

print(even)


