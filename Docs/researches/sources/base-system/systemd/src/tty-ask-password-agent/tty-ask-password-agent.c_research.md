# Research: sources/base-system/systemd/src/tty-ask-password-agent/tty-ask-password-agent.c

Source group: `group-008866-7590bcda67b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/tty-ask-password-agent/meson.build`

**Purpose**
- Registers `systemd-tty-ask-password-agent` as a public executable in systemd’s Meson build graph.

**Important symbols/config**
- `executables += [ executable_template + { ... } ]`
- `name: systemd-tty-ask-password-agent`
- `public: true` (exported install target)
- `sources: files('tty-ask-password-agent.c')`

**Dependencies**
- Relies on shared `executable_template` conventions defined elsewhere in systemd build files.
- Single compilation unit: `tty-ask-password-agent.c`.

**Integration role**
- Build-time entry point wiring for the runtime agent binary used by systemd password request flow.

**Risks**
- Minimal by itself; misconfiguration here would make the agent unavailable or non-public.

**Study notes**
- Useful anchor when tracing where the binary name/path (`SYSTEMD_TTY_ASK_PASSWORD_AGENT_BINARY_PATH`) comes from in runtime codepaths.


### FILE: `sources/base-system/systemd/src/tty-ask-password-agent/tty-ask-password-agent.c`

**Purpose**
- Implements a user-facing/system agent that consumes password request files, asks for secrets via TTY or Plymouth, and sends responses to requester sockets.
- Also supports listing requests and broadcasting reminders via `wall`.

**Important symbols/configuration**
- Action mode enum and args:
  - `arg_action`: `ACTION_LIST`, `ACTION_QUERY`, `ACTION_WATCH`, `ACTION_WALL`
  - `arg_plymouth`, `arg_console`, `arg_device`
- CLI parsing in `parse_argv()`:
  - `--list`, `--query`, `--watch`, `--wall`, `--plymouth`, `--console[=DEVICE]`
  - Enforces conflicts (`--plymouth` vs `--console`; prompt options only with query/watch)
- Request parsing in `process_one_password_file()` via `[Ask]` keys:
  - `Socket`, `NotAfter`, `Message`, `PID`, `AcceptCached`, `Echo`, `Silent`
- Password handoff:
  - `send_passwords()` packs `+<pw>\0...` and sends over `AF_UNIX/SOCK_DGRAM`
- Prompting paths:
  - `agent_ask_password_tty()` -> `ask_password_tty()`
  - Plymouth path -> `ask_password_plymouth()`
  - Debug override env: `SYSTEMD_ASK_PASSWORD_AGENT_PASSWORD`
- Directory/event loop:
  - Scans `/run/systemd/ask-password` and optional per-user ask-password directory.
  - Watch mode uses `inotify` + `signalfd` + `ppoll_usec`.
- Multi-console fanout:
  - `ask_on_consoles()` discovers kernel consoles, forks per console, first completion wins, terminates others.

**Dependencies**
- Heavy internal systemd utility stack (`ask-password-api`, `conf-parser`, `inotify-util`, `terminal-util`, `pidref`, `set`, `notify`, etc.).
- Kernel/syscall interfaces: `signalfd`, `inotify`, `waitid`, `prctl(PR_SET_PDEATHSIG)`, UNIX datagram sockets.
- Runtime filesystem contracts:
  - request dirs under `/run/systemd/ask-password`
  - wall-block FIFOs under `/run/systemd/ask-password-block/*`

**Integration role**
- Acts as the bridge between password-request producers (writing ask.* files + sockets) and interactive secret entry backends.
- In watch mode behaves like a long-running service with readiness/stopping notifications.
- Supports environments with multiple `/dev/console` targets by parallel child agents.

**Risks / edge cases**
- Timeout handling note in code: error during processing may leave requester waiting (explicit FIXME).
- Security/debug footgun: env var password injection (`SYSTEMD_ASK_PASSWORD_AGENT_PASSWORD`) bypasses interaction if set.
- Permission-dependent behavior: silently skips unreadable/unwritable socket requests (logs info in query mode).
- Race sensitivity around request lifetime: handles `-ETIME`/`-ENOENT` as benign disappearance.
- Complex child lifecycle in multi-console mode; relies on signal/wait correctness to avoid orphan/hung agents.

**Study notes**
- Good call-chain to trace: `run()` -> `parse_argv()` -> optional `ask_on_consoles()` -> `process_and_watch_password_files()` -> `process_password_files()` -> `process_one_password_file()`.
- For behavior analysis, focus on:
  - request file schema (`[Ask]` parsing table),
  - mode-specific branches (`LIST/WALL/QUERY/WATCH`),
  - interaction between inotify watch loop and skipped-file timeout logic (`-ECANCELED` path).

