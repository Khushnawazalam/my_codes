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

devices = [{
            "device_type": "cisco_ios",
            "ip": "192.168.200.151",
            "username": "netg",
            "password": "netg"
        },
        {
            "device_type": "cisco_ios",
            "ip": "192.168.200.152",
            "username": "netg",
            "password": "netg"
        },
        {
            "device_type": "cisco_ios",
            "ip": "192.168.200.153",
            "username": "netg",
            "password": "netg"
        }        
    ]

for device in devices:
    net_connect = ConnectHandler(**device)
    net_connect.enable()

    output = net_connect.send_config_set(config_data)
    print(output)

    net_connect.disconnect()
