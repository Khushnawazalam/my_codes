# Handy Commands
## =======================

## SSH Key Exchange Error
```text
Unable to negotiate with 192.168.199.202 port 22: no matching key exchange method found. Their offer: diffie-hellman-group-exchange-sha1,diffie-hellman-group14-sha1,diffie-hellman-group1-sha1
```

## SSH One-Time Command
```bash
ssh -oKexAlgorithms=diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1 -oHostKeyAlgorithms=+ssh-rsa -oPubkeyAcceptedAlgorithms=+ssh-rsa -oCiphers=aes128-ctr,aes192-ctr,aes256-ctr -oMACs=hmac-sha1 netg@192.168.199.188
```

## SSH Permanent Configuration
```bash
vi ~/.ssh/config
```

```text
Host 192.168.199.18*
    User netg
    KexAlgorithms diffie-hellman-group14-sha1,diffie-hellman-group-exchange-sha1
    HostKeyAlgorithms +ssh-rsa
    PubkeyAcceptedAlgorithms +ssh-rsa
    Ciphers aes128-ctr,aes192-ctr,aes256-ctr
    MACs hmac-sha1
    PreferredAuthentications password
    PasswordAuthentication yes
```
### Note: In ## ansible.cfg file make below changes to overcome 2 issues: deprecate warning in purple color and host key check each time. 

**1. Disable deprecation warnings**

```ini
deprecation_warnings = False
```

**2. Disable SSH host key checking**

```ini
[defaults]
host_key_checking = False
```
---

## Git Global Configuration
```bash
git config --global user.name "aadarshg3"
git config --global user.email "aadarshg3@gmail.com"
git config --global credential.helper store
```

## Git Repository Initialization (New Repo)
```bash
echo "# test-git-repo-jan26" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/aadarshg3/test-git-repo-jan26.git
git push -u origin main
```

## Git Push to Existing Remote
```bash
git remote add origin https://github.com/aadarshg3/test-git-repo-jan26.git
git branch -M main
git push -u origin main
```
