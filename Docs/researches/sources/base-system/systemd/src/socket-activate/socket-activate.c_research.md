# Research: sources/base-system/systemd/src/socket-activate/socket-activate.c

Source group: `group-008831-b415d0efdeec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/socket-activate/meson.build`
- **Purpose**: Registers the `systemd-socket-activate` binary in the systemd build.
- **Important symbols/config**:
  - `executables += [ executable_template + { ... } ]`: appends one executable definition.
  - `name: 'systemd-socket-activate'`: output binary name.
  - `public: true`: marks it as a public/installed tool.
  - `sources: files('socket-activate.c')`: single translation unit.
- **Dependencies**: Relies on shared `executable_template` provided by parent Meson files.
- **Integration role**: Build-system entry point wiring this tool into the base systemd utilities set.
- **Risks**:
  - If `executable_template` defaults change globally, behavior/install flags for this tool change implicitly.
- **Study notes**:
  - Cross-check top-level Meson for install path, default hardening flags, and feature toggles inherited by `executable_template`.

### `sources/base-system/systemd/src/socket-activate/socket-activate.c`
- **Purpose**: CLI utility that opens/listens on sockets (or consumes passed FDs), then launches a target command on readiness/connection, optionally per-connection (`--accept`) and optionally inetd-style (`--inetd`).
- **Important symbols/configuration**:
  - Global args: `arg_listen`, `arg_accept`, `arg_socket_type`, `arg_setenv`, `arg_fdnames`, `arg_inetd`, `arg_now`.
  - Core flow:
    - `parse_argv()` validates combinations and parses options.
    - `open_sockets()` imports `sd_listen_fds()`, opens additional `--listen` sockets, sets CLOEXEC policy, builds epoll unless `--now`.
    - Main loop in `run()` waits on epoll and either:
      - one-shot exec via `exec_process(...)` (non-accept mode), or
      - `do_accept()` + `fork_and_exec_process()` per connection.
  - Environment contract for child:
    - preserves selected vars (`TERM`, `COLORTERM`, `NO_COLOR`, `PATH`, `USER`, `HOME`),
    - sets `LISTEN_FDS`, `LISTEN_PID`, optionally `LISTEN_PIDFDID`, and `LISTEN_FDNAMES`,
    - applies `--setenv/--environment`.
- **Dependencies**:
  - Heavy use of internal systemd utility layers (`strv`, logging, fd/process helpers, option parser, pidref/pidfd helpers).
  - External interfaces: `sd-daemon` protocol (`sd_listen_fds` semantics), Linux `epoll`, `accept4`, `waitid`, `sigaction`, `execvpe`.
- **Integration role**:
  - Acts as a bridge between socket activation semantics and arbitrary executables, including passthrough of pre-opened FDs from a supervising environment.
  - Sends readiness/stopping notifications via `notify_start(...)` cleanup hook.
- **Risks / edge cases**:
  - File-descriptor leak on some error paths is explicitly acknowledged in code comments.
  - `--inetd` restrictions: only meaningful with one FD (unless `--accept`); `--fdname` ignored with `--inetd`.
  - Option incompatibilities enforced: `--datagram` with `--accept` invalid, `--accept` with `--now` invalid, `--datagram` with `--seqpacket` invalid.
  - SIGCHLD handler performs logging during signal handling; generally sensitive area for async-signal-safety concerns.
  - In non-accept mode, it executes once and exits after first readiness event; this is intentional but easy to misread.
- **Study notes**:
  - Validate behavior matrix by mode: `{accept, non-accept} × {inetd, non-inetd} × {now, epoll}`.
  - Trace FD numbering assumptions around `SD_LISTEN_FDS_START` and rename/dup path.
  - Compare emitted env vars with consumers expecting `sd_listen_fds`/fd names semantics.

