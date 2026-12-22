# crAPI deployment files used in the evaluation

Copied on 2026-12-22 from `deploy/docker/` of the crAPI source used for every crAPI run
(release `v1.1.6`, commit `700f03d`; see `../ENVIRONMENT.md` for the image digests).

- `crapi-lowmem.yml`: the override that leaves out the chatbot and ChromaDB services
  (see `../DEVIATIONS.md`, 2026-11-12).
- `crapi.env`: crAPI's `.env` as used (`LISTEN_IP="127.0.0.1"`, `TLS_ENABLED=true`).
  It holds ports and switches only, no credentials.

To recreate the lab: unpack crAPI at commit `700f03d`, copy `crapi.env` to
`deploy/docker/.env` and `crapi-lowmem.yml` to `deploy/docker/`, then from that folder run

    docker compose -f docker-compose.yml -f crapi-lowmem.yml --compatibility up -d crapi-web mailhog api.mypremiumdealership.com

The images were tagged `latest` in November 2026. To get the same build, pull each image
by the digest listed in `../ENVIRONMENT.md`, or build from the source with
`deploy/docker/build-all.sh`.
