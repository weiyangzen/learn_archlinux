# Research: sources/desktop/qtbase/tests/testserver/danted/testdata/danted-authenticating.conf

Source group: `group-017452-e9729c51d774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/testserver/danted/testdata/danted-authenticating.conf`

- **Purpose**: Test fixture for a Dante SOCKS server instance that **requires username authentication** (`method: username`), likely used by Qt testserver scenarios that validate authenticated proxy behavior.
- **Important configuration/symbols**:
  - `internal: eth0 port = 1081` and `external: eth0`: listens on `1081` on `eth0`, egress via same interface.
  - `method: username`: no anonymous fallback.
  - `user.privileged: root`, `user.notprivileged: nobody`, `user.libwrap: nobody`: privilege/drop-user model for daemon/runtime phases.
  - `client pass { ... }` and `pass { ... }`: permissive allow-all client and traffic rules with connection lifecycle logging.
- **Dependencies**:
  - Dante `sockd` parser/runtime (config format from Dante 1.4.x docs).
  - Host/container must have `eth0`.
  - Log path `/var/log/sockd-authenticating.log` must be writable.
  - Referenced users (`root`, `nobody`) must exist.
- **Integration role**:
  - Provides a deterministic “auth required” proxy config, separate from non-auth or mixed-auth fixtures.
  - Port separation (`1081`) avoids collision with other test proxy instances.
- **Risks / caveats**:
  - `0.0.0.0/0 -> 0.0.0.0/0` pass rules are intentionally broad and unsafe outside isolated test environments.
  - Hardcoded `eth0` can fail on systems using different interface names.
  - Running privileged as `root` increases sensitivity if accidentally reused beyond tests.
- **Study notes**:
  - Key delta vs `danted.conf`: strict auth mode and different privileged user/port; this is likely the fixture used when tests must assert credential handling.

## `sources/desktop/qtbase/tests/testserver/danted/testdata/danted.conf`

- **Purpose**: Baseline Dante SOCKS test fixture with **optional authentication** (`method: username none`), suitable for tests that need proxy availability without forcing credentials.
- **Important configuration/symbols**:
  - `internal: eth0 port = 1080`, `external: eth0`: default test proxy listener at `1080`.
  - `method: username none`: supports both authenticated and unauthenticated methods.
  - `user.privileged: proxy` (instead of `root`), plus `nobody` for non-priv/libwrap users.
  - Same permissive `client pass` and `pass` blocks with error/connect/disconnect logging.
- **Dependencies**:
  - Dante `sockd` and compatible config grammar.
  - Presence of `eth0`.
  - Writable `/var/log/sockd.log`.
  - Existence of users `proxy` and `nobody` in test runtime environment.
- **Integration role**:
  - Likely default/legacy proxy fixture for general SOCKS test coverage.
  - Companion to `danted-authenticating.conf` for auth-mode matrix testing.
- **Risks / caveats**:
  - Allow-all ACLs are test-only and not production-safe.
  - Hardcoded interface/user assumptions can make tests environment-sensitive.
  - If `proxy` user is missing, startup may fail depending on execution context.
- **Study notes**:
  - Most meaningful behavior switch is `method: username none`; compare with strict-auth config to understand which tests are expected to pass without credentials.

