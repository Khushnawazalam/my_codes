import yaml
from jinja2 import FileSystemLoader, Environment
from napalm import get_network_driver


def config_gen(sw_config_data,template):
    output=template.render(data_list=sw_config_data)
    # print(output)
    return output

datafile=open("inrfconf_data_lisftofdict.yml","r")
sw_config_data=yaml.safe_load(datafile)
# print(sw_config_data)
template_loader=FileSystemLoader(searchpath=".")
env=Environment(loader=template_loader)
template=env.get_template("sw_data.j2")


output=config_gen(sw_config_data,template)
print(output)




driver = get_network_driver("ios")
device = driver(hostname="192.168.155.65", username="netg", password="netg")
device.open()
vlan_config = output
# print("Config being sent (repr):", repr(vlan_config))
device.load_merge_candidate(config=vlan_config)
print(device.compare_config())
device.commit_config()
device.close()
print(repr(vlan_config))





