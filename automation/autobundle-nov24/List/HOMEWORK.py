while(True):
    ip = input("Enter the ip add: ")
    ip = ip.split('.')
    if len(ip) == 4:
        for octet in ip:
            if octet.isnumeric():
                octet = int(octet)
                if octet < 0 or octet > 255:
                    if int(ip[0])==10:
                        print("Class A private ip add")
                    elif int(ip[0]) == 172 and 16 <= int(ip[1]) <= 31:
                        print("Class B Private ip add")
                        
                    elif int(ip[0]) == 192 and int(ip[1]) == 168:
                        print("Class C Private ip add")
                    else:
                        print("not a Private ip")   
                        break 
                else:
                    print("Ip not valid , as its not between 0-255")
                    break
            else:
                print("Its not all numberic")
                break
                  
    else:
        print("IP is not of 4 octet")