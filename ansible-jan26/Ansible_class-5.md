
# Ansible Class 5 :

Modules used:
- `cisco.ios.ios_command`
- `cisco.ios.ios_config`

---

## 📁 Folder Structure

```text
ansible_project/
├── ansible.cfg
├── inventory/
│   └── network.ini
├── playbooks/
│   ├── switch_ex1.yaml
│   ├── switch_ex2.yaml
│   ├── sw_ex3.yaml
│   └── tasks/
│       └── check.yaml
```

---

## 📦 Inventory (`inventory/network.ini`)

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

[network:vars]
ansible_user=netg
ansible_password=india
ansible_network_os=cisco.ios.ios
ansible_connection=network_cli
```

---

## ⚙️ ansible.cfg (Disable Deprecation Warnings)

```ini
[defaults]
inventory = inventory/network.ini
deprecation_warnings = False
host_key_checking = False
```

This suppresses **pink deprecation warnings** printed by Ansible collections.

---

## 🧠 stdout vs stdout_lines

| Attribute | Meaning |
|---------|--------|
| stdout | Raw CLI output as a single string |
| stdout_lines | CLI output split into readable lines (list) |
| Preferred | `stdout_lines` (easy indexing & parsing) |

---

# 🧪 Exercise 1 – ios_command (stdout vs stdout_lines)

## playbooks/switch_ex1.yaml

```yaml
---
- name: Play A
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "1010 RUN SHOW VERSION ON REMOTE DEVICE"
      cisco.ios.ios_command:
        commands:
          - show version
      register: ver

    - name: "1020 DISPLAY IOS VERSION"
      debug:
        var: ver["stdout_lines"]
```

### ▶️ Playbook Run

```text
TASK [1010 RUN SHOW VERSION ON REMOTE DEVICE]
ok: [SW1]
ok: [SW2]
ok: [SW3]
```

### 📤 Output (with stdout + stdout_lines)

```text
ver:
  stdout:
    - Cisco IOS Software, vios_l2 Software...
  stdout_lines:
    -
      - Cisco IOS Software, vios_l2 Software...
      - Technical Support: http://www.cisco.com/techsupport
      - ROM: Bootstrap program is IOSv
      - ...
```

✅ `stdout` is raw and unreadable  
✅ `stdout_lines` is structured and usable

---

# 🧪 Exercise 2 – stdout_lines Indexing

```yaml
- name: "1020 DISPLAY IOS VERSION"
  debug:
    var: ver["stdout_lines"]
```

### ▶️ Output

```text
ok: [SW1] => {
  "ver["stdout_lines"]": [
    [
      "Cisco IOS Software, vios_l2 Software (vios_l2-ADVENTERPRISEK9-M)...",
      "SW1 uptime is 1 day, 9 hours, 30 minutes",
      "System image file is "flash0:/vios_l2-adventerprisek9-m"",
      "Configuration register is 0x0"
    ]
  ]
}
```

---

# 🧪 Exercise 3 – Pre-check / Config / Post-check

## playbooks/sw_ex3.yaml

```yaml
---
- name: SWITCH INTERFACE INFORMATION
  hosts: switches
  gather_facts: false
  connection: network_cli

  tasks:
    - name: "1010 PRE-CHECK"
      import_tasks: tasks/check.yaml
      register: ver

    - name: "1020 DISPLAY PRE-CHECK"
      debug:
        var: ver["stdout_lines"][1]

    - name: "1030 CONFIG SWITCH INTERFACE AND DESCRIPTION"
      cisco.ios.ios_config:
        lines:
          - description test NETWORK AUTOMATION
        parents: interface Gig0/1

    - name: "1040 POST CHECK"
      import_tasks: tasks/check.yaml
      register: ver

    - name: "1050 DISPLAY POST CHECK"
      debug:
        var: ver["stdout_lines"][1]
```

---

## 📄 playbooks/tasks/check.yaml

```yaml
---
- name: "10 RUN SHOW VERSION ON REMOTE DEVICE"
  cisco.ios.ios_command:
    commands:
      - show version
      - show interface description
      - show ip int brief
  register: ver
```

---

## ▶️ Complete Output (Pre-Check)

```text
Interface                      Status         Protocol Description
Gi0/1                          up             up
Gi0/2                          up             up
Gi0/3                          up             up
Gi0/0                          up             up
Gi1/0                          up             up
Gi1/1                          up             up
Gi1/2                          up             up
Gi1/3                          up             up
```

---

## ▶️ Configuration Task Output

```text
TASK [1030 CONFIG SWITCH INTERFACE AND DESCRIPTION]
changed: [SW1]
changed: [SW2]
changed: [SW3]
```

---

## ▶️ Complete Output (Post-Check)

```text
Interface                      Status         Protocol Description
Gi0/1                          up             up       test NETWORK AUTOMATION
Gi0/2                          up             up
Gi0/3                          up             up
Gi0/0                          up             up
Gi1/0                          up             up
Gi1/1                          up             up
Gi1/2                          up             up
Gi1/3                          up             up
```

---

## 📊 PLAY RECAP

```text
SW1 : ok=5 changed=1 unreachable=0 failed=0
SW2 : ok=5 changed=1 unreachable=0 failed=0
SW3 : ok=5 changed=1 unreachable=0 failed=0
```

---

## ✅ Key Takeaways

- `ios_command` → read-only validation
- `ios_config` → configuration changes
- `stdout_lines` is **mandatory for parsing**
- Pre/Post checks confirm automation success
- `ansible.cfg` removes noisy warnings

---

🎯 **End of Ansible Class 5**
