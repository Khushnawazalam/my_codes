while(True):
    ip = input("Enter you ip address:")
    ip=ip.split(".")
    if len(ip)==4:
        status=True
        for octet in ip:
            if octet.strip().isnumeric() and (int(octet) >= 0 and int (octet) <=255):
                pass
            else:
                status=False
                print("ip is not valid , ip is either having alnumeric chracter or not between 0-255")
                break
        if status==True: 
            # print(type(ip))       
            if float(ip[0])==10.:
                print("Class A Private ip add")
            elif int(ip[0]) == 172 and 16 <= int((ip[1])) <= 31:
                print("Class B Private ip address")
            elif int(ip[0]) == 192 and int(ip[1]) == 168:
                print("Class C private ip address")
            else: 
                print("ip not from private address")
    else:
        print("ip is not valid , ip is not having 4 octet")
    choice=input("Do you wish to continue(Y/N):")
    if choice.upper() == "Y":
            continue
    else:
            break


        