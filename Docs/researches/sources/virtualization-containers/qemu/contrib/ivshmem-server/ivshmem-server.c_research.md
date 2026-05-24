# Research: sources/virtualization-containers/qemu/contrib/ivshmem-server/ivshmem-server.c

Source group: `group-036143-2b20ef7de674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/contrib/ivshmem-server/ivshmem-server.c`

- **Purpose**
  - Core ivshmem server runtime: creates shared memory + UNIX socket endpoint, accepts peers, distributes peer IDs and eventfd vector FDs via `SCM_RIGHTS`, tracks/disconnects peers, and exposes `select()` integration helpers.

- **Important symbols / configuration**
  - `IVSHMEM_SERVER_DEBUG`: gated stdout logging when `server->verbose`.
  - `IVSHMEM_SERVER_MAX_HUGEPAGE_SIZE` (`1 GiB`): upper bound for fallback truncate loop.
  - `IVSHMEM_SERVER_LISTEN_BACKLOG` (`10`): listen queue size.
  - `ivshmem_server_send_one_msg()`: sends LE `int64` payload + optional FD.
  - `ivshmem_server_handle_new_conn()`: allocates peer ID, initializes `EventNotifier` vectors, sends bootstrap protocol info (`IVSHMEM_PROTOCOL_VERSION`, peer ID, shm FD), advertises vectors to existing/new peers.
  - `ivshmem_server_ftruncate()`: rounds requested shm size to power-of-two and retries doubling size.
  - Public lifecycle/poll APIs: `init/start/close/get_fds/handle_fds/search_peer/dump`.

- **Dependencies**
  - QEMU infra: `qemu/osdep.h`, `qapi/error.h`, `qemu/host-utils.h` (`pow2ceil`), `qemu/sockets.h`, `event_notifier`, `QTAILQ`.
  - POSIX/Linux: `socket`, `bind`, `listen`, `sendmsg`, `SCM_RIGHTS`, `shm_open`, `ftruncate`, `mkstemp`, `select`-style fd sets.

- **Integration role**
  - Provides the reusable library-style server backend consumed by `main.c`.
  - Acts as control-plane for peer discovery and interrupt-vector FD exchange for ivshmem-capable clients (QEMU or ivshmem-client).

- **Risks / caveats**
  - Explicitly example-grade: some `send_one_msg` failures are ignored in advertise loops; partial propagation can desync peer view.
  - Peer sockets are treated as one-way liveness signals: any readable data causes disconnect.
  - ID allocation is linear scan over `uint16` space; may degrade with churn.
  - Uses fixed `IVSHMEM_SERVER_MAX_VECTORS` storage in struct; relies on caller validation.
  - `ftruncate` power-of-two growth may allocate larger-than-requested backing.

- **Study notes**
  - Protocol ordering matters at connect: version → peer ID → shm FD → vector FD announcements.
  - Distinguish `use_shm_open` (POSIX shm namespace) vs `mkstemp` path mode (file-backed, unlinked temp file).


## `sources/virtualization-containers/qemu/contrib/ivshmem-server/ivshmem-server.h`

- **Purpose**
  - Declares ivshmem server API, data model (`IvshmemServer`, `IvshmemServerPeer`), and operational limits for users of the server module.

- **Important symbols / configuration**
  - `IVSHMEM_SERVER_MAX_VECTORS` = `64`.
  - `IvshmemServerPeer`: linked-list node with `sock_fd`, `id`, `EventNotifier vectors[]`, `vectors_count`.
  - `IvshmemServer`: socket/shm paths and FDs, shm mode/size, vector count, `cur_id`, verbosity, peer list.
  - Public API surface: init/start/close/fd collection/fd handling/peer search/dump.

- **Dependencies**
  - `qemu/event_notifier.h`, `qemu/queue.h`, `hw/misc/ivshmem.h`, `<sys/select.h>`.

- **Integration role**
  - Contract boundary between CLI driver (`main.c`) and backend implementation (`ivshmem-server.c`).

- **Risks / caveats**
  - API docs state restart after `close()` is valid; callers must preserve struct lifetime and avoid stale fd_set usage.
  - Typo in comments (“profixied”, “interruptions”) signals documentation roughness but not functional issues.

- **Study notes**
  - `cur_id` is `uint16_t`, matching protocol/space assumptions in allocator logic.
  - Vector storage is embedded (no dynamic allocation), so max-vectors is compile-time constrained.


## `sources/virtualization-containers/qemu/contrib/ivshmem-server/main.c`

- **Purpose**
  - CLI entrypoint/daemon wrapper around ivshmem server backend: parses args, sets signal handling, starts server, optionally daemonizes, runs select loop.

- **Important symbols / configuration**
  - Defaults:
    - PID file: `/var/run/ivshmem-server.pid`
    - Socket: `/tmp/ivshmem_socket`
    - SHM name/path: `ivshmem`
    - SHM size: `4 MiB`
    - Vectors: `1`
    - Daemon mode by default (`foreground=0`)
  - `IvshmemServerArgs`: runtime config container.
  - `ivshmem_server_parse_args()`: supports `-M` POSIX shm object vs `-m` dir-backed mode, size parsing with suffixes, vector cap enforcement.
  - `ivshmem_server_poll_events()`: `select()` loop using backend fd helper APIs.
  - Signal behavior: ignores `SIGPIPE`; exits on `SIGTERM`/`SIGINT`.

- **Dependencies**
  - QEMU utilities: `parse_option_size`, `parse_uint_full`, `qemu_daemon`, error helpers.
  - POSIX: `getopt`, `sigaction`, `select`, file I/O for pidfile.

- **Integration role**
  - Orchestrates backend lifecycle and provides runnable tool (`ivshmem-server` binary).
  - Bridges user-facing options to backend initialization fields.

- **Risks / caveats**
  - Startup banner explicitly warns code is example-only.
  - Verbose mode forbidden in daemon mode; operational observability is limited when daemonized.
  - No robust pidfile locking/staleness handling.
  - Event loop is blocking `select()` with no timeout; shutdown depends on signal delivery/fd activity semantics.

- **Study notes**
  - `-M` and `-m` are mutually last-write-wins through shared switch path.
  - Error paths consistently jump to `err_close`/`err`, using backend cleanup for most resources.


## `sources/virtualization-containers/qemu/contrib/ivshmem-server/meson.build`

- **Purpose**
  - Build rule for `ivshmem-server` executable from `ivshmem-server.c` + `main.c`.

- **Important symbols / configuration**
  - `dependencies: [qemuutil, rt]` links QEMU utility layer and realtime library.
  - `build_by_default: host_os == 'linux'` restricts default build target to Linux hosts.
  - `install: false` keeps it as non-installed contrib binary unless explicitly handled elsewhere.

- **Dependencies**
  - Meson target generation depends on `genh` and QEMU build graph variables (`qemuutil`, `rt`).

- **Integration role**
  - Places server in QEMU contrib toolchain as an opt-in/example artifact rather than core installed component.

- **Risks / caveats**
  - Non-installed by default can hide tool availability for downstream users expecting packaged binaries.
  - Linux-only default build may leave portability regressions unnoticed on other hosts.

- **Study notes**
  - Build metadata aligns with “example code” stance in `main.c` (contrib + not installed).

