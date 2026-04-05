# Ansible Class 4 (Cisco IOS)

## Folder structure

```text
project-root/
├─ inventories/
│  └─ inventory.ini
└─ playbooks/
   └─ sw-intf.yaml
```

## inventories/inventory.ini

```ini
################################
# SWITCHES
################################
[switches]
SW1 ansible_host=192.168.199.202
SW2 ansible_host=192.168.199.203
SW3 ansible_host=192.168.199.194

################################
# ROUTERS
################################
[routers]
R1 ansible_host=192.168.199.198
R2 ansible_host=192.168.199.195
R3 ansible_host=192.168.199.191

################################
# COMMON NETWORK VARIABLES
################################
[network:children]
switches
routers

[network:vars] # group vars 
ansible_user=netg
ansible_password=india
ansible_network_os=cisco.ios.ios
ansible_connection=network_cli
ansible_network_os=ios
```

## Quick reference link

- Cisco IOS Ansible Collection: https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/index.html

---

## Modules used (one-liners)

- **debug**: prints values during a run (great for verifying vars).
- **cisco.ios.ios_facts**: collects structured IOS facts (hostname/version/interfaces/neighbors/IPs).
- **set_fact**: creates variables during the play (usually after parsing module output).

---

### Step 1 — Task 10: Print Ansible user

**Module:** `debug`  
**Example:** prints `ansible_user` so inventory vars are confirmed.

**playbooks/sw-intf.yaml**
```yaml
- name: SWITCH INTERFACE INFORMATION
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "10 PRINTING ANSIBLE USER"
      debug:
        msg: "{{ ansible_user }}"
```

**Run**
```bash
ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1
```

**Output**
```text
$ ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1

PLAY [SWITCH INTERFACE INFORMATION] ********************************************

TASK [10 PRINTING ANSIBLE USER] ************************************************
ok: [SW1] => {
    "msg": "netg"
}

PLAY RECAP *********************************************************************
SW1                        : ok=1    changed=0    unreachable=0    failed=0
```

---

### Step 2 — Add Task 20: Collect device facts

**Module:** `cisco.ios.ios_facts`  
**Example:** collects facts used for parsing in the next steps.

**playbooks/sw-intf.yaml**
```yaml
- name: SWITCH INTERFACE INFORMATION
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "10 PRINTING ANSIBLE USER"
      debug:
        msg: "{{ ansible_user }}"

    - name: "20 GET DEVICE INFO"
      cisco.ios.ios_facts:
        gather_subset: all
      register: output
```

**Run**
```bash
ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1 -vv
```

**Output (ios_facts output included)**
```text
$ ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1 -vv

PLAY [SWITCH INTERFACE INFORMATION] ********************************************

TASK [10 PRINTING ANSIBLE USER] ************************************************
ok: [SW1] => {
    "msg": "netg"
}

TASK [20 GET DEVICE INFO] ******************************************************
ok: [SW1] => {
  "ansible_facts": {
    "ansible_net_all_ipv4_addresses": [
      "192.168.199.202"
    ],
    "ansible_net_all_ipv6_addresses": [],
    "ansible_net_api": "cli",
    "ansible_net_filesystems": [
      "flash:"
    ],
    "ansible_net_filesystems_info": {
      "flash:": {
        "spacefree_kb": 236544,
        "spacetotal_kb": 524288
      }
    },
    "ansible_net_gather_subset": [
      "all"
    ],
    "ansible_net_hostname": "SW1",
    "ansible_net_image": "flash:c2960x-universalk9-mz.152-7.E4.bin",
    "ansible_net_interfaces": {
      "GigabitEthernet1/0/1": {
        "bandwidth": 1000000,
        "description": "",
        "duplex": "auto",
        "ipv4": [],
        "lineprotocol": "up",
        "macaddress": "50:00:00:11:22:33",
        "mediatype": "10/100/1000BaseTX",
        "mtu": 1500,
        "operstatus": "up",
        "speed": "auto",
        "type": "Gigabit Ethernet"
      },
      "GigabitEthernet1/0/2": {
        "bandwidth": 1000000,
        "description": "To-Host",
        "duplex": "auto",
        "ipv4": [],
        "lineprotocol": "down",
        "macaddress": "50:00:00:11:22:34",
        "mediatype": "10/100/1000BaseTX",
        "mtu": 1500,
        "operstatus": "down",
        "speed": "auto",
        "type": "Gigabit Ethernet"
      },
      "Vlan1": {
        "bandwidth": 100000,
        "description": "MGMT",
        "duplex": "auto",
        "ipv4": [
          {
            "address": "192.168.199.202",
            "subnet": "255.255.255.0"
          }
        ],
        "lineprotocol": "up",
        "macaddress": "50:00:00:AA:BB:CC",
        "mtu": 1500,
        "operstatus": "up",
        "speed": "auto",
        "type": "EtherSVI"
      }
    },
    "ansible_net_iostype": "IOS",
    "ansible_net_model": "WS-C2960X-24TS-L",
    "ansible_net_neighbors": {
      "GigabitEthernet1/0/1": [
        {
          "capabilities": [
            "router"
          ],
          "host": "R1",
          "platform": "ISR4321",
          "port": "GigabitEthernet0/0"
        }
      ]
    },
    "ansible_net_serialnum": "FOC1234X0AB",
    "ansible_net_uptime": 987654,
    "ansible_net_version": "15.2(7)E4"
  },
  "changed": false
}

PLAY RECAP *********************************************************************
SW1                        : ok=2    changed=0    unreachable=0    failed=0
```

---

### Step 3 — Add Task 30: Parse facts into variables

**Module:** `set_fact`  
**Example:** stores:
- `sw_mgmt_ip` from `ansible_net_all_ipv4_addresses[0]`
- `sw_image` from `ansible_net_image`

**playbooks/sw-intf.yaml**
```yaml
- name: SWITCH INTERFACE INFORMATION
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "10 PRINTING ANSIBLE USER"
      debug:
        msg: "{{ ansible_user }}"

    - name: "20 GET DEVICE INFO"
      cisco.ios.ios_facts:
        gather_subset: all
      register: output

    - name: "30 SET DEVICE FACTS"
      set_fact:
        sw_mgmt_ip: "{{ output['ansible_facts']['ansible_net_all_ipv4_addresses'][0] }}"
        sw_image: "{{ output['ansible_facts']['ansible_net_image'] }}"
```

**Run**
```bash
ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1 -vv
```

**Output**
```text
$ ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1 -vv

PLAY [SWITCH INTERFACE INFORMATION] ********************************************

TASK [10 PRINTING ANSIBLE USER] ************************************************
ok: [SW1] => {
    "msg": "netg"
}

TASK [20 GET DEVICE INFO] ******************************************************
ok: [SW1] => (output omitted here for readability; same as Step 2)

TASK [30 SET DEVICE FACTS] *****************************************************
ok: [SW1] => {
    "ansible_facts": {
        "sw_image": "flash:c2960x-universalk9-mz.152-7.E4.bin",
        "sw_mgmt_ip": "192.168.199.202"
    },
    "changed": false
}

PLAY RECAP *********************************************************************
SW1                        : ok=3    changed=0    unreachable=0    failed=0
```

---

### Step 4 — Add Task 40: Print stored values

**Module:** `debug`  
**Example:** prints the variables created in Step 3.

**playbooks/sw-intf.yaml**
```yaml
- name: SWITCH INTERFACE INFORMATION
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "10 PRINTING ANSIBLE USER"
      debug:
        msg: "{{ ansible_user }}"

    - name: "20 GET DEVICE INFO"
      cisco.ios.ios_facts:
        gather_subset: all
      register: output

    - name: "30 SET DEVICE FACTS"
      set_fact:
        sw_mgmt_ip: "{{ output['ansible_facts']['ansible_net_all_ipv4_addresses'][0] }}"
        sw_image: "{{ output['ansible_facts']['ansible_net_image'] }}"

    - name: "40 DEBUG STORED VALUES"
      debug:
        msg:
          - "Mgmt IP: {{ sw_mgmt_ip }}"
          - "Image: {{ sw_image }}"
```

**Run**
```bash
ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1
```

**Output**
```text
$ ansible-playbook -i inventories/inventory.ini playbooks/sw-intf.yaml --limit SW1

PLAY [SWITCH INTERFACE INFORMATION] ********************************************

TASK [10 PRINTING ANSIBLE USER] ************************************************
ok: [SW1] => {
    "msg": "netg"
}

TASK [20 GET DEVICE INFO] ******************************************************
ok: [SW1]

TASK [30 SET DEVICE FACTS] *****************************************************
ok: [SW1]

TASK [40 DEBUG STORED VALUES] **************************************************
ok: [SW1] => {
    "msg": [
        "Mgmt IP: 192.168.199.202",
        "Image: flash:c2960x-universalk9-mz.152-7.E4.bin"
    ]
}

PLAY RECAP *********************************************************************
SW1                        : ok=4    changed=0    unreachable=0    failed=0
```

---

## Warnings (quick meaning + fix)

### `[WARNING]: ansible-pylibssh not installed, falling back to paramiko`

**Meaning:** `pylibssh` isn’t installed, so Ansible switches to Paramiko.

**Fix (optional):**
```bash
pip install ansible-pylibssh
```

---

### `[WARNING]: ansible-pylibssh not installed, falling back to paramiko`
### `[ERROR]: paramiko is not installed: No module named 'paramiko'`

**Meaning:** fallback to Paramiko happened, but Paramiko is missing too → SSH can’t run.

**Fix:**
```bash
pip install paramiko
```

**Tip:** install inside the same venv that runs `ansible-playbook`.
