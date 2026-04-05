
# Sites=["Noida","Gurgaon","Bangaluru"]
# device_IP=["102.1.1.1","103.1.1.1","104.1.1.1"]
# vlans = [2,3,4,5,6]

# for place in Sites:
#     print("Configuring sites", place)
#     for Device in device_IP:
#         print("Configuring Devices" , Device)
#         for item in vlans:
#             print("configuring Vlan" , item)



# ---------------------------------------------------



# intf_list = ["gig0/1", "gig0/2", "gig0/3"]
# access_intf_config = ["description user port",
#                "switchport mode access", 
#                "switchport access vlan 10", 
#                "speed 1000", "duplex full"
#                ]
# trunk_intf_config = ["description user port",
#                "switchport mode trunk", 
#                "switchport allowed vlan add 10", 
#                "speed 1000", "duplex full"
#                ]
# for intf in intf_list:
#     print("!")
#     print("interface", intf)
#     if intf == "gig0/2":
#         # print("interface", intf)
#         for config in trunk_intf_config:
#             print(" ", config)
#     else:        
#         # print("interface", intf)
#         for config in access_intf_config:
#             print(" ", config)

# -----------------------------------------------------

interface =["Gigabit0/1","Ethernet1/1","Hundredgig0/0"]
access_config=["description connected to backbone",
               "switch port mode access" , 
               "switch access vlan 10",
               "speed 1000"
               "duplex full"]
Trunk_config=["description connected to backbone",
               "switch port mode Trunk" , 
               "switchport allowed vlan add 10 ",
               "speed 1000"
               "duplex full"]
for int in interface:
    print("interface ", int)
    if int == "Hundredgig0/0":
        for item in Trunk_config:
            print("\t",item)
    else:
        for item in access_config:
            print("\t",item)