import yaml

datafile=open("intfconfig_data_listofdict.yml","r")
sw_config_data=yaml.safe_load(datafile)
# print(sw_config_data)

sw_config_syntax = {
    "intf": "interface {}",
    "desc": "description {}",
    "speed": "speed {}",
    "duplex": "duplex {}"
}
for switch in sw_config_data:
    for k, v in switch.items():
        print(sw_config_syntax[k].format(v))