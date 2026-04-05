# interface HundredGigE0/1/0/7.4020 description ##  To Kyoto_Mring  ##:SRv6
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 point-to-point
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 address-family ipv6 unicast
# router isis Mring_2602 interface HundredGigE0/1/0/7.4020 address-family ipv6 unicast metric 10

conf=[
    {
    "intf" : "HundredGigE0/1/0/7",
     "desc" : " description ##  To _Mring  ##:SRv6",
     "isis" : "Mring_2602",
     "metric" : "10"
    },
    {
    "intf" : "HundredGigE0/1/0/8",
     "desc" : " description ##  To o_Mring  ##:SRv6",
     "isis" : "Mring_2609",
     "metric" : "100"

    },
     {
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
for interface in conf:
    for key,value in interface.items():
        print(conf_syntex[key].format(value))

