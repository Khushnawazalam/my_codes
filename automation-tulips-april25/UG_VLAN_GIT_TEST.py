site_info = ["UK", "France", "SGP", "Delhi"]
switch_info = ["Sw1", "SW2", "SW3", "SW4"]
vlan_list = [10, 20, 30, 40]

for site in site_info:
    print(f"Configuration on Site {site}")
    for sw in switch_info:
        print (f"connecting to {sw}")      
        for vlan in vlan_list:
            print(f"vlan {vlan}")
            print(f" name_vlan_{vlan}")

