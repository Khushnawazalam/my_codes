# # Defining funtion
# def session(host=None, port=443, timeout=30, source_address=None): # keyword arguments
#     print(host, port, timeout, source_address)
  
# # Calling yogesh function  
# session(port=80, host='10.1.1.1', timeout=60, source_address="100.1.1.1")


# # Defining funtion
# def session(**amrit): # variable keyword arguments
#     print(amrit)
  
# # Calling yogesh function  
# session(test1="testing1", test2="testing2", test3="testing3", test3="testing2")


# # Defining funtion
# def session(host=None, port=443, timeout=30, source_address=None, **amrit): # variable keyword arguments
#     print(host, port, timeout, source_address, amrit)
#     # print(amrit)
  
# # Calling yogesh function  
# session(port=80, host='10.1.1.1', timeout=60, source_address="100.1.1.1", test1="testing1", test2="testing2", test3="testing3", test4="testing4")



# Defining funtion
def session(a, b, c, *vargs, host=None, port=443, timeout=30, source_address=None, **amrit): # variable keyword arguments
    print(a, b, c)
    print(vargs)
    print(host, port, timeout, source_address)
    print(amrit)

# Calling session function  (positional arguments, variable arguments, keyword arguments, keyword variable arguments)
session(10, 20, 30, 40, 50, 60, port=80, host='10.1.1.1', timeout=60, source_address="100.1.1.1", test1="testing1", test2="testing2", test3="testing3", test4="testing4")