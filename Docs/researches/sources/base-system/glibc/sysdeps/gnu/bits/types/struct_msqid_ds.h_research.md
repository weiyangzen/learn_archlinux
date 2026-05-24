# Research: sources/base-system/glibc/sysdeps/gnu/bits/types/struct_msqid_ds.h

Source group: `group-002691-2c60a0fc7b88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/gnu/bits/types/struct_msqid_ds.h`

### Purpose
Defines GNU libc’s `struct msqid_ds` layout for System V message queue metadata, exposed via `<sys/msg.h>` (not directly via bits headers). This is the userspace-visible record used with SysV message queue control/status operations.

### Important symbols / configuration
- Include guard policy:
  - Requires `_SYS_MSG_H`; otherwise emits compile-time error.
- Key fields:
  - `struct ipc_perm msg_perm`: IPC permissions/ownership metadata.
  - `struct msg *__msg_first`, `*__msg_last`: queue internals (opaque message links).
  - `__time_t msg_stime`, `msg_rtime`, `msg_ctime`: last send/receive/change times.
  - `struct __wait_queue *__wwait`, `*__rwait`: wait queue internals (commented as unknown).
  - `unsigned short int __msg_cbytes`: current queued bytes.
  - `msgqnum_t msg_qnum`: message count.
  - `msglen_t msg_qbytes`: max allowed queued bytes.
  - `__pid_t msg_lspid`, `msg_lrpid`: last sender/receiver PIDs.

### Dependencies
- Direct: `<bits/types/time_t.h>`.
- Implicit type dependencies from surrounding IPC headers: `ipc_perm`, `msgqnum_t`, `msglen_t`, `__pid_t`, plus opaque kernel-ish structs (`msg`, `__wait_queue`).

### Integration role
- Low-level ABI type definition in glibc sysdeps layer.
- Included transitively by `<sys/msg.h>` and used by SysV IPC APIs (`msgctl` data exchange).

### Risks / caveats
- ABI-sensitive: field order/types must remain exact for compatibility.
- Contains internal-looking pointer fields and legacy-width counters (e.g., `unsigned short __msg_cbytes`) that may constrain scalability/portability.
- `__wwait`/`__rwait` semantics are undocumented here (`/* ??? */`), so avoid relying on internals beyond standardized API behavior.

### Study notes
- Treat as a platform ABI contract, not an application-owned structure to reinterpret.
- Compare with other sysdeps variants (e.g., Linux-specific) to understand portability differences in `msqid_ds` layout.

---

## `sources/base-system/glibc/sysdeps/gnu/bits/types/struct_shmid_ds.h`

### Purpose
Defines GNU libc’s `struct shmid_ds` for System V shared memory segment metadata, exposed via `<sys/shm.h>`.

### Important symbols / configuration
- Include guard policy:
  - Requires `_SYS_SHM_H`; otherwise emits compile-time error.
- Key fields:
  - `struct ipc_perm shm_perm`: permissions/ownership.
  - `size_t shm_segsz`: segment size in bytes.
  - `__time_t shm_atime`, `shm_dtime`, `shm_ctime`: attach/detach/control-change times.
  - `__pid_t shm_cpid`, `shm_lpid`: creator PID / last operator PID.
  - `shmatt_t shm_nattch`: current attach count.
  - GNU-internal/legacy-looking fields:
    - `unsigned short __shm_npages`
    - `unsigned long *__shm_pages`
    - `struct __vm_area_struct *__attaches`

### Dependencies
- Direct: `<bits/types/time_t.h>`.
- Implicit from IPC/shm headers: `ipc_perm`, `shmatt_t`, `__pid_t`, and opaque VM-related structs.

### Integration role
- Core ABI struct for SysV shared memory control/status (`shmctl`) in GNU sysdeps implementation.
- Bridges libc API surface with kernel/shared-memory bookkeeping representation expected on this target.

### Risks / caveats
- ABI-critical struct; changing layout breaks compatibility.
- Includes internal pointer fields (`__shm_pages`, `__attaches`) that are non-portable and should be treated as opaque implementation detail.
- `unsigned short __shm_npages` suggests potential historical size limits; semantics depend on target ABI and kernel interface.

### Study notes
- Use through standard SysV APIs only; do not depend on internal members for app logic.
- For cross-platform analysis, inspect how `shmid_ds` differs across glibc sysdeps targets and kernel ABIs.

