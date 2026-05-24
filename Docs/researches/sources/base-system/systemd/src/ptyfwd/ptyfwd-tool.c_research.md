# Research: sources/base-system/systemd/src/ptyfwd/ptyfwd-tool.c

Source group: `group-008778-af66dc507357`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/ptyfwd/meson.build`

- **Purpose**: Registers the `systemd-pty-forward` executable in systemd’s Meson build graph.
- **Important symbols/configuration**:
  - `executables += [...]`: appends a build target descriptor.
  - `'name': 'systemd-pty-forward'`: output binary name.
  - `'public': true`: marks target as public/installable CLI tooling in systemd’s build conventions.
  - `'sources': files('ptyfwd-tool.c')`: single translation unit for this tool.
- **Dependencies**:
  - Implicitly depends on shared `executable_template` and surrounding Meson infrastructure from the parent build.
- **Integration role**:
  - Build-system entry point that exposes the PTY forwarding CLI tool as a first-class systemd binary.
- **Risks**:
  - If `executable_template` defaults change, runtime/link behavior can shift without local file changes.
  - Single-source registration means accidental omission/rename of `ptyfwd-tool.c` will break target generation.
- **Study notes**:
  - To understand install path, hardening flags, and link dependencies, inspect where `executable_template` is defined.

---

### `sources/base-system/systemd/src/ptyfwd/ptyfwd-tool.c`

- **Purpose**: Implements `systemd-pty-forward`, a CLI wrapper that spawns a command on a PTY and forwards terminal I/O/events, with optional terminal background color and title control.
- **Important symbols/configuration**:
  - Global args: `arg_quiet`, `arg_read_only`, `arg_background`, `arg_title`.
  - `help()`: renders usage and option table.
  - `parse_argv(...)`: parses options and enforces presence of a command; supports:
    - `-q/--quiet`
    - `--read-only`
    - `--background=COLOR` via `parse_background_argument`
    - `--title=TITLE`
  - `pty_forward_handler(...)`: handles PTY disconnect/errors; exits event loop cleanly on disconnect.
  - `helper_on_exit(...)`: maps child termination to shell-like status (`+128` for signal death).
  - `run(...)`: main flow:
    - setup logging and parse args
    - create event loop (`sd_event_default`)
    - allocate PTY master/peer (`openpt_allocate`, `pty_open_peer`)
    - create forwarder (`pty_forward_new`) with optional `PTY_FORWARD_READ_ONLY`
    - apply background/title settings (`pty_forward_set_background_color`, `pty_forward_set_title`)
    - fork child with PTY as stdio (`pidref_safe_fork_full`)
    - child creates new session (`terminal_new_session`) and `execvp(...)`
    - parent installs child watcher and signal forwarding (`event_add_child_pidref`, `event_forward_signals`)
    - runs loop (`sd_event_loop`)
  - `DEFINE_MAIN_FUNCTION_WITH_POSITIVE_FAILURE(run)`: standard systemd main wrapper.
- **Dependencies**:
  - Heavy internal systemd utility stack: option parsing, logging, PTY helpers, `sd-event`, pidref/process helpers, string/vector utilities, terminal helpers.
  - POSIX/system calls: PTY open, fork/exec model, signal/child status semantics.
- **Integration role**:
  - User-facing front-end over shared PTY forwarding infrastructure (`ptyfwd.h`).
  - Bridges CLI option surface to reusable runtime components (event loop, signal forwarding, PTY control).
- **Risks**:
  - `execvp` inherits environment/path behavior; unexpected command resolution possible if caller environment is untrusted.
  - Signal-forwarding correctness depends on event-source priority ordering; regressions here can target dead children (comment indicates this is actively guarded).
  - `--title` is gated by `shall_set_terminal_title()`; behavior may vary by terminal/session context.
  - Read-only mode blocks stdin input, which may surprise scripts expecting interactive fallback.
- **Study notes**:
  - Review `ptyfwd.h` and implementation for escape-sequence handling (`^]` disconnect logic) and security constraints.
  - Check `event_forward_signals` and `pty_forward_signals` definitions to understand exact forwarded signal set.
  - Follow `pidref_safe_fork_full` flags (`FORK_RESET_SIGNALS`, `FORK_DEATHSIG_SIGTERM`, `FORK_REARRANGE_STDIO`) to confirm lifecycle/cleanup guarantees.

