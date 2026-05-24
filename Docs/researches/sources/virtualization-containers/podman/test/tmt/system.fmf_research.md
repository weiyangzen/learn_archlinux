# Research: sources/virtualization-containers/podman/test/tmt/system.fmf

Source group: `group-034880-c09a7dbd9f62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/test/tmt/system.fmf`

**Purpose**
- Defines TMT system test matrix for Podman across local/remote and root/rootless modes.
- Centralizes package requirements and environment defaults used by `system.sh`.

**Important symbols / configuration**
- `require`: baseline deps `podman-tests`, `psmisc`.
- `environment`:
  - `PODMAN=/usr/bin/podman` (default CLI binary)
  - `QUADLET=/usr/libexec/podman/quadlet`
  - `ROOTLESS_USER="fedora"` (default non-root test account)
- `adjust+` conditional overrides:
  - `distro == centos-stream` → `ROOTLESS_USER=ec2-user`
  - `distro == rhel` → `ROOTLESS_USER=cloud-user`
  - `initiator != "packit"` → `RELEASE_TESTING=true`
- Test entries:
  - `/local-root`: `bash ./system.sh`
  - `/local-rootless`: `bash ./system.sh rootless`
  - `/remote-root`: sets `PODMAN=/usr/bin/podman-remote`, adds `require+: podman-remote`
  - `/remote-rootless`: same remote overrides + rootless arg
- All scenarios set `duration: 30m`.

**Dependencies**
- Runtime: TMT/FMF semantics (`environment+`, `require+`, `adjust+`), Podman test package layout.
- Remote modes explicitly depend on `podman-remote` binary/package.

**Integration role**
- Acts as orchestration layer for `system.sh`, passing mode via CLI arg and env vars.
- Encodes distro/user portability needed for rootless execution.

**Risks**
- Hardcoded `ROOTLESS_USER` values can fail if image/account naming differs.
- `initiator`-based `RELEASE_TESTING` toggle may change behavior between CI contexts.
- Assumes `/usr/bin/podman[-remote]` and quadlet path stability.

**Study notes**
- This file is matrix/config; behavior is implemented in `system.sh`.
- Key branch point is `PODMAN` value (local vs remote) plus `rootless` arg.

---

## FILE: `sources/virtualization-containers/podman/test/tmt/system.sh`

**Purpose**
- Executes Podman system BATS tests in rootful or rootless mode, with special handling for remote client tests.

**Important symbols / configuration**
- `set -exo pipefail`: strict/error-trace execution.
- `loginctl enable-linger "$ROOTLESS_USER"`: prepares persistent user services for rootless workflows.
- `rpm -q ...`: asserts installed package set (`podman`, `podman-tests`, `conmon`, `crun`, `netavark`, etc.).
- `system_service_cmd="/usr/bin/podman system service --timeout=0 &"`: starts background API service for remote client use.
- `test_cmd="... PODMAN_TESTING=/usr/bin/podman-testing bats ."`: runs upstream BATS suite at `/usr/share/podman/test/system`.
- Mode selection:
  - no arg: run as current user (rootful path), optionally start service for remote.
  - `rootless`: run commands via `su - "$ROOTLESS_USER"`.
- Remote cleanup: `killall -q podman` when using `podman-remote`.

**Dependencies**
- Shell/system tools: `bash`, `uname`, `loginctl`, `rpm`, `su`, `killall`.
- Test stack: `bats`, `podman-testing`, `/usr/share/podman/test/system` contents.
- Env from FMF: `PODMAN`, `ROOTLESS_USER`.

**Integration role**
- Test executor consumed by the four FMF scenarios.
- Bridges FMF env/mode into concrete test runtime behavior, including remote service lifecycle.

**Risks**
- Uses `eval` for command execution; quoting/injection risk if env vars are unexpectedly altered.
- `killall podman` is broad and may terminate unrelated Podman processes on shared hosts.
- Assumes target rootless user exists and can login via `su`.
- Service startup is backgrounded without readiness check; potential timing flakiness for remote tests.

**Study notes**
- Remote behavior is keyed entirely by `PODMAN == /usr/bin/podman-remote`.
- Rootless path runs both service (if remote) and tests under the target user context.
- `PODMAN_TESTING` is explicitly set here (comment in FMF notes this contract).

