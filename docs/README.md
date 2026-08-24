# Trap Watch - Simple Project Doc

Trap Watch is a lightweight honeypot platform for monitoring attack activity and logging suspicious behavior. It combines a Python-based backend, a React frontend, and a small honeypot engine to capture SSH-related intrusion attempts.

## Project Structure

- `trapwatch/`: honeypot engine, CLI commands, SSH handling, and logging
- `backend/`: application API and authentication stack
- `frontend/`: React UI for dashboard and live monitoring
- `docker/`: MongoDB deployment helper
- `docs/`: documentation and project notes

## Quick Start

```bash
git clone https://github.com/<your-username>/trap-watch.git
cd trap-watch
python -m venv .venv
source .venv/bin/activate
pip install -r trapwatch/requirements.txt
```

### Run the service

```bash
python -m trapwatch webserver
```

### Run the SSH server

```bash
python -m trapwatch sshserver
```

### Start the stack

```bash
python -m trapwatch start
```

### Inspect options

```bash
python -m trapwatch --help
```
