import napalm
import yaml
# import getpass

# Loading inventory information
inv = open("inv_multi.yaml", "r")
devices = yaml.safe_load(inv)
print(devices)

# username1 = "netg"
# password1= "netg"
# driver = napalm.get_network_driver("ios")
# for device in devices:
#         hostname = device['host']
#         napalm_device = driver(
#                 hostname=device['host'],
#                 username=username1,
#                 password=password1,)

#         napalm_device.open()
        # output=napalm_device.get_facts()
        # output=napalm_device.get_vlans()
        # print(output.items())
        # device_info[device["hostname"]]=output
        # print(device_info.keys())