import yaml
from netmiko import ConnectHandler
from jinja2 import FileSystemLoader , Environment

inv = open("inv_multi.yaml","r")
devices = yaml.safe_load(inv)
print(devices)

config = open("vlan.yaml","r")
vlan= yaml.safe_load(config)

template_loader = FileSystemLoader(searchpath=".")
env=Environment(loader=template_loader)
template =env.get_template("vlan.j2")

render_output = template.render(device_data=vlan)
config_list = render_output.splitlines()
print(config_list)

for device in devices:

    print("Connected to the device.", device["hostname"])
    net_connect = ConnectHandler(device_type=device['device_type'],host=device['host'],username=device['username'],password=device['password'])
    output=net_connect.send_config_set(config_list)
    print("config pushed")
    print(output)

    net_connect.disconnect()
    print("disconnected from devices")

