import ipaddress

def is_valid_ip(des_ip,src_ip):
    try:
        ipaddress.ip_address(des_ip)
        ipaddress.ip_address(src_ip)
        return True
    except ValueError:
        return False
    
while(True):
    dst_ip = input("Enter destination ip:")
    src_ip = input("Enter Source ip:")

    if not is_valid_ip(dst_ip , src_ip):
        print("Not a valid ip add")
        continue
    # command = "ping {} source {}"
    # conf = command.format(dst_ip,src_ip)
    conf = f"ping {dst_ip} source {src_ip}"
    print(conf)
    choice = input("Do you want to continue : Y/N ")
    if choice.lower() == "y":
        continue
    else:
        break

