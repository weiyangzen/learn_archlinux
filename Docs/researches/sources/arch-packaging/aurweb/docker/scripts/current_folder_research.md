# Folder Research: sources/arch-packaging/aurweb/docker/scripts

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 14
- Recursive files: 14
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/docker/scripts/install-deps.sh`

- Status: `OK`
- Bootstraps system-level dependencies for aurweb development/CI Docker images on Arch Linux, then hands off to the container command via `exec "$@"`.
- - `set -eou pipefail`: fail fast on command errors, unset vars, and pipe failures.

### `sources/arch-packaging/aurweb/docker/scripts/install-python-deps.sh`

- Status: `OK`
- Installs Python project dependencies using Poetry, with a Compose-specific mode that disables virtualenv creation and permits system package writes.
- - `set -eou pipefail`: strict shell behavior.

### `sources/arch-packaging/aurweb/docker/scripts/run-ca.sh`

- Status: `OK`
- Starts the `step-ca` certificate authority service using config and password paths derived from `step-cli`.
- - `STEP_DIR="$(step-cli path)"`: discovers step runtime directory.

### `sources/arch-packaging/aurweb/docker/scripts/run-cgit.sh`

- Status: `OK`
- Runs cgit CGI through uWSGI on a caller-supplied TCP socket port.
- - `exec uwsgi --socket 0.0.0.0:${1}`: binds all interfaces using first CLI arg as port.

### `sources/arch-packaging/aurweb/docker/scripts/run-cron.sh`

- Status: `OK`
- Performs scheduled aurweb maintenance tasks once at startup, logs successful runs, then launches `crond` in foreground/proc mode.
- - `cd /aurweb`: assumes repository/application root mount.

### `sources/arch-packaging/aurweb/docker/scripts/run-fastapi.sh`

- Status: `OK`
- Entrypoint to run aurweb’s ASGI app with selectable backend (`uvicorn`, `gunicorn`, or `hypercorn`), while applying DB migrations before server start.
- - Worker defaulting:

### `sources/arch-packaging/aurweb/docker/scripts/run-nginx.sh`

- Status: `OK`
- Displays local-access guidance for HTTPS endpoints and CA trust setup, then launches nginx with explicit config path.
- - Informational banner includes:

### `sources/arch-packaging/aurweb/docker/scripts/run-pytests.sh`

- Status: `OK`
- Runs Python test suite in container context, manages Prometheus multiprocess temp state, optionally generates and exports coverage artifacts.
- - `set -eou pipefail`: strict failure behavior.

### `sources/arch-packaging/aurweb/docker/scripts/run-redis.sh`

- Status: `OK`
- Starts the Redis-compatible Valkey server as container foreground process using a fixed config file.
- - `exec /usr/bin/redis-server /etc/valkey/valkey.conf`

### `sources/arch-packaging/aurweb/docker/scripts/run-sharness.sh`

- Status: `OK`
- Initializes database best-effort, then runs sharness-based shell test suite with `eatmydata` acceleration.
- - `set -eou pipefail`: strict shell.

### `sources/arch-packaging/aurweb/docker/scripts/run-smartgit.sh`

- Status: `OK`
- Runs Git Smart HTTP backend through uWSGI CGI over a Unix socket for internal service integration.
- - Socket and permissions:

### `sources/arch-packaging/aurweb/docker/scripts/run-sshd.sh`

- Status: `OK`
- Launches OpenSSH daemon in foreground mode on non-default port `2222` for container access/debug workflows.
- - `exec /usr/sbin/sshd -e -p 2222 -D`

### `sources/arch-packaging/aurweb/docker/scripts/run-tests.sh`

- Status: `OK`
- Top-level test orchestrator that runs cleanup, sharness tests, pytest suite, coverage generation, artifact export, and pre-commit checks in sequence.
- - `set -eou pipefail`: strict shell behavior.

### `sources/arch-packaging/aurweb/docker/scripts/update-step-config`

- Status: `OK`
- Mutates a step-ca JSON config file to ensure certificate authority claim policy includes a max TLS certificate duration of one year (`8800h`).
- - Python constants:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
