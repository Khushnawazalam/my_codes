intf_config_data_list = [{
    "intf":"Gi0/1",
    "desc":"Connected to Core switch",
    "speed":1000,
    "duplex":"100MB-full"
},
{
    "intf":"Gi0/2",
    "desc":"Connected to Primary Router",
    "speed":1000,
    "duplex":"Auto"
},
{
    "intf":"Gi0/3",
    "desc":"Connected to Seconadry Router",
    "speed":1000,
    "duplex":"1000MB-full"
},
{
    "intf":"Gi0/4",
    "desc":"Connected to Server Router",
    "speed":"1GBPS",
    "duplex":"1GBPS-full"
}]

intf_config_syntax = {
    "intf": "interface {}",
    "desc": "description {}",
    "speed": "speed {}",
    "duplex": "duplex {}"     
}


file1 = open("intended_config.txt", "w")
for intf_config_data in intf_config_data_list:
    temp = []
    for key in intf_config_data.keys():
     config = intf_config_syntax[key].format(intf_config_data[key])
    #  print(config)
     file1.write(config + "\n")

file1.close()

# r_file = open("intended_config.txt", "r")
# data = r_file.read()
# print(type(data))

# with open("intended_config.txt", "w") as file1:
#     for intf_config_data in intf_config_data_list:
#         temp = []
#         for key in intf_config_data.keys():
#             config = intf_config_syntax[key].format(intf_config_data[key])
#             #  print(config)
#             file1.write(config + "\n")

# r_file = open("intended_config.txt", "r")
# data1 = r_file.read()
# r_file.close()
# r_file = open("intended_config.txt", "r")
# data2 = r_file.readlines()
# r_file.close()
# # print(type(data))
# print(data1)
# print(data2)
