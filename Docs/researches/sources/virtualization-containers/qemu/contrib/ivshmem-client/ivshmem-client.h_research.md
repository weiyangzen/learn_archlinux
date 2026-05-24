# Research: sources/virtualization-containers/qemu/contrib/ivshmem-client/ivshmem-client.h

Source group: `group-036142-a3f7db3b8bec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/contrib/ivshmem-client/ivshmem-client.c`
- **Purpose**: Implements the runtime library for a host-side ivshmem client that connects to the ivshmem Unix socket server, tracks peers/vectors, handles eventfd notifications, and sends interrupts (kicks) to peers.
- **Important symbols**:
  - `IVSHMEM_CLIENT_DEBUG`: conditional stdout logging gated by `client->verbose`.
  - `ivshmem_client_read_one_msg()`: core socket protocol reader; receives `int64_t index` plus optional passed FD via `SCM_RIGHTS`.
  - `ivshmem_client_handle_server_msg()`: processes peer add/remove and vector FD announcements.
  - `ivshmem_client_connect()`: protocol handshake sequence (version, local id, shm fd).
  - `ivshmem_client_handle_fds()`: dispatches server-socket events and local eventfd interrupts.
  - `ivshmem_client_notify*()`: write `uint64_t kick=1` to vector FDs (single, peer-wide, broadcast).
- **Key protocol/config behavior**:
  - Handshake expects strict message order and values: protocol version, local peer id (`>=0`), then shared memory FD with index `-1`.
  - Incoming peer/vector metadata is dynamic; peer deletion is represented by `fd == -1`.
  - Vector capacity enforced by `G_N_ELEMENTS(peer->vectors)` (64 from header).
- **Dependencies**:
  - POSIX socket/FD primitives (`socket`, `connect`, `recvmsg`, `read`, `write`, `close`).
  - Unix ancillary data (`cmsghdr`, `SCM_RIGHTS`) for FD passing.
  - QEMU/GLib helpers (`qemu/osdep.h`, `qemu/queue.h`, `g_malloc0`, `g_free`, `GINT64_FROM_LE`).
- **Integration role**:
  - Serves as reusable API consumed by `main.c` interactive tool.
  - Bridges select-loop fd handling to ivshmem server protocol and peer eventfd signaling.
  - Exposes callback hook `notif_cb` for upper-layer behavior on received interrupts.
- **Risks / edge cases**:
  - `ivshmem_client_close()` calls `close()` on possibly `-1` FDs (safe-ish but noisy semantics; no errno handling).
  - `ivshmem_client_handle_fds()` uses `if (...) ... else if (...)`: if both server socket and eventfd are ready, only one branch runs that iteration.
  - Partial/invalid `recvmsg` payloads immediately treated as fatal; robustness depends on server correctness.
  - No synchronization; not thread-safe by design.
- **Study notes**:
  - This code is a concrete example of ivshmem server control-plane protocol usage in user space.
  - Good reference for Unix FD-passing patterns with mixed scalar + ancillary data frames.

### `sources/virtualization-containers/qemu/contrib/ivshmem-client/ivshmem-client.h`
- **Purpose**: Public interface and data model for the ivshmem client helper library.
- **Important symbols/configuration**:
  - `IVSHMEM_CLIENT_MAX_VECTORS 64`: fixed per-peer vector cap.
  - `IvshmemClientPeer`: peer id + vector FD array + vector count; reused for local peer state.
  - `IvshmemClient`: socket path/FDs, shared memory FD, peer list, local peer, notification callback, verbosity flag.
  - API entry points: `init`, `connect`, `close`, `get_fds`, `handle_fds`, notify variants, peer lookup, dump.
- **Dependencies**:
  - `sys/select.h` for `fd_set` API contract.
  - QEMU queue macros and ivshmem protocol definitions via `hw/misc/ivshmem.h`.
- **Integration role**:
  - Defines stable boundary between protocol/FD logic (`ivshmem-client.c`) and consumer applications (`main.c` or other host tools).
  - Callback typedef (`IvshmemClientNotifCb`) enables host-specific reactions to incoming kicks.
- **Risks / constraints**:
  - Fixed vector limit may mismatch future deployments needing >64 vectors.
  - Public struct fields are mutable; no encapsulation barriers against misuse by callers.
- **Study notes**:
  - Comments clearly document expected select-loop usage pattern and lifecycle ordering (`init -> connect -> poll/handle -> close`).

### `sources/virtualization-containers/qemu/contrib/ivshmem-client/main.c`
- **Purpose**: Standalone CLI/debug client built on the library; offers interactive commands and continuous reconnect behavior.
- **Important symbols/configuration**:
  - Defaults: `verbose=0`, socket path `/tmp/ivshmem_socket`.
  - CLI options: `-h`, `-v`, `-S <path>`.
  - Commands: `dump`, `int <peer> <vector>`, `int <peer> all`, `int all`, `help/?`.
  - `ivshmem_client_poll_events()`: select loop monitoring stdin + library FDs.
  - `ivshmem_client_notification_cb()`: prints received peer/vector notifications.
- **Dependencies**:
  - Uses `ivshmem-client.h` API plus standard Unix I/O/select/signal routines.
  - Ignores `SIGPIPE` to avoid process termination on broken pipe writes.
- **Integration role**:
  - Test harness and operational debugging tool for ivshmem server/client interactions.
  - Demonstrates canonical integration pattern for embedding the library in host processes.
- **Risks / edge cases**:
  - Reconnect loop calls `ivshmem_client_close()` only after disconnection path; initial failed connects rely on `connect()` cleanup.
  - Command parser is simple and permissive; no strict validation beyond `sscanf`.
  - Poll loop is blocking with no shutdown command; termination is external (signal/kill).
- **Study notes**:
  - Useful for understanding expected operator workflow and on-the-wire effects of notify operations.

### `sources/virtualization-containers/qemu/contrib/ivshmem-client/meson.build`
- **Purpose**: Build definition for the standalone `ivshmem-client` executable.
- **Important configuration**:
  - Target name: `ivshmem-client`.
  - Sources: `ivshmem-client.c`, `main.c`, plus generated headers via `genh`.
  - Dependency: `glib`.
  - `build_by_default: host_os == 'linux'` limits default build activation to Linux hosts.
  - `install: false` keeps it as a contrib/non-installed tool by default.
- **Integration role**:
  - Positions this client as a developer/debug utility within QEMU contrib rather than a packaged runtime component.
- **Risks / constraints**:
  - Linux-only default build may hide regressions on non-Linux unless explicitly enabled.
  - Non-installed target means downstream users must run from build tree or add custom install steps.
- **Study notes**:
  - Small, explicit build recipe reflects narrow scope and low coupling beyond GLib/QEMU build environment.

