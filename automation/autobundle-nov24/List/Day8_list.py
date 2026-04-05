# - take ip as an input from user
# - check if it has 4 octets
# - check if each octet has value between 0-255
# - find the class of a given ip.

# interface config generation
# interface name
# bandwith
# speed
# description
# 'isdecimal', 'isdigit', isnumeric()




while(True):
    ip = input("Enter your ip:")
    ip = ip.split('.')
    if len(ip) != 4:
        print("IP NOT VALID-1. Enter valid ip")
        continue
    
    for octet in ip:
        if octet.isnumeric():
            octet = int(octet.strip())
        else:
            print("IP NOT VALID-2. Enter valid ip")
            continue
        if octet < 0 or octet > 255:
            print("IP NOT VALID-3. Enter valid ip")
            continue