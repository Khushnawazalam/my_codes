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
output = rendered_output.splitlines()
# print(output)

device = {
    "device_type": "cisco_ios",
    "ip": "192.168.200.151",
    "username": "netg",
    "password": "netg"
}

net_connect = ConnectHandler(**device)
net_connect.enable()

output = net_connect.send_config_set(output)
print(output)

net_connect.disconnect()
