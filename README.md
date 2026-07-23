# Trap Watch — Honeypot-Based Attack Monitoring System

Trap Watch is a lightweight honeypot framework that simulates vulnerable network services (like SSH) to attract, monitor, and log malicious connection attempts in real time. It's built for security research, learning attacker behavior patterns, and generating realistic intrusion data for analysis.

## Overview

Rather than blocking attacks, Trap Watch intentionally exposes decoy services and records every interaction — connection attempts, login credentials tried, and command execution patterns — giving visibility into how attackers probe and target systems.

## Features

- Real-time attack monitoring via a web-based dashboard
- SSH honeypot service that logs connection and login attempts
- Structured logging of intrusion attempts for later analysis
- Dockerized deployment for MongoDB
- CLI-based control interface for managing services
- Analytics-ready logs (attack frequency, source IPs, attempted credentials)

## Tech Stack

- **Backend:** Python
- **Database:** MongoDB
- **Deployment:** Docker (for MongoDB)
- **Protocols monitored:** SSH

## How It Works

1. **Decoy services**: Trap Watch starts a fake SSH server (and a web server for the dashboard) that looks like a real, exploitable service.
2. **Interaction capture**: When someone connects and attempts to log in — with any username/password — the attempt is logged rather than authenticated.
3. **Data storage**: Each attempt (source IP, timestamp, credentials tried) is written to MongoDB.
4. **Visualization**: The web dashboard reads from MongoDB and displays real-time metrics — attack frequency, top source IPs, and attempted usernames/passwords.

## Prerequisites

Trap Watch requires the following running locally:
- Python 3
- MongoDB
- SSH service active on the host (for monitoring/simulation purposes)

### Check Python

```bash
python --version
# or
python3 --version
```

### Check MongoDB

```bash
mongosh "mongodb://localhost:27017"
```

If it's not running, start it via Docker:

```bash
docker compose -f docker/mongo-docker-compose.yaml up -d
```

### Check SSH

```bash
systemctl status ssh
```

Start it if needed:

```bash
sudo systemctl start ssh
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/<your-username>/trap-watch.git
cd trap-watch
```

2. Install dependencies:
```bash
pip install -r ghostnet/requirements.txt
```

## CLI Usage

```bash
usage: ghostnet [-h] [-v] [--no-color] [-V] {webserver,sshserver,start} ...

Honeypot-Based Attack Monitoring System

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

## Running Trap Watch

Start the web dashboard:
```bash
python -m ghostnet webserver
```

Start the SSH honeypot:
```bash
python -m ghostnet sshserver
```

Run the main module (both services):
```bash
python -m ghostnet start
```

## Testing the SSH Honeypot

From another terminal or machine, connect to the honeypot:

```bash
ssh -p 2222 testuser@localhost
```

Try any username/password combination — it will be logged rather than authenticated. To generate more sample data:

```bash
ssh -p 2222 root@localhost
ssh -p 2222 admin@localhost
```

Enter random passwords for each to simulate a range of attack attempts.

## Use Cases

- Blue team threat intelligence and detection practice
- Penetration testing lab environments
- SOC (Security Operations Center) training
- Studying real-world attack behavior patterns

## Disclaimer

This tool is intended strictly for:
- Cybersecurity research and education
- Controlled lab environments

**Do not deploy on systems you don't own or don't have explicit authorization to monitor.**

## Help

```bash
python -m ghostnet --help
```