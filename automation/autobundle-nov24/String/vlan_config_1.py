# for item in range (2,11):
    # if item != 3 and item != 7 : 
    #     print("vlan" + str(item*10))
    #     print("name" ,"name_" +str(item*10))
    # item = item*10
    # if item !=30 and item !=70:
    #     print("vlan" + str(item) +"\n"+ "name" ,"name_" + str(item))
    #     # print("name" ,"name_" +str(item))

vlan = input("Enter the vlan:")
vlan_name = input("Enter the vlan name:")
config = f" vlan {vlan} \n name {vlan_name}"
print(config)