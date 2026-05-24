# Research: sources/desktop/qtbase/tests/testserver/danted/danted.sh

Source group: `group-017451-937c81eb5637`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/testserver/danted/.gitattributes`

- **Purpose**: Enforces LF line endings for testserver Dante-related shell and config files.
- **Important symbols/configuration**:
  - `*.sh text eol=lf`
  - `*.conf text eol=lf`
- **Dependencies**: Git attributes processing during checkout/commit.
- **Integration role**: Prevents CRLF-related breakage in Linux/container test environments where scripts/config parsing is line-ending sensitive.
- **Risks**:
  - If contributors bypass attributes (archive copies, external tooling), line-ending drift can still occur.
- **Study notes**:
  - Small but critical for reproducible CI behavior across platforms.

---

### `sources/desktop/qtbase/tests/testserver/danted/danted.sh`

- **Purpose**: Provision and start Dante SOCKS test services (normal + authenticating) for Qt testserver usage.
- **Important symbols/configuration**:
  - `set -ex`: fail fast and echo commands (debuggability + strict execution).
  - Creates test user:
    - `useradd ... qsockstest`
    - password via `PASS` env var (`echo "qsockstest:$PASS" | chpasswd`)
  - Installs configs from `TESTDATA`:
    - `danted.conf`
    - `danted-authenticating.conf`
  - Optional interface overrides via env vars:
    - `danted_internal` → `internal: ... port = 1080` in `/etc/danted.conf`
    - `danted_auth_internal` → `internal: ... port = 1081` in `/etc/danted-authenticating.conf`
    - `danted_external` / `danted_auth_external` → `external: ...`
  - Starts services:
    - `service danted start`
    - `service danted-authenticating start`
- **Dependencies**:
  - System tools: `bash`, `useradd`, `chpasswd`, `cp`, `sed`, `service`
  - Installed packages/services: `dante-server`, init/service definitions for both service names
  - Input env vars: `PASS`, `TESTDATA`, optional interface override vars
  - Expected config templates containing specific default strings (`eth0`, target ports) for `sed` replacement.
- **Integration role**:
  - Acts as test environment bootstrap for network/proxy-related Qt tests, including authenticated SOCKS scenarios.
- **Risks**:
  - **Secret handling**: password passed in env and command pipeline; may leak in logs/process history.
  - **Fragile text replacement**: `sed` depends on exact config text; template changes can silently skip overrides.
  - **Privilege assumptions**: requires root-level operations (user creation, `/etc` writes, service start).
  - **Service naming coupling**: assumes `danted-authenticating` service exists separately.
  - **Shell safety**: unquoted env expansions in `cp $TESTDATA/...` can break with spaces/special chars.
- **Study notes**:
  - Interface override logic is narrowly scoped to non-`eth0` values and only updates known defaults.
  - Presence of two configs/services indicates explicit test coverage split between open and auth-required SOCKS endpoints.

