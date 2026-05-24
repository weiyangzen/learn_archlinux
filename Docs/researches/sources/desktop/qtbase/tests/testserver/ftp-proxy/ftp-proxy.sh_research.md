# Research: sources/desktop/qtbase/tests/testserver/ftp-proxy/ftp-proxy.sh

Source group: `group-017454-9a053114df88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/testserver/ftp-proxy/.gitattributes`

**Purpose**
- Enforces line-ending normalization for shell and config files in this testserver fixture directory.

**Important symbols / configuration**
- `*.sh text eol=lf`
- `*.conf text eol=lf`
- Both patterns force LF endings in Git checkout/commit behavior for matched files.

**Dependencies**
- Relies on Git attributes handling; no runtime dependency in test execution itself.

**Integration role**
- Supports cross-platform repository consistency so scripts/configs used by the FTP proxy test environment keep Unix-compatible line endings.

**Risks**
- Very low risk; narrow patterns.
- If additional relevant file types are added (e.g., `.service`), they are not covered unless explicitly included.

**Study notes**
- This is operational hygiene for test infra portability, not business logic.
- Helps avoid subtle failures in bash/config parsing caused by CRLF.

---

### FILE: `sources/desktop/qtbase/tests/testserver/ftp-proxy/ftp-proxy.sh`

**Purpose**
- Bootstraps and starts an FTP proxy service for Qt testserver usage, tuning config for heavier test load.

**Important symbols / configuration**
- `set -ex`: exits on failure and echoes commands (debuggable but verbose).
- `sed -i` edits `/etc/proxy-suite/ftp-proxy.conf`:
  - Enables `AllowMagicUser yes` (uncomments/replaces default `no`).
  - Raises `ForkLimit` from `40` to `2000`.
- `ftp-proxy -d`: starts service in daemon mode after config mutation.

**Dependencies**
- Bash runtime (`#!/usr/bin/env bash`).
- `sed` with in-place edit support.
- Installed `proxy-suite` config at `/etc/proxy-suite/ftp-proxy.conf`.
- `ftp-proxy` binary available in `PATH` and permission to modify `/etc/...`.

**Integration role**
- Acts as environment provisioning script for testserver package/setup.
- Converts default proxy-suite settings into test-optimized settings, then activates service.

**Risks**
- Fragile text substitution: if upstream config formatting/comments change, `sed` patterns may fail silently (with no replacement) while script still proceeds.
- Requires elevated permissions for `/etc` writes and daemon start.
- `ForkLimit 2000` can increase resource pressure on constrained CI hosts.
- `AllowMagicUser yes` may broaden access semantics; acceptable for test infra but unsafe for production reuse.

**Study notes**
- This script is stateful and host-mutating (not isolated/local-only).
- For robust automation, replacement success checks could be added before daemon start.

