# Research: sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/docker-entrypoint.sh

Source group: `group-028349-2e01d1c36fb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/critest.sh`

**Purpose**
- Bootstraps a `systemd` service (`critest.service`) inside a test container/VM and provides two modes:
  - `start`: launch systemd and enable the service.
  - `exit`: inspect service logs/status and emit pass/fail marker to `/tmp/critest_exit_code.txt`, then power off.

**Important symbols / configuration**
- Writes unit file at `/etc/systemd/system/critest.service`.
- Unit config:
  - `Environment="IS_SYSTEMD_CGROUP=true"`
  - `ExecStart=/bin/bash /docker-entrypoint.sh`
  - `RemainAfterExit=yes`
  - output redirected to stdout/stderr device nodes.
- `echo_exit_code()` logic:
  - waits `30` seconds.
  - parses `systemctl status critest.service | grep "SUCCESS!"`.
  - extracts token before `"Failed"` via `awk` and treats `>0` as failure.
  - writes `0` or `1` to `/tmp/critest_exit_code.txt`.
  - always calls `/bin/systemctl poweroff`.

**Dependencies**
- Hard dependency on `systemd` userspace (`systemctl`, `/lib/systemd/systemd`, `journalctl`).
- Shell tools: `grep`, `awk`, `sleep`.
- Assumes `/docker-entrypoint.sh` exists and performs actual test run/output.

**Integration role**
- Acts as orchestration glue in `Dockerfile.test.d` test environment, likely for CRI/containerd e2e validation under `systemd` and cgroup settings.
- Produces a simple out-of-band result artifact (`/tmp/critest_exit_code.txt`) for external harness to read after shutdown.

**Risks / fragility**
- Status parsing is string-fragile (`"SUCCESS!"`, `"Failed"` token placement) and locale/output-format sensitive.
- Fixed `sleep 30` may race with slow test startup/completion.
- `echo_exit_code` powers off even when parsing is inconclusive.
- No default branch/error handling for unexpected `$1` values.

**Study notes**
- Trace where `/tmp/critest_exit_code.txt` is consumed.
- Confirm expected `SUCCESS!` log producer (probably test command launched via entrypoint/args).
- Check if systemd unit should include explicit restart/timeout semantics for clearer failure behavior.

---

### FILE: `sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/docker-entrypoint.sh`

**Purpose**
- Minimal entrypoint wrapper that enables cgroup v2 nesting support when available, then `exec`s the provided command.

**Important symbols / configuration**
- Strict shell mode: `set -eu -o pipefail`.
- cgroup v2 detection: existence of `/sys/fs/cgroup/cgroup.controllers`.
- Setup sequence (from Docker-in-Docker pattern reference):
  - create `/sys/fs/cgroup/init`
  - move processes from root cgroup to `init` (`xargs ... cgroup.procs || :`)
  - enable all controllers in subtree via `cgroup.subtree_control` using `sed` transform.
- Final handoff: `exec "$@"`.

**Dependencies**
- Kernel cgroup filesystem mounted and writable as needed.
- Utilities: `mkdir`, `xargs`, `sed`.
- Relies on caller passing command args; otherwise `exec "$@"` fails under `-u/-e`.

**Integration role**
- Pre-flight environment fixup for nested container/runtime tests so child runtimes can manage cgroups under v2.
- Consumed by `critest.service` (`ExecStart=/bin/bash /docker-entrypoint.sh`), implying runtime command may be injected elsewhere (service args or script invocation context).

**Risks / fragility**
- Requires elevated privileges/cgroup write access; can fail in restricted environments.
- If no command arguments are provided, script exits with error due to strict mode.
- Silent ignore (`|| :`) on moving procs may mask partial setup issues.

**Study notes**
- Verify how command arguments are supplied in this test harness; current service line appears to invoke script without explicit args.
- Compare behavior with referenced Moby dind snippet for version drift.
- Confirm whether cgroup v1 path is intentionally no-op (it is, by current condition).

