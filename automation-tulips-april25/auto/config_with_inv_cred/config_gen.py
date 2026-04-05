import yaml
from netmiko import ConnectHandler
from jinja2 import FileSystemLoader, Environment

intf_data_file = open("config_data.yaml", "r")
sw_config_data = yaml.safe_load(intf_data_file)

# Load the Jinja2 template from file
template_loader = FileSystemLoader(searchpath=".")
env = Environment(loader=template_loader)
template = env.get_template("intf_config.j2")

# Render the template with the data
rendered_output = template.render(data=sw_config_data)
# print(rendered_output)
config_data = rendered_output.splitlines()
# print(output)

inv = open("inv.yaml", "r")
devices = yaml.safe_load(inv)

inv_cred = open("cred.yaml", "r")
cred = yaml.safe_load(inv_cred)

for device in devices:
    net_connect = ConnectHandler(device_type=device["device_type"], ip=device["ip"], username=cred["username"], password=cred["password"])
    net_connect.enable()

    output = net_connect.send_config_set(config_data)
    print(output)

    net_connect.disconnect()