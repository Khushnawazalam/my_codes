num = 1
while(num <= 10):
    ip = input("Enter your ip:").strip().split(".")
    print(ip)
    if ip.startswith("10."):
        print("CLass A private ip address")
    elif ip.startswith("192.168."):
        print("CLass C private ip address")
    elif ip.startswith("172") and float(ip[4:7]) >= 16. and float(ip[4:7]) <= 31.:
        print("Class B private ip")
    else:
        print("NOT a private ip")   
    
    choice = input("Do you want to continue (Y/N):")
    if choice.upper() != "Y":
        break
    num = num + 1

print("after exit")
        