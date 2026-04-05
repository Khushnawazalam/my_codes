import yaml

intf_config_data_list = [{
    "intf":"Gi0/1",
    "desc":"Connected to Core switch",
    "speed":1000,
    "duplex":"100MB-full"
},
{
    "intf":"Gi0/2",
    "desc":"Connected to Primary Router",
    "speed":1000,
    "duplex":"Auto"
},
{
    "intf":"Gi0/3",
    "desc":"Connected to Seconadry Router",
    "speed":1000,
    "duplex":"1000MB-full"
},
{
    "intf":"Gi0/4",
    "desc":"Connected to Server Router",
    "speed":"1GBPS",
    "duplex":"1GBPS-full"
}]



test_yaml_data = yaml.dump(intf_config_data_list)

w_file = open("converted-to-yml.yaml", 'w')

w_file.write(test_yaml_data)