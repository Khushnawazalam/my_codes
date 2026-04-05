
def ip_check(ip):
    ip = ip.split('.')
    if len(ip) == 4:
        for octet in ip:
            if octet.isnumeric():
                octet = int(octet)
                if octet < 0 or octet > 255:
                    if int(ip[0])==10:
                        # print("Class A private ip add")
                        return "Class A private ip add"
                    elif int(ip[0]) == 172 and 16 <= int(ip[1]) <= 31:
                        return "Class B Private ip add"
                        
                    elif int(ip[0]) == 192 and int(ip[1]) == 168:
                        return "Class C Private ip add"
                    else:
                        return "not a Private ip"  
                        break 
                else:
                    return "Ip not valid , as its not between 0-255"
                    break
            else:
                return "Its not all numberic"
                break
                
    else:
        return "IP is not of 4 octet"

while True:
    ip=input("Enter your ip")
    result=ip_check(ip)
    print(result)