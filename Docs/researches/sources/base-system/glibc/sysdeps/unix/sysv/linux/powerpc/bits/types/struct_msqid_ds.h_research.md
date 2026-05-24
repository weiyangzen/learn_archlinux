# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/types/struct_msqid_ds.h

Source group: `group-003142-d9d5e0f88509`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/types/struct_msqid_ds.h`

- **Purpose**: Defines PowerPC/Linux ABI-facing layout of `struct msqid_ds` (SysV message queue metadata) used via `<sys/msg.h>`, not directly.
- **Important symbols/configuration**:
  - Include guard enforcement: errors unless `_SYS_MSG_H` is defined by `<sys/msg.h>`.
  - `__USE_TIME64_REDIRECTS`: switches to helper include `<bits/types/struct_msqid64_ds_helper.h>` for time64 redirection.
  - `__TIMESIZE == 32`: splits each timestamp into high word + `__time_t` low part (`__msg_stime_high`, `msg_stime`, etc.) for 32-bit time handling.
  - Core fields: `msg_perm`, `msg_stime`, `msg_rtime`, `msg_ctime`, `__msg_cbytes`, `msg_qnum`, `msg_qbytes`, `msg_lspid`, `msg_lrpid`, reserved fields.
- **Dependencies**:
  - `<bits/types/time_t.h>`.
  - Types assumed from surrounding headers: `ipc_perm`, `__syscall_ulong_t`, `msgqnum_t`, `msglen_t`, `__pid_t`.
  - Optional helper header for time64 variant.
- **Integration role**:
  - Architecture-specific struct definition that must match Linux kernel/user ABI expectations for SysV IPC syscalls/wrappers.
  - Pulled indirectly through public libc IPC headers to keep user code on stable interfaces.
- **Risks/attention points**:
  - ABI fragility: field order/width changes would break compatibility.
  - 32-bit time split fields are easy to misread; tooling must account for high/low composition.
  - Reserved fields indicate forward-compat ABI padding; repurposing them in user code is unsafe.
- **Study notes**:
  - Compare with non-PowerPC and generic glibc variants to understand arch deltas.
  - Track how `__USE_TIME64_REDIRECTS` is set in build feature macros and how helper structs map to syscall wrappers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/types/struct_semid_ds.h`

- **Purpose**: Defines PowerPC `struct semid_ds` layout for SysV semaphore set metadata, exposed through `<sys/sem.h>`.
- **Important symbols/configuration**:
  - Direct-include protection via `_SYS_SEM_H`.
  - `__USE_TIME64_REDIRECTS`: includes `<bits/types/struct_semid64_ds_helper.h>`.
  - `__TIMESIZE == 32`: uses split timestamp storage (`__sem_otime_high` + `sem_otime`, `__sem_ctime_high` + `sem_ctime`).
  - Key fields: `sem_perm`, `sem_otime`, `sem_ctime`, `sem_nsems`, and reserved slots.
- **Dependencies**:
  - Implicitly relies on libc base typedefs/macros (`__time_t`, `__syscall_ulong_t`, `ipc_perm`) from surrounding include chain.
  - Optional time64 helper header.
- **Integration role**:
  - SysV semaphore control path ABI carrier for `semctl`/related interfaces on PowerPC Linux.
  - Keeps public API stable while toggling internals for time32/time64 compatibility.
- **Risks/attention points**:
  - Timestamp packing differs by `__TIMESIZE`; binary parsers/debuggers must branch correctly.
  - Reserved fields are ABI padding; external assumptions about their semantics can break across libc/kernel revisions.
- **Study notes**:
  - Verify how `sem_nsems` size maps to kernel expectations on 32-bit vs 64-bit PowerPC.
  - Review helper struct to confirm exact time64 field ordering and compatibility strategy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/types/struct_shmid_ds.h`

- **Purpose**: Defines PowerPC/Linux `struct shmid_ds` ABI layout for SysV shared memory segment metadata, via `<sys/shm.h>`.
- **Important symbols/configuration**:
  - Include constraint: requires `_SYS_SHM_H`.
  - `__USE_TIME64_REDIRECTS`: includes `<bits/types/struct_shmid64_ds_helper.h>`.
  - `__TIMESIZE == 32`: split time fields (`__shm_atime_high` + `shm_atime`, etc.) plus an extra reserved word in that branch.
  - Main fields: `shm_perm`, attach/detach/change times, `shm_segsz`, creator/last-op PIDs, `shm_nattch`, reserved fields.
- **Dependencies**:
  - Uses libc/kernel ABI typedefs: `ipc_perm`, `__time_t`, `size_t`, `__pid_t`, `shmatt_t`, `__syscall_ulong_t`.
  - Optional time64 helper include.
- **Integration role**:
  - Core metadata struct for `shmctl` and related SysV SHM operations; must remain layout-compatible with kernel ABI on PowerPC.
  - Encapsulates time-transition compatibility logic while preserving public header contract.
- **Risks/attention points**:
  - Any mismatch in padding/alignment across branches (`__TIMESIZE`, time64 redirect) can cause subtle runtime corruption.
  - Presence of architecture-specific reserved words suggests strict ABI history; avoid assuming cross-arch uniformity.
- **Study notes**:
  - Cross-check this layout against kernel UAPI `shmid_ds` for the target PowerPC ABI variant.
  - Document why 32-bit branch has `__glibc_reserved4` near timestamps (alignment/history clue worth tracing in glibc commits).

