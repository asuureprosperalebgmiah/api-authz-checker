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

- crAPI main-branch archive at commit `700f03d` (release tag `v1.1.6`; the `VERSION` file reads 1.1.5, which is the version named in the policy and spec file names). Images tagged `latest`, built from that release tag:
  - `crapi/crapi-identity` `sha256:5d1db5b3ba8e02bc68711ec6fc4e35ed7cd8b87e63785ece9e7ff5b5e36c5260`
  - `crapi/crapi-community` `sha256:8ba0c7eda86ae065a673f1fa554d0109a24f25c5a8d65097ae024e5ee715c54e`
  - `crapi/crapi-workshop` `sha256:d4d2d94d35a31e211b04d5a771881f5ae13e358e8fa0804463ae3bace05dd815`
  - `crapi/crapi-web` `sha256:b27d246c646bd33898e7d1d2095b6e7576c0993a7b81a73aa7386929493d7151`
  - `crapi/mailhog` `sha256:015c23f79d40c9dc1800cd0a458503b89aeda3b585a12c37d53829d6c7d61fdd`
  - `crapi/gateway-service` `sha256:97dade9daf0e758547b1686e2d3303c8c9b79838167f728a9211f0ee1f4622b0`
  - `crapi/crapi-chatbot` `sha256:36d274d54182a8baddba7ede17282035bb43ab9cb9cf87927e1fe7109901e0aa` (pulled, not started)
- `.env`: `LISTEN_IP="127.0.0.1"`, `TLS_ENABLED=true`, `ENABLE_SHELL_INJECTION=false`, `ENABLE_LOG4J=false`
- Started with `docker compose -f docker-compose.yml -f crapi-lowmem.yml --compatibility up -d crapi-web mailhog api.mypremiumdealership.com`
- OpenAPI description copied to `specs/crapi-1.1.5-openapi.json`
