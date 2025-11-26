# Brute Force Login Lab

## Concept
Demonstrates how repeated login attempts without rate limiting allow an attacker to brute-force passwords.

## Why it matters
Brute force attacks are among the most common security threats. Without proper defenses like rate limiting, weak passwords can be cracked in minutes, leading to unauthorized access and data breaches.

## Containers
- **web:** Flask app with `/login` endpoint (no rate limiting).
- **mongo:** Stores valid credentials.
- **attacker:** Python script that tries common passwords until success.

## How it works
1. `web` accepts unlimited login attempts.
2. `attacker` tries a small wordlist.
3. Eventually finds the correct password (`secret123`).

## Run
```bash
docker-compose up --build
```
Watch logs until the attacker prints a successful login message.  
Open `http://localhost:8080` in a browser to view app info.

## Stop
```bash
docker-compose down
```

## What learners see
```
[-] Tried: admin
[-] Tried: password
[-] Tried: 123456
[-] Tried: letmein
[+] Found password for admin: secret123
```

## Mitigation exercise
1. Edit `web/requirements.txt` and add:
   ```
   Flask-Limiter==3.5.0
   ```
2. In `app.py`, after `app = Flask(__name__)`, add:
   ```python
   from flask_limiter import Limiter
   from flask_limiter.util import get_remote_address
   limiter = Limiter(get_remote_address, app=app, default_limits=["5 per minute"])
   ```
3. Rebuild containers:
   ```bash
   docker-compose up --build
   ```
4. Now the attacker will be blocked after 5 attempts — demonstrating **rate limiting**.

## Why safe
- Everything runs locally in Docker.
- No external exposure (bound to localhost).
- Small wordlist ensures harmless runtime.

## Learning outcomes
- Understand brute force attacks.
- Implement rate limiting.
- Recognize importance of password strength.