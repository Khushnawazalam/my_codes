intf_config_data={
    "intf":"Gi0/0/1",
    "desc":"Connected to Core switch",
    "speed":1000,
    "duplex":"full"
}

intf_config_syntax={
    "intf":"interface {}",
    "desc":"description {}",
    "speed":"speed {}",
    "duplex":"duplex {}"
}

config = intf_config_syntax["intf"].format(intf_config_data["intf"])
print(config)
config = intf_config_syntax["desc"].format(intf_config_data["desc"])
print(config)
config = intf_config_syntax["speed"].format(intf_config_data["speed"])
print(config)
config = intf_config_syntax["duplex"].format(intf_config_data["duplex"])
print(config)
