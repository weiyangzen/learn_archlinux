# Folder Research: sources/arch-packaging/aurweb/docker/health

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/docker/health/ca.sh`

- Status: `OK`
- Healthcheck probe for the `ca` service. It performs an HTTPS HEAD request against local CA endpoint `https://localhost:8443/` and exits with curl status.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/cgit.sh`

- Status: `OK`
- TCP liveness check for cgit-facing service by opening `/dev/tcp/127.0.0.1/${1}`; argument `${1}` is expected to be the cgit port.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/fastapi.sh`

- Status: `OK`
- Process-based healthcheck for FastAPI backend worker by searching for a process name supplied as `$1`.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/mariadb.sh`

- Status: `OK`
- Database readiness check using MariaDB admin ping, returning success only when server is responsive.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/nginx.sh`

- Status: `OK`
- HTTPS reachability check for nginx front end on `https://localhost:8444`.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/prometheus.sh`

- Status: `OK`
- HTTP status probe for Prometheus container by requesting `/status` on internal service address `prometheus:9090`.
- - Shebang: `#!/bin/sh`

### `sources/arch-packaging/aurweb/docker/health/redis.sh`

- Status: `OK`
- Process liveness check for Redis by locating `redis-server` process.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/smartgit.sh`

- Status: `OK`
- Healthcheck for smartgit service by checking for active `uwsgi` process.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/sshd.sh`

- Status: `OK`
- Healthcheck for git-over-SSH service using process liveness (`sshd`) instead of active connection checks.
- - Shebang: `#!/bin/bash`

### `sources/arch-packaging/aurweb/docker/health/tempo.sh`

- Status: `OK`
- HTTP liveness probe for Grafana Tempo service by requesting `http://tempo:3200/status`.
- - Shebang: `#!/bin/sh`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
