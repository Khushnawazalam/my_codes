
while(True):
    ip = input("please enter the IP address ")
    if ip.startswith("192") and float(ip[3:7]) >= 16 and float(ip[3:7]) <=31:
        print("Class C IP address")
    elif ip.startswith ("172"):
        print("Class B ")    
    else:
        print("Class Less IP address")    