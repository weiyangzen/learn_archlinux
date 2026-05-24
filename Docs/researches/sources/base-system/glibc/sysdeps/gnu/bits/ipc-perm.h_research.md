# Research: sources/base-system/glibc/sysdeps/gnu/bits/ipc-perm.h

Source group: `group-002690-44c578a81bc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/gnu/bits/ipc-perm.h`
- **Purpose**: Defines `struct ipc_perm`, the common permission/ownership metadata used by SysV IPC objects (message queues, semaphores, shared memory).
- **Important symbols/config**:
  - Include gate: requires `_SYS_IPC_H` (must come via `<sys/ipc.h>`).
  - Fields: `__key`, `uid`, `gid`, `cuid`, `cgid`, `mode`, `__seq`.
- **Dependencies**: Relies on typedefs like `__key_t`, `__uid_t`, `__gid_t`, `__mode_t` from glibc type headers included upstream.
- **Integration role**: Core ABI struct embedded in IPC descriptor structs (`msqid_ds`, `semid_ds`, `shmid_ds`).
- **Risks**:
  - ABI/layout sensitivity; field order/types must stay stable.
  - Internal names (`__key`, `__seq`) can be confusing vs user-facing docs.
- **Study notes**: Treat as shared foundation for all SysV IPC permission checks and `IPC_SET/IPC_STAT` flows.

### `sources/base-system/glibc/sysdeps/gnu/bits/ipc.h`
- **Purpose**: Defines common SysV IPC constants and includes permission struct.
- **Important symbols/config**:
  - Creation flags: `IPC_CREAT`, `IPC_EXCL`, `IPC_NOWAIT`.
  - Control cmds: `IPC_RMID`, `IPC_SET`, `IPC_STAT`, and GNU-only `IPC_INFO` under `__USE_GNU`.
  - Special key: `IPC_PRIVATE`.
- **Dependencies**:
  - `#include <bits/types.h>` for `__key_t`.
  - `#include <bits/ipc-perm.h>` for `struct ipc_perm`.
- **Integration role**: Shared constant layer used by `msg*`, `sem*`, `shm*` API families.
- **Risks**:
  - Feature-test macro differences (`__USE_GNU`) alter visible API surface.
  - Octal flag values must match kernel ABI expectations.
- **Study notes**: Good anchor file for mapping IPC command namespace across subsystems.

### `sources/base-system/glibc/sysdeps/gnu/bits/msq.h`
- **Purpose**: Message-queue-specific constants/types for `<sys/msg.h>`.
- **Important symbols/config**:
  - Flags: `MSG_NOERROR`, GNU-only `MSG_EXCEPT`.
  - Types: `msgqnum_t`, `msglen_t` (`unsigned short`).
  - Imports `struct msqid_ds` via `<bits/types/struct_msqid_ds.h>`.
  - Misc extensions (`__USE_MISC`): `MSG_STAT`, `MSG_INFO`, `struct msginfo`, and alias `msg_cbytes`.
- **Dependencies**: `bits/types.h`, `bits/ipctypes.h`, and generated/arch-specific `struct_msqid_ds`.
- **Integration role**: Defines userland-visible control plane for `msgget/msgsnd/msgrcv/msgctl`.
- **Risks**:
  - Size-limited typedefs may surprise on large-scale tuning assumptions.
  - Extension commands depend on feature macros and kernel support.
- **Study notes**: Cross-check with kernel msg limits (`msgmax`, `msgmnb`, etc.) when debugging capacity issues.

### `sources/base-system/glibc/sysdeps/gnu/bits/sem.h`
- **Purpose**: Semaphore-specific ABI/constants for `<sys/sem.h>`.
- **Important symbols/config**:
  - `SEM_UNDO` flag for `semop`.
  - `semctl` commands: `GETPID`, `GETVAL`, `GETALL`, `GETNCNT`, `GETZCNT`, `SETVAL`, `SETALL`.
  - Defines `struct semid_ds` including `ipc_perm`, times, pending queues, undo state, and `sem_nsems`.
  - `_SEM_SEMUN_UNDEFINED` signals user must define `union semun`.
  - Misc extensions: `SEM_STAT`, `SEM_INFO`, `struct seminfo`.
- **Dependencies**: `<sys/types.h>` and prior IPC definitions (`struct ipc_perm`).
- **Integration role**: Central header contract for `semget/semop/semctl`.
- **Risks**:
  - `union semun` portability trap; absent by design.
  - Internal pointer fields in `semid_ds` are ABI legacy and not app-meaningful across boundaries.
- **Study notes**: Pay attention to how `semctl` argument typing differs by command; this is a common bug source.

### `sources/base-system/glibc/sysdeps/gnu/bits/shm.h`
- **Purpose**: Shared-memory-specific constants/types and descriptor wiring for `<sys/shm.h>`.
- **Important symbols/config**:
  - Permission bits: `SHM_R`, `SHM_W`.
  - `shmat` flags: `SHM_RDONLY`, `SHM_RND`, `SHM_REMAP`.
  - `shmctl` cmds: `SHM_LOCK`, `SHM_UNLOCK`.
  - `SHMLBA` defined as `__getpagesize()`.
  - Type: `shmatt_t`; includes `struct shmid_ds`.
  - Misc extensions: `SHM_STAT`, `SHM_INFO`, `SHM_DEST`, `SHM_LOCKED`, `struct shminfo`, `struct shm_info`.
- **Dependencies**: `bits/types.h`, `bits/ipctypes.h`, and `struct_shmid_ds` header; uses `__BEGIN_DECLS/__END_DECLS`.
- **Integration role**: Userland ABI constants and structs for `shmget/shmat/shmdt/shmctl`.
- **Risks**:
  - `SHMLBA` tied to page size; assumptions about alignment may fail across environments.
  - Extension flags/commands may vary in behavior with kernel version/config.
- **Study notes**: Distinguish permission bits for creation (`shmget`) from attach-mode flags (`shmat`).

### `sources/base-system/glibc/sysdeps/gnu/bits/utmpx.h`
- **Purpose**: GNU `utmpx` record layout and constants for user accounting/session tracking.
- **Important symbols/config**:
  - Path mappings under `__USE_GNU`: `_PATH_UTMPX`, `_PATH_WTMPX`.
  - Fixed sizes: `__UT_LINESIZE`, `__UT_NAMESIZE`, `__UT_HOSTSIZE`.
  - `struct __exit_status` naming differs by `__USE_GNU`.
  - `struct utmpx` includes process/session identity, terminal/user/host strings, exit status, timestamp, IPv6 address slot, reserved bytes.
  - Time/ABI compat branch: `__WORDSIZE_TIME64_COMPAT32` forces fixed-width session/time fields for 32/64 interoperability.
  - `ut_type` constants: `EMPTY`, `BOOT_TIME`, `LOGIN_PROCESS`, `USER_PROCESS`, etc., with GNU extras `RUN_LVL`, `ACCOUNTING`.
- **Dependencies**: `bits/types.h`, `sys/time.h`, `bits/wordsize.h`, optionally `paths.h`.
- **Integration role**: Defines binary record format consumed by login/session tooling and historical accounting files (`utmp/wtmp`).
- **Risks**:
  - Binary layout compatibility is critical; any mismatch breaks cross-arch/shared-file interoperability.
  - String fields are fixed-size and marked `__attribute_nonstring__`; misuse with C string APIs is risky.
  - `utmp/utmpx` ecosystem is legacy and security-sensitive if trusted blindly.
- **Study notes**: Focus on time64-compat block and fixed-width fields; this is key for mixed 32/64-bit environments.

