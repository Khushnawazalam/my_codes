import yaml
from netmiko import ConnectHandler
import pandas as pd
 

# Loading inventory information
inv = open("inv_multi.yaml", "r")
devices = yaml.safe_load(inv)
device_info = {}
for device in devices:
    print("Connected to the device.", device["hostname"])
    net_connect = ConnectHandler(device_type=device['device_type'],host=device['host'],username=device['username'],password=device['password'])
    output = net_connect.send_command("show ip interface brief",use_textfsm=True)
    # # output = net_connect.send_config_from_file('config_gen_data.conf')
# print("configuration PUSH:")
    # print(device)
    device_info[device["hostname"]]=output

    # # Disconnect from the device
    net_connect.disconnect()
    print("Disconnected from the device.")

# print(device_info)

with pd.ExcelWriter("interfaces_by_ds.xlsx",engine="openpyxl") as writer:
    for device,interfaces in device_info.items():
        df=pd.DataFrame(interfaces)
        df.to_excel(writer,sheet_name=device,index=False)
print("Excel file 'interfaces_by_device.xlsx' created successfully.")
