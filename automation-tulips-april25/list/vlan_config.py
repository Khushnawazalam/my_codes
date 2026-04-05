vlan_list = [10, 20, 30, 40]
device_list = ["sw1", "sw2", "sw3"]
site_list = ["site_a", "site_b", "site_c"]


for site in site_list:
    print(f"Configuring site {site}")
    for device in device_list:
        print(f"Connecting to {device}")
        for vlan in vlan_list:
            print(f"vlan {vlan}")
            print(f" name vlan_{vlan}")
    
