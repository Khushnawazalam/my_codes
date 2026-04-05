# interface HundredGigE0/1/0/7.4020 description ##  To Kyoto_Mring  ##:SRv6
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 point-to-point
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 address-family ipv6 unicast
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 address-family ipv6 unicast metric 10

conf=[
    {
    "name": "device1",
    "intf" : "HundredGigE0/1/0/7",
     "desc" : " description ##  To _Mring  ##:SRv6",
     "isis" : "Mring_2602",
     "metric" : "10"
    },
    {
    "name": "device2",
    "intf" : "HundredGigE0/1/0/8",
     "desc" : " description ##  To o_Mring  ##:SRv6",
     "isis" : "Mring_2609",
     "metric" : "100"

    },
    
     {
    "name": "device3",
    "intf" : "HundredGigE0/1/0/9",
     "desc" : " description ##  To y_Mring  ##:SRv6",
     "isis" : "router isis Mring_2600",
     "metric" : "1000"

    }
    ]


conf_syntex= {
    "intf": "interface {}",
    "desc": "description {}",
    "isis": "router isis {}",
    "metric": "router isis Mring_2600 address-family ipv6 unicast metric {}"
}
for device in conf:
    device_name = device["name"]  # Get the device name
    filename = f"{device_name}.txt"  # Create the filename
# file1=open("intended config.txt","w")
    with open(filename,"w") as file1:
    # for interface in conf:
        for key,value in device.items():
            if key == "name":
                 continue
            config=conf_syntex[key].format(value)
        # print(config)
            file1.write(config+ "\n")
# file1.close()
# file1=open("intended config.txt","w")
# file1.write(config+ "\n")
r_file=open("intended config.txt","r")
# data=r_file.read() #this will print config as string

# data=r_file.readlines() #this will print config as string
# print(data)

