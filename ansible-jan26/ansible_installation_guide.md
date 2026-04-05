
# Ansible Installation

---
## 1. Difference Between `ansible` and `ansible-core`

### ansible-core
- Minimal execution engine
- Includes:
  - ansible / ansible-playbook CLI
  - Core builtin modules (`ansible.builtin.*`)
- Excludes vendor & cloud modules

### ansible
- Meta-package
- Includes:
  - ansible-core
  - Curated collections (network, cloud, community)

---

## 2. System Ansible (APT)

Checking system Ansible:

```bash
ansible --version
```

System Ansible:
- Installed via APT
- Managed at `/usr/bin/ansible`
- Cannot be safely removed via pip

---

## 3. Virtual Environment: Full Ansible

### Create environment

```bash
mkdir -p ~/python_env
cd ~/python_env
python3 -m venv venv_ansible
source venv_ansible/bin/activate
```

### Install ansible

```bash
pip install ansible
```

### Verify

```bash
ansible --version
pip list
ansible-doc -l | wc -l
```

Expected:
- ansible + ansible-core installed
- ~9000+ modules available

Deactivate:

```bash
deactivate
```

---

## 4. Virtual Environment: ansible-core Only

### Create environment

```bash
cd ~/python_env
python3 -m venv venv_test
source venv_test/bin/activate
```

### Install ansible-core

```bash
pip install ansible-core
```

### Verify

```bash
ansible --version
ansible-doc -l ansible.builtin | wc -l
```

Expected:
- Only core modules present
- No vendor functionality

Deactivate:

```bash
deactivate
```

---

## 5. Adding Network Automation to ansible-core

```bash
source venv_test/bin/activate
ansible-galaxy collection install ansible.netcommon cisco.ios
```

Verify:

```bash
ansible-doc -l cisco.ios
```
---

## References

https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/
https://docs.ansible.com/projects/ansible/latest/installation_guide/intro_installation.html#pipx-install
https://pypi.org/project/ansible/#history

- Cisco IOS Collection:
  https://docs.ansible.com/projects/ansible/latest/collections/cisco/ios/index.html
- Ansible Galaxy:
  https://galaxy.ansible.com
