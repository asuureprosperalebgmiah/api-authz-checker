# Environment

## Offline run (GPT, Prosper's machine), 2026-11-12

- Python 3.11.0, Windows-10-10.0.26300-SP0
- Standard library only

## Live runs (Claude's workspace), 2026-11-12

- VAmPI: https://github.com/erev0s/VAmPI at commit `f16052dce83f05847133ec98f01c5193a41de7d8`, run from source
- VAmPI runtime: Python 3.11.18 with VAmPI's `requirements.txt` (connexion 2.14.2, Flask 2.2.2, Flask-SQLAlchemy 3.0.3, SQLAlchemy 2.0.2, PyJWT 2.6.0)
- Checker: Python 3.11.18, requests 2.34.2, PyYAML 6.0.3
- OS: Linux (cloud workspace)

## Live runs (Docker, Prosper's machine), 2026-11-12

- VAmPI image: `erev0s/vampi@sha256:0a5a224b6e14ae7da6a6ea265178ff71286ff903aec74adee98f660bb0e4ca12` (pinned in compose.yaml)
- Docker Desktop 4.86.0 (236216); Engine and client 29.7.2; containerd v2.2.5; runc 1.3.6
- Checker: Python 3.11 (Windows user install), requests 2.34.2, PyYAML 6.0.3
- OS: Windows (Docker context desktop-linux)

## crAPI (Docker, Prosper's machine), 2026-11-12

- crAPI 1.1.5, main-branch archive (`VERSION` file); images tagged `latest` in `deploy/docker/docker-compose.yml`. Image digests: to be recorded with `docker images --digests crapi/*` before the first run.
- `.env`: `LISTEN_IP="127.0.0.1"`, `TLS_ENABLED=true`, `ENABLE_SHELL_INJECTION=false`, `ENABLE_LOG4J=false`
- Started with `docker compose -f docker-compose.yml -f crapi-lowmem.yml --compatibility up -d crapi-web mailhog api.mypremiumdealership.com`
- OpenAPI description copied to `specs/crapi-1.1.5-openapi.json`
