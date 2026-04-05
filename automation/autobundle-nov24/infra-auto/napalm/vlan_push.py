from napalm import get_network_driver
import yaml
from jinja2 import FileSystemLoader, Environment

inventory_file = "inv_multi.yaml"


with open(inventory_file, "r") as inv:
    devices = yaml.safe_load(inv)
sw_config_data = open("vlan.yaml", "r")
vlan_data = yaml.safe_load(sw_config_data)
print(vlan_data)
# Load the Jinja2 template from file
template_loader = FileSystemLoader(searchpath=".")
env = Environment(loader=template_loader)
template = env.get_template("vlan.j2")
# print(template)

# Render the template with the data
rendered_output = template.render(device_data=vlan_data)
# print(rendered_output)


username1 = "netg"
password1 = "netg"

driver = get_network_driver("ios")

for device in devices:
        napalm_device = driver(
                hostname=device['host'],
                username=username1,
                password=password1,
        
            )
        napalm_device.open()
        config_list = rendered_output
        vlan_config=config_list

                # Generate the VLAN configuration
        

                # Load the merge candidate configuration
        # print(f"Config being sent to {device['host']}:\n{vlan_config}")
        print("Config being sent (repr):", repr(vlan_config))
        napalm_device.load_merge_candidate(config=vlan_config)
        diffs = napalm_device.compare_config()
        if diffs:
            print(f"Changes for {device['host']}:\n{diffs}")
            napalm_device.commit_config()
            print(f"Configuration committed on {device['hostname']}")
        else:
            print(f"No changes needed on {device['hostname']}")
            napalm_device.discard_config()

        napalm_device.close()
        print(f"Done with {device['hostname']}\n")

# # #                 # Compare the configurations
# # #                 diff = napalm_device.compare_config()
# # #                 if diff:
# # #                     print(f"\nConfiguration changes for {hostname}:\n{diff}")
# # #                     # Ask for confirmation before committing
# # #                     confirm = input(f"Commit changes to {hostname}? (y/n): ")
# # #                     if confirm.lower() == "y":
# # #                         napalm_device.commit_config()
# # #                         print(f"Changes committed to {hostname}")
# # #                     else:
# # #                         napalm_device.discard_config()
# # #                         print(f"Changes discarded for {hostname}")
# # #                 else:
# # #                     print(f"No configuration changes for {hostname}")
# # #                     napalm_device.discard_config()

# # #             except Exception as e:
# # #                 print(f"Error configuring {hostname}: {e}")
# # #                 try:
# # #                     napalm_device.discard_config() # Attempt to discard even if load fails
# # #                 except:
# # #                     pass #Ignore errors discarding.

# # #             finally:
# # #                 try:
# # #                     napalm_device.close()
# # #                 except Exception:
# # #                     pass

# # #         except Exception as e:
# # #             print(f"Error connecting to {hostname}: {e}")

# # # except FileNotFoundError:
# # #     print(f"Error: Inventory file '{inventory_file}' not found.")
# # # except yaml.YAMLError as e:
# # #     print(f"Error: YAML parsing error in '{inventory_file}'.")
# # # except Exception as e:
# # #    print(f"An unexpected error occurred: {e}")


# from napalm import get_network_driver

# driver = get_network_driver("ios")
# device = driver(hostname="192.168.155.45", username="netg", password="netg")
# device.open()
# vlan_config = "hostname KOLKATA"
# print("Config being sent (repr):", repr(vlan_config))
# device.load_merge_candidate(config=vlan_config)
# print(device.compare_config())
# device.commit_config()
# device.close()
# print(repr(vlan_config))