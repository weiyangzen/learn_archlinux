# Research: sources/base-system/dbus/test/integration/transient-services.sh

Source group: `group-001458-a1b34ad1f205`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/test/integration/transient-services.sh`

**Purpose**
- Integration test (TAP-style `1..2`) validating D-Bus transient service activation in a user session.
- Verifies two activation paths:
1. Direct D-Bus `.service` activation (`Exec=` path).
2. `SystemdService=` activation when session bus is systemd-managed.

**Important symbols / configuration**
- Environment gates: `XDG_RUNTIME_DIR`, `DBUS_SESSION_BUS_ADDRESS`, existence/ownership of `$XDG_RUNTIME_DIR/bus`.
- Unique namespace: `unique="t$(dbus-uuidgen)"` to avoid test collisions.
- Runtime scratch: `workdir="$(mktemp -d)"`, with `trap cleanup EXIT`.
- Service file locations:
1. `$XDG_RUNTIME_DIR/dbus-1/services/com.example.DBusTests.$unique.service`
2. `$XDG_RUNTIME_DIR/systemd/user/dbus-com.example.DBusTests.Systemd.$unique.service`
3. `$XDG_RUNTIME_DIR/dbus-1/services/com.example.DBusTests.Systemd.$unique.service`
- D-Bus control calls:
1. `org.freedesktop.DBus.Peer.Ping` (ensure bus/systemd presence)
2. `org.freedesktop.DBus.ReloadConfig` (reload service metadata)
- Pass/fail markers are filesystem touch files (`$workdir/ran-*`, `failed`, `no-systemd`).

**Dependencies**
- Shell + core tools: `sh`, `test`, `sed`, `mktemp`, `mv`, `rm`, `mkdir`, `touch`.
- D-Bus tooling: `dbus-send`, `dbus-uuidgen`.
- Optional systemd user stack: `systemctl --user`, session `org.freedesktop.systemd1`.
- Linux-leaning assumptions are explicit (`test -O`, systemd path conventions, GNU `mkdir` note).

**Integration role**
- Exercises real session-bus activation behavior, not unit-level mocks.
- Confirms daemon startup/reload behavior and service discovery under `$XDG_RUNTIME_DIR`.
- Validates that when `SystemdService=` is present, activation routes through systemd unit rather than fallback `Exec=` from D-Bus service file.
- Uses expected failure semantics (service exits and never acquires bus name) to prove activation attempt happened.

**Risks / fragility**
- Environment-sensitive; skips heavily outside Linux/systemd or when session bus ownership/address differs.
- Potential race/timing flakiness around daemon startup and systemd job completion; mitigated partly with ping and `--reply-timeout=3000`.
- Writes to user runtime service dirs; cleanup is robust but depends on trap and process completion.
- Exit-code handling relies on pipeline behavior in places (intentional ignored failure of activation call).

**Study notes**
- Good example of TAP in shell: `SKIP` via `1..0`, hard infra failures via `Bail out!`, test assertions via `ok/not ok`.
- Demonstrates D-Bus service activation contract: call to destination name can trigger activation even if method call ultimately fails.
- Shows practical distinction between “activation attempted” (touch marker exists) vs “service became functional” (not required here).

