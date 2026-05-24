# Research: sources/virtualization-containers/runc/utils_linux.go

Source group: `group-037019-dbb427e9bb39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/runc/utils_linux.go`

**Purpose**
Linux-specific runtime helpers for `runc` command execution flow: loading/creating containers, validating process spec, mapping OCI process config into `libcontainer.Process`, wiring stdio/TTY/pidfd/notify sockets, and orchestrating create/run/restore lifecycle via `runner`.

**Important symbols and configuration**
- `errEmptyID`: shared validation error for missing container ID.
- `getContainer(cmd)`: loads existing container from `--root` + `id`.
- `newProcess(*specs.Process)`: core OCI-to-libcontainer translation (UID/GID, caps, rlimits, CPU affinity, console size, security labels/profiles).
- `setupIO(...)`: handles TTY vs non-TTY and detach behavior; supports console socket handoff.
- `createPidFile(path, process)`: atomic PID file write via temp file + rename.
- `createContainer(...)`: builds libcontainer config through `specconv.CreateLibcontainerConfig` with flags like `--systemd-cgroup`, `--no-pivot`, rootless cgroup mode.
- `runner` + `runner.run(...)`: main execution coordinator.
  - Supports actions `CT_ACT_CREATE`, `CT_ACT_RUN`, `CT_ACT_RESTORE`.
  - Configures subreaper, signal forwarding, preserved/listen FDs, pidfd socket, notify socket, cleanup/termination behavior.
- `checkTerminal(...)`: enforces valid combinations of detach/terminal/console socket.
- `validateProcessSpec(...)`: checks required `Process` fields and SELinux constraints.
- `setupPidfdSocket(...)`: kernel-gated (`>=5.3`) pidfd socket setup.
- `maybeLogCgroupWarning(...)`: warns when permission errors may be cgroup access issues.

**Dependencies**
- OCI + runtime internals: `specs-go`, `libcontainer`, `configs`, `specconv`.
- Linux/system: `golang.org/x/sys/unix`, kernel version checks, subreaper APIs.
- Security/context: SELinux (`go-selinux`), AppArmor field passthrough.
- I/O and activation: unix sockets, systemd-style activation files.
- Package-local collaborators (not shown): `tty`, `setupProcessPipes`, `newSignalHandler`, `notifySocket`, `setupSpec`, `revisePidFile`, `shouldUseRootlessCgroupManager`.

**Integration role**
This file is the glue between CLI inputs and low-level container process launch. It assembles process/runtime state, enforces argument invariants, starts/restores/runs the container, and manages host-side lifecycle concerns (signals, cleanup, pid files, fd passing).

**Risks and edge cases**
- `getDefaultImagePath()` panics on `os.Getwd` failure.
- `runner.run()` panics on unknown action (hard fail path).
- Preserved FD handling assumes expected descriptor availability; mismatch fails startup.
- Kernel/version dependency for `--pidfd-socket`; fails on older kernels.
- Console socket and detach/TTY combinations are strict; misconfiguration errors are common.
- Minor typo in error text: `"failed to dail"` (likely should be `"dial"`), can affect diagnostics searchability.
- SELinux label validation fails when SELinux disabled; can surprise cross-environment runs.

**Study notes**
- Most operational behavior is in `runner.run`; trace this first for launch semantics.
- Compare `CT_ACT_CREATE` vs `CT_ACT_RUN` vs `CT_ACT_RESTORE` paths to understand detach and notify differences.
- Follow `specconv.CreateLibcontainerConfig` inputs to see how CLI flags alter cgroups/rootless behavior.
- Review paired types/functions (`tty`, `notifySocket`, signal handler) to complete end-to-end launch model.

