#reading the file 
# myfile=open("vlan_data.txt","r")
# data=myfile.readlines()
# # for item in data:
# #     print(item.strip("\n"))

myfile=open("vlan_data.txt","a")

p_data ="this the test to wirte a file, second time "

myfile.write(p_data)


