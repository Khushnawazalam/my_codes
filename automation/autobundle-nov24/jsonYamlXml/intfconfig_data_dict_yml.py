import yaml

datafile=open("intfconfig_data_dict.yml","r")
sw_config_data=yaml.safe_load(datafile)


sw_config_syntax = {
    "intf": "interface {}",
    "desc": "description {}",
    "speed": "speed {}",
    "duplex": "duplex {}"
}
for item in sw_config_data:
   
    for k, v in item.items():
        print(sw_config_syntax[k].format(v))