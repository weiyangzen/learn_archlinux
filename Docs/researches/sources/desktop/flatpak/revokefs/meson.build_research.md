# Research: sources/desktop/flatpak/revokefs/meson.build

Source group: `group-009706-c2cb02c801cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/flatpak/revokefs/demo.c`
- **Purpose**: Minimal interactive demo that launches `revokefs-fuse` backend + FUSE sides, then revokes write capability by shutting down the control socket.
- **Important symbols/config**:
  - `socketpair(AF_UNIX, SOCK_SEQPACKET, ...)` creates backend/FUSE IPC channel.
  - `--backend` + `--socket=<fd>` used for writer process launch.
  - `fcntl(..., FD_CLOEXEC)` on backend-inherited non-needed FD.
  - `shutdown(sockets[1], SHUT_RDWR)` is the revocation trigger.
- **Dependencies**: GLib (`g_spawn_async`, `g_strdup_printf`), POSIX process/socket/fd APIs.
- **Integration role**: Test harness/dev demo only (`meson.build` sets `install: false`); demonstrates expected process model and revocation behavior.
- **Risks**:
  - No child reaping (`waitpid`) or lifecycle cleanup.
  - Assumes `./revokefs-fuse` exists in CWD.
  - Limited error recovery; exits on most failures.
- **Study notes**: Useful as the fastest way to understand runtime orchestration and why socket lifetime controls write authority.

## `sources/desktop/flatpak/revokefs/main.c`
- **Purpose**: Main FUSE filesystem implementation plus entrypoint; exposes `basepath` at mountpoint, with read ops local and write-sensitive ops delegated to writer side.
- **Important symbols/config**:
  - `REMOTE_FD_OFFSET`: tags remote writer-owned FDs in `fuse_file_info->fh`.
  - `ENSURE_RELPATH()`: normalizes FUSE paths to relative paths against `basefd`.
  - `callback_oper`: full FUSE op table.
  - CLI options via `fuse_opt_parse`: `--socket`, `--backend`, `--exit-with-fd`.
  - `conf.backend` path runs `do_writer(...)` directly; otherwise process can fork internal writer.
- **Dependencies**: libfuse, GLib, `libglnx`, `writer.h` RPC API, Linux/Unix syscalls (`openat`, `fstatat`, `renameat2`, etc.).
- **Integration role**: Frontend mount process and mode switcher (FUSE mode vs backend mode). Bridges VFS callbacks to writer RPC for mutable operations.
- **Risks**:
  - Extended attributes are hard-disabled (`-ENOTSUP`) and may affect software expecting xattrs.
  - `callback_access` intentionally “lies” for some write checks to satisfy userland patterns; semantics are pragmatic, not strict.
  - No explicit protocol/version handshake with writer side; assumes binary compatibility.
- **Study notes**: Core architectural split is here: local read-only fd-path ops vs writer-mediated mutable ops over socket.

## `sources/desktop/flatpak/revokefs/meson.build`
- **Purpose**: Build definitions for `revokefs-fuse` and `revokefs-demo`.
- **Important symbols/config**:
  - `revokefs-fuse` sources: `main.c`, `writer.c`; installs to `libexecdir`.
  - `revokefs-demo` source: `demo.c`; non-installed helper.
  - Dependencies: `base_deps`, `fuse_dep`, `libglnx_dep` (main binary), `base_deps` (demo).
- **Dependencies**: Meson project-level dependency objects defined elsewhere.
- **Integration role**: Encodes deliverable split (production binary vs local demo utility).
- **Risks**:
  - Runtime path assumptions for demo (`./revokefs-fuse`) are not solved by install layout.
- **Study notes**: Confirms writer and FUSE frontend are one executable with mode flags, not separate binaries.

## `sources/desktop/flatpak/revokefs/writer.c`
- **Purpose**: Implements writer-side RPC protocol and backend loop that performs mutable filesystem operations safely under `basefd`.
- **Important symbols/config**:
  - `do_request(...)`: client-side framed request/response over socket with `writev/readv`.
  - `request_*` functions: frontend RPC stubs used by FUSE callbacks.
  - `handle_*` functions: backend operation handlers (`mkdir`, `rename`, `open`, `read`, etc.).
  - `validate_path/get_valid_path`: rejects absolute/empty/`..` traversal for restricted path arguments.
  - `mask_mode`: strips setuid/setgid and world/group writable bits.
  - `outstanding_fds` hash table: tracks valid remote-open FDs for read/write/fsync/close authorization.
  - `do_writer(...)`: polling loop handling socket traffic and optional `exit_with_fd`.
- **Dependencies**: GLib (`GHashTable`, `GMutexLocker`), libfuse headers, libglnx, POSIX syscalls (`poll`, `openat`, `utimensat`, etc.).
- **Integration role**: Security/control boundary for writes; frontend delegates all mutable and remote-FD I/O here.
- **Risks**:
  - Malformed protocol input causes process exit (availability/DoS sensitivity).
  - Protocol has no versioning/negotiation; tightly coupled to shared struct layout.
  - Size caps (`MAX_DATA_SIZE`) may truncate large I/O requests (handled in chunks by caller expectations, but behavior must be understood).
  - Backend is single-threaded request handler; long operations can stall others.
- **Study notes**: This file defines most trust decisions; path validation + fd tracking are key to confinement guarantees.

## `sources/desktop/flatpak/revokefs/writer.h`
- **Purpose**: Shared protocol/API contract between frontend (`main.c`) and backend (`writer.c`).
- **Important symbols/config**:
  - `RevokefsOps` enum: opcode map for all RPC operations.
  - `RevokefsRequest`/`RevokefsResponse`: wire structs with fixed header + flexible `data[]`.
  - Size macros: `REQUEST_SIZE`, `RESPONSE_SIZE`, `MAX_DATA_SIZE` (`16384`), and max packet macros.
  - Public RPC prototypes: `request_*` plus `do_writer(...)`.
- **Dependencies**: Relies on GLib integer types and POSIX types (`mode_t`, `uid_t`, `off_t`, `timespec`) being available from includer context.
- **Integration role**: Single source of truth for wire format and operation surface.
- **Risks**:
  - ABI/protocol fragility if enum/order/struct fields change without coordinated update.
  - No explicit packing/version field; intended for tightly coupled same-build components.
- **Study notes**: Start here when tracing end-to-end flow; op enum + struct fields map directly to `writer.c` switch and `main.c` request calls.

