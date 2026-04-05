import yaml
from jinja2 import FileSystemLoader, Environment


intf_data_file = open("config_data.yaml", "r")
sw_config_data_list = yaml.safe_load(intf_data_file)

# Load the Jinja2 template from file
template_loader = FileSystemLoader(searchpath=".")
env = Environment(loader=template_loader)
template = env.get_template("intf_config.j2")

# Render the template with the data
rendered_output = template.render(data_list=sw_config_data_list)
print(rendered_output)
# output = rendered_output.splitlines()
# print(output)