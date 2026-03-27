# AI Firewall Assistant

Turn plain-English security requests into **nftables** rules, then validate and explain them with a clean web UI.

![Hero screenshot](frontend/assets/screenshot-1-home.png)

## Why this project stands out

Most AI demos are wrappers around a prompt box. This repo is different:

- **Real systems use case**: firewall rule generation and explanation
- **Hackathon-friendly**: easy to demo in under 2 minutes
- **Production-minded**: typed API, tests, Docker, CI, environment config
- **Visually polished**: responsive frontend with screenshots and demo GIF

This is a strong signal repo for hackathons because it combines:

- AI product thinking
- Linux networking relevance
- clean execution
- practical developer tooling

## What it does

### 1) Generate nftables rules
Example input:

> Allow SSH only from 192.168.1.10

Example output:

```bash
add rule inet filter input ip saddr 192.168.1.10 tcp dport 22 ct state new accept
```

### 2) Explain existing rules
Example input:

```bash
add rule inet filter input tcp dport 22 ct state new accept
```

Example explanation:

> Allows new inbound SSH connections on port 22.

### 3) Basic validation guardrails
The app checks for risky or destructive outputs before presenting them as valid.

## Architecture

```text
frontend (HTML/CSS/JS)
        |
        v
 FastAPI API layer
        |
        v
 OpenAI Responses API
        |
        v
  JSON rule + explanation
        |
        v
 local validator + UI rendering
```

## Tech stack

- **FastAPI** for the backend API
- **OpenAI Python SDK** for rule generation and explanation
- **Vanilla HTML/CSS/JS** for a lightweight frontend
- **Pytest** for smoke tests
- **Docker** for local deployment
- **GitHub Actions** for CI

## Project structure

```text
ai-firewall-assistant/
├── app/
│   ├── api/
│   │   └── routes.py
│   ├── core/
│   │   └── config.py
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── openai_client.py
│   │   ├── prompting.py
│   │   └── validator.py
│   └── main.py
├── frontend/
│   ├── index.html
│   └── assets/
├── scripts/
│   └── run.sh
├── tests/
│   └── test_validator.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Quick start

### 1) Clone and enter the repo

```bash
git clone https://github.com/YOUR_USERNAME/ai-firewall-assistant.git
cd ai-firewall-assistant
```

### 2) Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Configure environment variables

```bash
cp .env.example .env
```

Set your API key in `.env`:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-5-mini
```

### 5) Run the app

```bash
./scripts/run.sh
```

Then open:

- App: `http://127.0.0.1:8000`
- API docs: `http://127.0.0.1:8000/docs`

## Run with Docker

```bash
cp .env.example .env
docker compose up --build
```

## API examples

### Generate a rule

```bash
curl -X POST http://127.0.0.1:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "instruction": "Allow SSH only from 192.168.1.10",
    "family": "inet",
    "table": "filter",
    "chain": "input"
  }'
```

### Explain a rule

```bash
curl -X POST http://127.0.0.1:8000/api/explain \
  -H "Content-Type: application/json" \
  -d '{
    "rule": "add rule inet filter input tcp dport 22 ct state new accept"
  }'
```

## Screenshots

### Home UI
![Home UI](frontend/assets/screenshot-1-home.png)

### Generated rule
![Generated rule](frontend/assets/screenshot-2-generated.png)

### Rule explanation
![Rule explanation](frontend/assets/screenshot-3-explained.png)

## Demo

![Demo GIF](frontend/assets/demo.gif)

## Testing

```bash
pytest -q
```

## Notes and limitations

- This project performs **basic local validation**, not full nft syntax parsing.
- Generated rules should still be reviewed before using them in production.
- For a stronger production version, add:
  - `nft -c` validation in a sandboxed environment
  - authentication and rate limiting
  - persistent prompt logging / audit history
  - support for full rulesets and chain creation

## Good hackathon pitch

> AI Firewall Assistant helps developers and operators turn natural-language security intent into nftables rules they can understand, validate, and use faster.

## Push to GitHub in a few minutes

```bash
git init
git add .
git commit -m "Initial commit: AI Firewall Assistant"
git branch -M main
git remote add origin git@github.com:YOUR_USERNAME/ai-firewall-assistant.git
git push -u origin main
```

## Best repo positioning for HackAway

Use this repo description:

> AI + systems demo that generates and explains nftables firewall rules using a FastAPI backend and OpenAI.

Suggested topics:

```text
ai fastapi openai cybersecurity networking firewall nftables linux hackathon
```

## License

MIT
