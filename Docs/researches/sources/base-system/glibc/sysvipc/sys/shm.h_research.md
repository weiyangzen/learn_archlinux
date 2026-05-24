# Research: sources/base-system/glibc/sysvipc/sys/shm.h

Source group: `group-003267-db58ec8f3deb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysvipc/sys/ipc.h`

**Purpose**
- Base public header for System V IPC in glibc.
- Centralizes common IPC types and `ftok()` declaration used by msg/sem/shm APIs.

**Important symbols / configuration**
- Includes arch/ABI-specific internals via `<bits/ipctypes.h>` and `<bits/ipc.h>` (e.g., `struct ipc_perm`, IPC constants).
- Conditionally defines standard typedefs if not already present: `uid_t`, `gid_t`, `mode_t`, `key_t`.
- Declares `key_t ftok(const char *pathname, int proj_id)`.

**Dependencies**
- `<features.h>` for feature-test and declaration macros.
- `__BEGIN_DECLS` / `__END_DECLS` for C++ compatibility.

**Integration role**
- Foundational include for `sys/msg.h`, `sys/sem.h`, `sys/shm.h`.
- Ensures all SysV IPC families share a consistent key/type surface.

**Risks / gotchas**
- `ftok()` key generation is not guaranteed globally unique; collisions are possible.
- Behavior and layout details depend on `bits/*` headers (platform-specific ABI coupling).

**Study notes**
- Read with `bits/ipc.h` and `bits/ipctypes.h` to understand actual constants/struct layout per architecture.
- Track feature macros in `<features.h>` to see when symbols are exposed.

---

### `sources/base-system/glibc/sysvipc/sys/msg.h`

**Purpose**
- Public API header for System V message queues.

**Important symbols / configuration**
- Imports common IPC types via `<sys/ipc.h>`.
- Pulls queue ABI from `<bits/msq.h>` (`struct msqid_ds`, command flags).
- Defines `pid_t`/`ssize_t` conditionally.
- Under `__USE_GNU`, exposes template `struct msgbuf` with `mtype` and `mtext[1]`.
- Declares:
  - `msgctl`, with `__USE_TIME64_REDIRECTS` redirection to `__msgctl64`.
  - `msgget`, `msgrcv`, `msgsnd`.
- `msgrcv` and `msgsnd` are explicit cancellation points (not `__THROW`).

**Dependencies**
- `<stddef.h>` (`size_t`), `<bits/types/time_t.h>`, `<features.h>`.
- Time64 redirect machinery (`__REDIRECT_NTH`, `__USE_TIME64_REDIRECTS`).

**Integration role**
- User-space entry points for SysV message queue syscalls.
- Bridges stable POSIX/XSI interface to evolving 32/64-bit time ABI internals.

**Risks / gotchas**
- Feature macro gates (`__USE_GNU`) affect structure visibility.
- Time64 redirect behavior can change symbol binding across builds.
- `struct msgbuf` uses classic flexible trick (`mtext[1]`), easy to misuse if size math is wrong.

**Study notes**
- Cross-check with `bits/msq.h` for control commands and struct fields.
- Review cancellation semantics when auditing threaded code paths around `msgrcv`/`msgsnd`.

---

### `sources/base-system/glibc/sysvipc/sys/sem.h`

**Purpose**
- Public API header for System V semaphore sets.

**Important symbols / configuration**
- Includes `<sys/ipc.h>` and `<bits/sem.h>` for semaphore ABI/config.
- Defines `struct sembuf` (operation descriptor for `semop`/`semtimedop`).
- Declares:
  - `semctl` (variadic), with optional redirect to `__semctl64`.
  - `semget`, `semop`.
  - GNU extension `semtimedop` under `__USE_GNU`, with optional `__semtimedop64` redirect.
- Uses `<bits/types/struct_timespec.h>` only when GNU extensions enabled.

**Dependencies**
- `<stddef.h>` for `size_t`.
- Feature and time64 macro infrastructure from `<features.h>`.

**Integration role**
- Exposes semaphore control/operation API and ABI-sensitive time handling.
- Connects portable caller interface to architecture/time-width specific glibc internals.

**Risks / gotchas**
- `semctl` variadic fourth argument is command-dependent; easy source of type/ABI bugs.
- `semtimedop` availability depends on GNU feature macros.
- Time64 redirection can alter linked symbol names and compatibility expectations.

**Study notes**
- Pair with `bits/sem.h` for `union semun` expectations/constants (often app-defined in user code on some platforms).
- Validate feature-test macro setup in builds that require `semtimedop`.

---

### `sources/base-system/glibc/sysvipc/sys/shm.h`

**Purpose**
- Public API header for System V shared memory.

**Important symbols / configuration**
- Includes `<sys/ipc.h>` and `<bits/shm.h>` for shared memory ABI (`struct shmid_ds`, flags).
- Includes `<bits/types/time_t.h>` and applies `shmctl` time64 redirection to `__shmctl64` when configured.
- Conditionally defines `pid_t` only when `__USE_XOPEN` is active.
- Declares `shmctl`, `shmget`, `shmat`, `shmdt`.

**Dependencies**
- `<stddef.h>` for `size_t`.
- `<features.h>` for API exposure/redirect macros.

**Integration role**
- User-visible shared-memory interface in SysV IPC family.
- Works with common key/type layer from `sys/ipc.h` and per-arch shm internals from `bits/shm.h`.

**Risks / gotchas**
- `pid_t` exposure differs by feature profile (`__USE_XOPEN`), which can affect strict builds.
- `shmat` returns `void *`; callers must handle failure sentinel and alignment/address policy correctly.
- Time64 redirect behavior may impact ABI expectations in mixed environments.

**Study notes**
- Inspect `bits/shm.h` to map control commands/flags and `shmid_ds` field definitions.
- When reviewing portability, check feature-test macro combinations controlling X/Open/GNU visibility.

