
#sccript without function

import yaml
from jinja2 import FileSystemLoader, Environment
from napalm import get_network_driver

intf_data_file = open("inrfconf_data_lisftofdict.yml", "r")

sw_config_data = yaml.safe_load(intf_data_file)

# print(sw_config_data)

# Load the Jinja2 template from file
template_loader = FileSystemLoader(searchpath=".")
env = Environment(loader=template_loader)
template = env.get_template("sw_config_template.j2")
# print(type(template))

# Render the template with the data
rendered_output = template.render(data_list=sw_config_data)
print(rendered_output)
config_list = rendered_output
print(config_list)


# driver = get_network_driver("ios")
# device = driver(hostname="192.168.29.122", username="netg", password="netg")
# device.open()
# vlan_config = "hostname KOLKATA"
# print("Config being sent (repr):", repr(vlan_config))
# device.load_merge_candidate(config=vlan_config)
# print(device.compare_config())
# device.commit_config()
# device.close()
# print(repr(vlan_config))