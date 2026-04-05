# for item in range (0,11):
#       if  item != 3 and item != 7:
#         item = item*10
#         print( "vlan " + str(item)  + "\n" + "Name_" "sales " + str(item))
      
vlan = input("Enter the vlan: ")
name = input("Enter the name: ")
vlan_syntex = "vlan {} \nname_{}"
vlan_config = vlan_syntex.format(vlan , name)
# vlan_config = f"vlan{vlan} \nvlan_name {name}"
print(vlan_config)

        

    