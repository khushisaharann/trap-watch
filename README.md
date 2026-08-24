#  Trap Watch
### Honeypot-Based Attack Monitoring System

> “Every connection is a suspect. Every packet tells a story.”

Trap Watch is a lightweight honeypot framework designed to lure, monitor, and log malicious activity in real-time. Built for security researchers, ethical hackers, and defenders who prefer to see the attack before it happens.

---

## ⚙️ Features
- 🕷️ Real-time attack monitoring
- 📡 Web-based control panel
- 🧠 Intelligent logging of intrusion attempts
- 🐳 Dockerized deployment support
- 🔍 CLI-based control interface
- 📊 Attack visibility & analytics-ready logs

---

## 🧠 Prerequisites Check

Trap Watch needs Python, MongoDB, and SSH service active.


## 🐍 Python

```bash
python --version
# or
python3 --version
```

Install dependencies:

```bash
pip install -r trapwatch/requirements.txt
```

---

## 🍃 MongoDB

Check connection:

```bash
mongosh "mongodb://localhost:27017"
```

If not running:

```bash
docker compose -f docker/mongo-docker-compose.yaml up -d
```

---

## 🔐 SSH

Check SSH status:

```bash
systemctl status ssh
```

Start if needed:

```bash
sudo systemctl start ssh
```

> Used for monitoring or honeypot simulation of SSH attacks.


---

> Trap Watch runs only when Python, MongoDB, and SSH are alive.


## 🚀 Installation

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/trap-watch.git
cd trap-watch
```

### 2. Install dependencies

```bash
pip install -r trapwatch/requirements.txt
```

> ⚠️ Yes, the filename is intentional. Don’t “fix” it unless you want chaos.

---


## 📌 CLI Usage

```bash
usage: trapwatch [-h] [-v] [--no-color] [-V] {webserver,sshserver,start} ...

Trap Watch - Honeypot-Based Attack Monitoring System

positional arguments:
  {webserver,sshserver,start}
    webserver           Webserver module
    sshserver           SSH server module
    start               Main module

options:
  -h, --help            show this help message and exit
  -v, --verbose         Verbose mode (-vv, -vvv for more details)
  --no-color            Disable colored output (useful for logs/files)
  -V, --version         show program version and exit
```

---

## 🧪 Running Trap Watch

### ▶ Start Web Server

```bash
python -m trapwatch webserver
```

### ▶ Start SSH Server

```bash
python -m trapwatch sshserver
```

### ▶ Run Main Module

```bash
python -m trapwatch start
```

## 🧪 Testing the SSH Honeypot

From another terminal or machine:

### Connect via SSH

```bash
ssh -p 2222 testuser@localhost
```

Try any username/password combination.

### Generate Failed Login Attempts

```bash
ssh -p 2222 root@localhost
ssh -p 2222 admin@localhost
```

Enter random passwords to simulate attack traffic.


---

## ❓ Need Help?

```bash
python -m trapwatch --help
```

---

## 🧠 Philosophy

Trap Watch doesn’t block attackers.

It studies them.

Every scan, every probe, every failed login attempt is recorded like forensic evidence in a digital crime scene.

---

## 🛑 Disclaimer

This tool is intended for:

* Cybersecurity research
* Educational purposes
* Controlled lab environments

**Do NOT deploy on unauthorized systems.**

---

## 🧾 Example Use Cases

* Blue team threat intelligence
* Penetration testing environments
* SOC training labs
* Attack behavior analysis

---

## 👁️ Final Note

> “You don’t hunt attackers. You let them find you… and watch closely.”