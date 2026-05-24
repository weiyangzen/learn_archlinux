# Research: sources/virtualization-containers/runc/tests/integration/version.bats

Source group: `group-037064-ac6268cf6c7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/tests/integration/tty.bats`

- **Purpose**: Validates TTY behavior for `runc run/exec/create` across interactive and non-interactive stdin, terminal ownership, terminal sizing, and `terminal=false` flows.
- **Important symbols/config**:
  - `setup_busybox`, `teardown_bundle` lifecycle.
  - `update_config` mutations for `.process.args`, `.process.user.{uid,gid}`, `.process.terminal`, `.readonly`.
  - `--console-socket`, `-t`, `-d`, `-p` (`process.json` for exec console size).
  - Assertions on `lines[]`, `status`, `testcontainer`, `wait_pids_gone`.
- **Dependencies**:
  - BATS helpers, BusyBox tools (`stty`, `readlink`, `stat`, `tty`, `cat`).
  - Rootless gating via `requires rootless_idmap` for TTY ownership/chmod constraints.
- **Integration role**:
  - Guards CLI/runtime regressions in pty allocation, fd wiring (`/proc/self/fd/[012]`), uid/gid handling of tty device, and detached/non-detached IO handling (references #1354).
- **Risks/edge cases**:
  - Environment-sensitive: rootless + idmap availability, TTY group assumptions (`gid 5`), console socket reliability.
  - Flakiness risk in detached exec timing (`pid.txt`, wait loop).
- **Study notes**:
  - Good map of how OCI process fields affect runtime tty plumbing.
  - Distinguishes behavior between container init (`run/create`) and secondary process (`exec`).

## FILE: `sources/virtualization-containers/runc/tests/integration/umask.bats`

- **Purpose**: Confirms OCI `process.user.umask` is applied and observable both for PID 1 and exec’d process.
- **Important symbols/config**:
  - `update_config '.process.user += {"umask":63}'`.
  - Checks `/proc/1/status` and `/proc/self/status` `Umask:` lines for octal `77`.
- **Dependencies**:
  - BusyBox container, `grep`, procfs exposure.
- **Integration role**:
  - Verifies runc propagates user-level process attributes consistently across initial and exec contexts.
- **Risks/edge cases**:
  - Assertion is substring-based (`*77*`), not exact field parse.
- **Study notes**:
  - Explicit decimal-to-octal expectation documents interface nuance in OCI vs kernel display.

## FILE: `sources/virtualization-containers/runc/tests/integration/update.bats`

- **Purpose**: Broad coverage of `runc update` semantics for cgroups and resources (memory/swap, pids, cpu quota/period/shares/burst/idle, cpuset, RT, block I/O, devices, paused containers, unified map/systemd interactions).
- **Important symbols/config**:
  - `setup`: initializes known resource baselines in `.linux.resources`.
  - Capability gating via `requires ...` (e.g., `cgroups_v1/v2`, `rootless_cgroup`, `systemd_v252`, `cgroups_rt`, `cgroups_cpu_idle`, `cgroups_cpuset`).
  - Dynamic key mapping (`MEM_LIMIT`, `MEM_SWAP`, systemd property names) for v1/v2 compatibility.
  - Update input modes: CLI flags and JSON via `-r -` / JSON file.
  - Helper checks: `check_cgroup_value`, `check_systemd_value`, `check_cpu_quota`, `check_cpu_shares`, `check_cpu_burst`, `check_cpu_weight`, `check_cgroup_dev_iops`.
- **Dependencies**:
  - Kernel cgroup controllers, systemd versions/driver behavior, `/sys/fs/cgroup`, `systemctl`, `lsblk`, BusyBox.
  - External binaries: `recvtty` in device-transition race test.
- **Integration role**:
  - Core regression net for runtime resource mutation correctness across drivers (cgroupfs/systemd), controller versions, and historical bugfixes (multiple linked issues/PRs).
- **Risks/edge cases**:
  - High environmental variance: kernel/systemd versions, swap presence, CPU/NUMA topology, distro-specific exclusions (`almalinux-9.4`).
  - Timing/race-sensitive scenarios (devices minimal-transition loop, OOM behavior with `checkBeforeUpdate`).
  - Some tests intentionally accept non-determinism (OOM update exit status not asserted).
- **Study notes**:
  - This file effectively encodes runc’s update contract matrix; useful as specification-by-tests.
  - Pay attention to v2 swap semantics (swap separate from memory) and systemd remapping quirks (`TasksMax=0` -> `1`).

## FILE: `sources/virtualization-containers/runc/tests/integration/userns.bats`

- **Purpose**: Validates user namespace behavior with bind mounts, namespace joining, SELinux interaction, external namespace ownership cases, and network device handoff.
- **Important symbols/config**:
  - Setup creates accessible/inaccessible bind sources and mount targets; optional userns mappings when running as root.
  - `to_umount_list` tracks temporary bind-mounted namespace fds for teardown cleanup.
  - Namespace path rewrites via `.linux.namespaces[].path`, plus deletion of `.linux.uidMappings/.gidMappings` when joining existing userns.
  - Tests special cases: two inaccessible mounts, `exec` with bind mounts, cgroupfs-order regression, bind-mounted nsfd “slow path”, wrong-owner external netns, SELinux mount label, `.linux.netDevices`.
- **Dependencies**:
  - Root vs rootless behavior, `jq`, `mount`, `unshare`, `ip`, SELinux tools (`selinuxenabled`), cgroups v1 condition for one regression.
- **Integration role**:
  - Covers subtle privilege and mount-fd plumbing in libcontainer when crossing namespace boundaries; protects namespace join correctness and cleanup behavior.
- **Risks/edge cases**:
  - Strong host dependence (SELinux mode, namespace permissions, kernel/distro behavior noted for AlmaLinux).
  - Complex mount/ns setup increases flake/debug complexity.
- **Study notes**:
  - Comments document key internal mechanism: pre-opened mount fds passed via `SCM_RIGHTS` (`_LIBCONTAINER_MOUNT_FDS` path).
  - Useful reference for composing containers that join external namespaces safely.

## FILE: `sources/virtualization-containers/runc/tests/integration/version.bats`

- **Purpose**: Smoke test for `runc -v` output shape.
- **Important symbols/config**:
  - Regex assertions for semantic version line, commit line, and OCI spec version line.
- **Dependencies**:
  - Only `runc` binary and BATS harness.
- **Integration role**:
  - Fast sanity guard that CLI metadata output remains present/parseable for downstream tooling.
- **Risks/edge cases**:
  - Strict line-order assumptions could fail on formatting changes without functional breakage.
- **Study notes**:
  - Minimal test; mainly useful as contract check for scripts that parse `runc version`.

