import  ipaddress

def is_valid_ip(ip):
    try:
        ipaddress.ip_address(ip)
        return True
    except ValueError:
        return False
  
while True:
    ip = input("enter your add (enter 'exit' to quit):")
    if ip.lower() == 'exit':
        break
    if not is_valid_ip(ip):
        print ("It's not a valid ip add")
        continue
    if  ip == "10.":
        print("Its class A private ip add")
    elif    ip == "172." and float(ip[4:7]) >= 16. and float(ip[4:7]) <= 31.:
        print("Its class B private ip add")
    elif    ip == "192.168":
        print("Its class C private ip add")
    else:
        print("Its not a Private IP add")
        choice = input("DO you want to continue(Yes/No):")
    if choice.lower() == "yes":
        continue
    else:
            break
    
