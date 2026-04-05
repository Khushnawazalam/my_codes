intf_list = [" ethernet1/1/1:1","ethernet1/1/1:2","ethernet1/1/1:3","ethernet1/1/1:4"]
access_port = ["swithport mode access","swithport mode access vlan1"]
trunk_port_config = [" switchport mode trunk", " switchport port trunk allvlan 1"]
description_list = ["Compute-13" , "Compute-14" , "Compute-15" ,"Compute-15"]
device_list = [" KLT-RACK-11-LEAF-1-u21", " KLT-RACK-11-LEAF-1-u22","KLT-RACK-11-LEAF-1-u23"," KLT-RACK-11-LEAF-1-u24"]

for device in device_list:
    print(f"## Configure device{device}")
    for intf in intf_list:
       if intf == "ethernet1/1/1:1" or intf == "ethernet1/1/1:2":
             print(f"interface {intf}")
             for config in trunk_port_config:
                 print(config)
       else:
           print(f"interface {intf}")
           for access in access_port:
               print(access)
                 
         
