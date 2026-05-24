# Folder Research: sources/arch-packaging/aurweb/docker

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 17
- Recursive files: 46
- Direct child folders: 3

## Direct Child Folders

- `sources/arch-packaging/aurweb/docker/config`
- `sources/arch-packaging/aurweb/docker/health`
- `sources/arch-packaging/aurweb/docker/scripts`

## Direct File Signals

### `sources/arch-packaging/aurweb/docker/README.md`

- Status: `OK`
- Documents local aurweb development/testing with Docker Compose: building images, starting services, running tests, generating dummy data, and querying RPC endpoints.
- - `docker compose build`, `docker compose up`, `docker compose start`, `docker compose stop` lifecycle commands.

### `sources/arch-packaging/aurweb/docker/ca-entrypoint.sh`

- Status: `OK`
- Bootstraps a local `step-ca`, generates a root CA and localhost leaf cert/key pair in `/data`, and prepares cert trust for nginx/FastAPI TLS in Docker.
- - Data outputs: `/data/root_ca.crt`, `/data/localhost.cert.pem`, `/data/localhost.key.pem`.

### `sources/arch-packaging/aurweb/docker/cgit-entrypoint.sh`

- Status: `OK`
- Initializes cgit runtime config for the aurweb container by templating `/etc/cgitrc` from a prototype and environment variables.
- - Creates data dir: `/var/data/cgit`.

### `sources/arch-packaging/aurweb/docker/cron-entrypoint.sh`

- Status: `OK`
- Prepares cron container state for aurweb scheduled jobs, including DB config, aurblup mirror sync settings, mkpkglists archive outputs, and cron table installation.
- - DB pre-setup: `NO_INITDB=1 /docker/mariadb-init-entrypoint.sh`.

### `sources/arch-packaging/aurweb/docker/fastapi-entrypoint.sh`

- Status: `OK`
- Configures the FastAPI service container with DB settings, Redis cache backend, clone URI prefixes, optional commit metadata, and Prometheus multiprocess directory setup.
- - DB pre-setup call: `NO_INITDB=1 /docker/mariadb-init-entrypoint.sh`.

### `sources/arch-packaging/aurweb/docker/git-entrypoint.sh`

- Status: `OK`
- Bootstraps aurweb git+SSH service: environment variables, SSH authorized-keys command integration, aurweb serve config, host key provisioning, and bare repo initialization.
- - Key paths: `SSHD_CONFIG=/etc/ssh/sshd_config`, `AUTH_SCRIPT=/app/git-auth.sh`, `GIT_REPO=/aurweb/aur.git`.

### `sources/arch-packaging/aurweb/docker/hypercorn.env`

- Status: `OK`
- Sets backend selection for FastAPI runtime to Hypercorn through environment loading.
- - Single variable: `FASTAPI_BACKEND="hypercorn"`.

### `sources/arch-packaging/aurweb/docker/localhost.ext`

- Status: `OK`
- Provides X.509 certificate extension definitions for localhost certificates, including SAN and key usage constraints.
- - `basicConstraints=CA:FALSE` marks issued cert as non-CA.

### `sources/arch-packaging/aurweb/docker/logging.conf`

- Status: `OK`
- Defines Python logging configuration for console output with DEBUG verbosity.
- - Logger keys: `root`, `sampleLogger`.

### `sources/arch-packaging/aurweb/docker/mariadb-entrypoint.sh`

- Status: `OK`
- Initializes MariaDB data directory, boots temporary local server, provisions users/database grants for aurweb, and shuts down before handing off.
- - Data dir: `MYSQL_DATA=/var/lib/mysql`.

### `sources/arch-packaging/aurweb/docker/mariadb-init-entrypoint.sh`

- Status: `OK`
- Normalizes aurweb database connection settings and optionally initializes schema via Python initdb module.
- - Writes config keys:

### `sources/arch-packaging/aurweb/docker/nginx-entrypoint.sh`

- Status: `OK`
- Prepares TLS material and nginx config for web entrypoint, preferring user-provided production certs and falling back to generated localhost cert chain.
- - Preferred inputs: `/data/production.cert.pem` and `/data/production.key.pem`.

### `sources/arch-packaging/aurweb/docker/redis-entrypoint.sh`

- Status: `OK`
- Reconfigures Valkey/Redis defaults for container-network accessibility.
- - Edits `/etc/valkey/valkey.conf`:

### `sources/arch-packaging/aurweb/docker/sharness-entrypoint.sh`

- Status: `OK`
- Pass-through entrypoint wrapper for sharness-related container commands.
- - Strict shell flags: `set -eou pipefail`.

### `sources/arch-packaging/aurweb/docker/smartgit-entrypoint.sh`

- Status: `OK`
- Pass-through entrypoint wrapper for smartgit-related container commands.
- - Strict shell flags: `set -eou pipefail`.

### `sources/arch-packaging/aurweb/docker/test-mysql-entrypoint.sh`

- Status: `OK`
- Adjusts aurweb DB config for test execution using privileged local root socket access and test notification tooling.
- - Sets:

### `sources/arch-packaging/aurweb/docker/tests-entrypoint.sh`

- Status: `OK`
- Thin orchestration entrypoint that applies MySQL test config and then launches the requested test command.
- - Resolves script dir: `dir="$(dirname $0)"`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
