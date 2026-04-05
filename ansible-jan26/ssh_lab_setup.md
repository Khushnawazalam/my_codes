# 🔐 SSH Configuration Lab -- SW1, SW2, SW3, R1, R2, R3

> ⚠ **Important Note:**\
> Use IP addresses according to your WiFi/LAN network range.


# 🖧 SW1

``` bash
enable
conf t
hostname SW1
no ip domain-lookup 

interface vlan1
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------

# 🖧 SW2

``` bash
enable
conf t
hostname SW2
no ip domain-lookup 

interface vlan1
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------

# 🖧 SW3

``` bash
enable
conf t
hostname SW3
no ip domain-lookup 

interface vlan1
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------

# 🌐 R1

``` bash
enable
conf t
hostname R1
no ip domain-lookup 

interface GigabitEthernet0/0
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------

# 🌐 R2

``` bash
enable
conf t
hostname R2
no ip domain-lookup 

interface GigabitEthernet0/0
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------

# 🌐 R3

``` bash
enable
conf t
hostname R3
no ip domain-lookup 

interface GigabitEthernet0/0
 no shutdown
 ip address <YOUR_WIFI_RANGE_IP> 255.255.255.0

ip domain-name netg.india

username netg privilege 15 secret india
crypto key generate rsa modulus 2048
ip ssh version 2

line vty 0 4
 transport input ssh
 login local

end
write memory
```

------------------------------------------------------------------------
