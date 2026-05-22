# Research: sources/arch-packaging/aurweb/docker/config/nginx.conf

## Purpose
Primary Nginx runtime config for the aurweb Docker environment. It terminates TLS, exposes HTTP/2, serves archive artifacts, routes main web traffic to FastAPI, and proxies Git/cgit endpoints to dedicated upstreams.

## Important Symbols And Config
- Global process settings:
- `daemon off;` for foreground container execution.
- `worker_processes auto;`, `worker_connections 256;` for basic concurrency.
- Logging directed to container streams: `access_log /dev/stdout;`, `error_log /dev/stderr;`.
- TLS listener:
- `listen 8444 ssl http2;` with cert/key at `/etc/ssl/certs/web.cert.pem` and `/etc/ssl/private/web.key.pem`.
- Upstreams:
- `asgi_backend -> fastapi:8000` (main app).
- `cgit-fastapi -> cgit-fastapi:3000` (cgit adapter).
- `smartgit -> unix:/var/run/smartgit/smartgit.sock` (Git smart HTTP via uwsgi).
- Archive endpoint:
- Regex location for `/*.gz` serves from `/var/lib/aurweb/archives` with forced `text/plain`, `Content-Encoding: gzip`, and aggressive cache headers.
- Git smart HTTP:
- Regex location maps Git protocol endpoints into `/usr/lib/git-core/git-http-backend` via uwsgi params; sets `GIT_NAMESPACE` from first URL segment and `GIT_PROJECT_ROOT /aurweb`.
- cgit path handling:
- `/cgit` location rewrites to `cgit.cgi?url=...` and passes `CGIT_CONFIG /etc/cgitrc` upstream.
- Default app proxy:
- `/` proxies to FastAPI and sets forwarded headers (`Host`, `X-Forwarded-*`).

## Dependencies
- Runtime services reachable by Docker DNS/socket: `fastapi`, `cgit-fastapi`, and smartgit socket provider.
- TLS assets at configured filesystem paths.
- Nginx modules and `uwsgi_params` availability.
- Git backend binary at `/usr/lib/git-core/git-http-backend` and aur repo layout under `/aurweb`.

## Integration Role
This file is the ingress/router contract for the whole aurweb stack: one public endpoint fans out traffic to API/UI, Git namespace operations, cgit views, and static archive retrieval.

## Risks
- Enables legacy `TLSv1`/`TLSv1.1`; this broadens compatibility but weakens security posture.
- Regex-heavy routing for Git endpoints is fragile to path/schema changes.
- `user root;` in Nginx process context increases blast radius for container escape/misconfig.
- Cache headers for archives suppress `ETag`/`Last-Modified`; troubleshooting stale content relies on URL uniqueness.

## Study Notes
- `uwsgi_modifier1 9` indicates CGI-like handoff behavior for Git/cgit bridging.
- `X-Forwarded-Protocol ssl` and `X-Forwarded-Proto https` are both set; downstream apps should define precedence.
