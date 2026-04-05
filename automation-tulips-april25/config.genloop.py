intf_config_data = {
    "intf":"Gi0/1",
    "desc":"Connected to Core switch",
    "speed":1000,
    "duplex":"100MB-full"
}
intf_config_syntax = {
    "intf":"interface {}",
    "desc":"Description {}",
    "speed":"speed {}",
    "duplex":"duplex {}"
    }

for key , value in intf_config_data.items():
    config = intf_config_syntax[key].format(intf_config_data[key])
    print(config)
