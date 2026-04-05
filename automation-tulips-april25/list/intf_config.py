device_list = ["sw1", "sw2", "sw3"]
cust_list = ["cus_x", "cus_y", "cus_z"]
site_list = ["site_a", "site_b", "site_c"]
intf_list = ["gig0/1", "gig0/2", "gig0/3", "gig0/4"]
access_port_config_list = ["swithport mode access", "switchport access vlan 10"]
trunk_port_config_list = ["switchport mode trunk", "switchport trunk allowed vlan add 10"]

for cus in cust_list:
    print(f"$$$$$$$$$$$$$$$ Configuring Customer {cus} $$$$$$$$$$$$$$$$$$$$")
    for site in site_list:
        print(f"$$$$$$$$$$$$$$$ Configuring Site {site} $$$$$$$$$$$$$$$$$$$$")
        for device in device_list:
            print(f"### configuring device {device} ###")
            for intf in intf_list:
                if intf == "gig0/1" or intf == "gig0/2":
                    print(f"interface {intf}")
                    for config in trunk_port_config_list:
                        print(config)
                else:
                    print(f"interface {intf}")
                    for config in access_port_config_list:
                        print(config)



