
intf_config_data = {
    "intf": "Gigabit0/1",
    "desc": "Connected to server-1",
    "speed": 1000,
    "duplex": "full"     
}

intf_config_syntax = {
    "intf": "interface {}",
    "desc": "description {}",
    "speed": "speed {}",
    "duplex": "duplex {}"     
}

# intf_data = "gig0/10" 
intf_config_data["intf"]

# intf_syntax = "interface {}"
intf_config_syntax["intf"]

# config = intf_syntax.format(intf_data)


# for key, value in intf_config_data.items():
#     # print(key)
#     config = intf_config_syntax[key].format(intf_config_data[key])
#     print(config)

for key in intf_config_data.keys():
    # print(key)
    config = intf_config_syntax[key].format(intf_config_data[key])
    print(config)


