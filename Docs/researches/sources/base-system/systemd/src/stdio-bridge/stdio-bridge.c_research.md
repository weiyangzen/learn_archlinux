# Research: sources/base-system/systemd/src/stdio-bridge/stdio-bridge.c

Source group: `group-008834-c07655f406c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/stdio-bridge/meson.build`

**Purpose**
Defines build-system registration for the `systemd-stdio-bridge` executable.

**Important symbols/configuration**
- Adds one entry to `executables` via `executable_template + { ... }`.
- `name: 'systemd-stdio-bridge'`
- `public: true` (installed/exposed as a public binary in systemd build conventions)
- `sources: files('stdio-bridge.c')`

**Dependencies**
- Implicitly depends on Meson variables/macros defined elsewhere:
  - `executables`
  - `executable_template`

**Integration role**
- Build glue that ensures `stdio-bridge.c` is compiled and shipped as `systemd-stdio-bridge`.

**Risks**
- Behavior depends on upstream template defaults (compiler flags, link deps, install policy); this file itself is minimal and does not pin those.

**Study notes**
- To understand final link dependencies and install paths, inspect where `executable_template` is declared and consumed in parent Meson files.

---

### FILE: `sources/base-system/systemd/src/stdio-bridge/stdio-bridge.c`

**Purpose**
Implements `systemd-stdio-bridge`: forwards D-Bus traffic bidirectionally between:
1. A real bus connection (`a`) to user/system/machine bus, and  
2. A stdio or passed socket endpoint (`b`) acting as a server-side bus endpoint.

**Important symbols/configuration**
- Global CLI state:
  - `arg_bus_path`
  - `arg_transport` (`BUS_TRANSPORT_LOCAL` default)
  - `arg_runtime_scope` (`RUNTIME_SCOPE_SYSTEM` default)
  - `arg_quiet`
- CLI parsing:
  - `--user`, `--system`
  - `-p/--bus-path PATH`
  - machine option via `OPTION_COMMON_MACHINE` + `parse_machine_argument`
  - `-q/--quiet`
  - rejects positional args
- Core helpers:
  - `bus_set_address(...)` selects address strategy by transport/scope.
- Main runtime (`run`):
  - Uses socket activation (`sd_listen_fds`): either stdin/stdout or one passed FD.
  - Detects Unix socketness (`sd_is_socket`) to control FD negotiation.
  - Creates/starts bus `a` (client side).
  - Creates/starts bus `b` with `sd_bus_set_fd`, `sd_bus_set_server`, `sd_bus_set_anonymous(true)`.
  - Event loop:
    - `sd_bus_process` both sides
    - forward messages with `sd_bus_send`
    - clean-exit on disconnect signal/errors
    - poll integration via `sd_bus_get_fd/events/timeout` + `ppoll_usec`.

**Dependencies**
- libsystemd APIs:
  - `sd-bus.h` (`sd_bus_*`, `sd_bus_message_*`)
  - `sd-daemon.h` (`sd_listen_fds`, `SD_LISTEN_FDS_START`, `sd_is_socket`)
- Systemd internal utilities:
  - logging/error helpers (`log_full_errno`, `bus_log_connect_full`, `ERRNO_IS_*`)
  - option framework (`OptionParser`, `FOREACH_OPTION_OR_RETURN`, `OPTION_*`)
  - time/poll helpers (`now`, `usec_sub_unsigned`, `ppoll_usec`)
  - address helpers (`bus_set_address_user/system/machine`)

**Integration role**
- Acts as a protocol bridge endpoint for environments where a D-Bus connection must traverse stdio/socket boundaries (e.g., spawned helpers, transport adapters, activation pipelines).
- Keeps server identity aligned by copying bus ID from `a` into server mode `b` (`sd_bus_set_server(..., server_id)`).

**Risks**
- `sd_bus_set_anonymous(true)` on side `b` deliberately relaxes authentication; safe use depends on endpoint trust boundary.
- Single-FD activation assumption: fails if more than one FD is passed.
- Forwarding loop is blind relay; no policy/filtering here.
- Behavior on non-UNIX endpoints downgrades FD passing negotiation.

**Study notes**
- Read with `bus-util.*`/`bus-internal.*` to understand machine transport semantics and connection logging details.
- Useful to trace disconnect handling: both `ERRNO_IS_NEG_DISCONNECT` and `org.freedesktop.DBus.Local.Disconnected` are treated as clean termination.

