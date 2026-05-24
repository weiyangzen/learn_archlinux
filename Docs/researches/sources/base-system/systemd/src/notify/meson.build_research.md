# Research: sources/base-system/systemd/src/notify/meson.build

Source group: `group-008751-fc8f6bdb2018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/notify/meson.build`
- **Purpose**: Registers the `systemd-notify` binary in systemd’s Meson build graph.
- **Important symbols/config**:
  - `executables += [...]`: appends a new executable descriptor.
  - `'name': 'systemd-notify'`: output program name.
  - `'public': true`: marks it as an installed/public-facing tool.
  - `'sources': files('notify.c')`: single translation unit for this binary.
- **Dependencies**: Relies on shared Meson-side `executable_template` defined elsewhere in the systemd build system.
- **Integration role**: This is the binding point between source (`notify.c`) and packaging/install output (`systemd-notify` CLI).
- **Risks**:
  - Build behavior depends on `executable_template`; changes there can alter install flags, hardening, or linkage unexpectedly.
- **Study notes**:
  - To trace full build/link/runtime deps, inspect where `executable_template` is defined and global defaults for executables in top-level Meson files.

## `sources/base-system/systemd/src/notify/notify.c`
- **Purpose**: Implements `systemd-notify`, a CLI for sending sd_notify-style status messages, checking `sd_booted()`, or forking a child and waiting for its `READY=1`.
- **Important symbols/configuration**:
  - Action mode enum: `ACTION_NOTIFY`, `ACTION_BOOTED`, `ACTION_FORK`.
  - Global argument state: `arg_ready`, `arg_reloading`, `arg_stopping`, `arg_pid`, `arg_uid/gid`, `arg_no_block`, `arg_env`, `arg_exec`, `arg_fds`, `arg_fdname`, `arg_quiet`.
  - `parse_argv()`: validates option combinations and builds env payload/exec split behavior (`--exec ... ; ...`).
  - `get_manager_pid()` + `pidref_parent_if_applicable()`: choose source PID safely, avoiding PID 1/manager confusion via `MANAGERPID` and optional `MANAGERPIDFDID` consistency check.
  - `action_fork()`: sets up notify socket + event loop, forks child, forwards signals, exits on child termination or `READY=1`.
  - `run()`: composes notify variables (`READY=1`, `RELOADING=1`, `MONOTONIC_USEC=...`, `STATUS=...`, `MAINPID=...`, `FDSTORE=1`, `FDNAME=...`), sends with `sd_pid_notify(_with_fds)`, optionally barrier-waits, optionally `execvp()`.
- **Dependencies**:
  - libsystemd APIs: `sd_pid_notify`, `sd_pid_notify_with_fds`, `sd_pid_notify_barrier`, `sd_booted`, `sd_event_*`.
  - Internal systemd utility layers: option parsing, PID references, fdset management, notify receive path (`notify_recv`, `notify_socket_prepare`), signal/event helpers, logging, string/env helpers.
  - POSIX/syscalls: `setenv`, `unsetenv`, `setreuid/setregid`, `execvp`, `fcntl`.
- **Integration role**:
  - User-facing bridge from shell/scripts/service hooks to the systemd notification protocol.
  - Supports advanced service-manager interactions (main PID rebinding, fd store updates, synchronous barrier semantics).
  - `--fork` mode acts as a lightweight readiness wrapper for arbitrary commands.
- **Risks and edge cases**:
  - Privilege-sensitive UID/GID spoofing path (`--uid`) depends on effective privileges and deliberately keeps effective IDs for credential behavior.
  - `--exec` parsing is strict; missing `;` or empty post-`;` command fails hard.
  - FD passing can fail on duplicates/unpassed FDs; `-E2BIG` explicitly handled.
  - In `--fork`, success can propagate even without `READY=1` if child exits cleanly (intentional but can hide readiness-protocol mistakes for some workflows).
  - Option exclusivity is enforced; mixing notify payload flags with `--booted`/`--fork` is rejected.
- **Study notes**:
  - Read alongside manpage semantics for `systemd-notify(1)` and service `Type=notify` expectations.
  - For protocol-level behavior, track `notify_socket_prepare()`/`notify_recv()` and `sd_pid_notify_barrier()` handling in related source files.
  - The final `unsetenv("NOTIFY_SOCKET")` is intentional to prevent framework boilerplate from emitting implicit notify messages after user-controlled ones.

