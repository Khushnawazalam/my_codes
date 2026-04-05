import yaml
from netmiko import ConnectHandler
import pandas as pd
from openpyxl import Workbook 
# import getpass

# Prompt user for credentials
# username= input("Username:")
# password= getpass.getpass("Password:")
username = "netg"
password = "netg"

# Loading inventory information
inv = open("inv_multi.yaml", "r")
devices = yaml.safe_load(inv)
device_info = {}
for device in devices:
    net_connect = ConnectHandler(device_type=device['device_type'],host=device['host'],username=username,password=password)
    output = net_connect.send_command("show ip interface brief",use_textfsm=True)
    device_info[device["hostname"]]=output
    print(device_info.keys())



wb = Workbook()
wb.remove(wb.active)
for device_name, interface in device_info.items():
    ws=wb.create_sheet(title=device_name)
    header_custome=["interface","ip_address","L1 status","L2 Status"]
    ws.append(list(header_custome))
    header=interface[0].keys()
    print(interface[0].keys())
    for i in interface:
        ws.append(i[h] for h in header)

wb.save("interfaces_by_devices_openxyl.xlsx")
print("Excel file 'interfaces_by_device_openpyxl.xlsx' created successfully.")

