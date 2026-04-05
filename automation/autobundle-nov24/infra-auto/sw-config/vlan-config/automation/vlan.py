import yaml
from netmiko import ConnectHandler
from jinja2 import FileSystemLoader, Environment

# Loading inventory information
inv = open("inv.yaml", "r")
devices = yaml.safe_load(inv)

# Loading YAML data
sw_config_data = open("vlan.yaml", "r")
vlan_data = yaml.safe_load(sw_config_data)

# Load the Jinja2 template from file
template_loader = FileSystemLoader(searchpath=".")
env = Environment(loader=template_loader)
template = env.get_template("vlan.j2")
# print(template)

# Render the template with the data
rendered_output = template.render(device_data=vlan_data)
# print(rendered_output)
config_list = rendered_output.splitlines()
print(config_list)

# for device in devices:
print("Connected to the device.", devices["hostname"])
net_connect = ConnectHandler(device_type=devices['device_type'],host=devices['host'],username=devices['username'],password=devices['password'])
output = net_connect.send_config_set(config_list)
        # # output = net_connect.send_config_from_file('config_gen_data.conf')
print("configuration PUSH:")
print(output)

    # # Disconnect from the device
net_connect.disconnect()
print("Disconnected from the device.")