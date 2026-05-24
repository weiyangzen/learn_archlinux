# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/types/struct_msqid_ds.h

Source group: `group-003191-8c148a178018`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/types/struct_msqid_ds.h`

- **Purpose**
  - SPARC/Linux glibc ABI definition of `struct msqid_ds` (SysV message queue metadata exposed via `<sys/msg.h>`).
  - Enforces include discipline with `_SYS_MSG_H` guard error to prevent direct `<bits/...>` use.

- **Important symbols / configuration**
  - `struct msqid_ds` switches layout on `__USE_TIME64_REDIRECTS`:
    - If set: pulls in `struct_msqid64_ds_helper.h` for time64-compatible shape.
    - Else: explicit legacy layout with `struct ipc_perm`, time fields, queue sizing/count fields, pids, and reserved slots.
  - `__TIMESIZE == 32` path splits each time into `*_high` + `__time_t` low field (ABI bridge for widened time handling on 32-bit time ABIs).

- **Dependencies**
  - `<bits/types/time_t.h>` and transitive types: `ipc_perm`, `msgqnum_t`, `msglen_t`, `__pid_t`, `__syscall_ulong_t`.
  - Kernel/userspace ABI contract for SysV IPC structures on SPARC.

- **Integration role**
  - Consumed by SysV IPC APIs (`msgctl` primarily) through public `<sys/msg.h>`.
  - Maintains binary compatibility across time32/time64 transitions and SPARC-specific kernel struct expectations.

- **Risks**
  - Field order/size changes would be ABI-breaking.
  - Misinterpreting `*_high` companion fields in tooling can yield wrong timestamps on 32-time builds.
  - Reserved fields are forward-compat space; repurposing in user code is unsafe.

- **Study notes**
  - Compare with other arch variants to understand SPARC-specific padding/time packing.
  - Track how `__USE_TIME64_REDIRECTS` is enabled by feature macros/toolchain defaults.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/types/struct_semid_ds.h`

- **Purpose**
  - Defines SPARC glibc ABI for SysV semaphore set metadata `struct semid_ds` via `<sys/sem.h>`.
  - Prevents direct internal-header inclusion using `_SYS_SEM_H` check.

- **Important symbols / configuration**
  - `__USE_TIME64_REDIRECTS` selects helper-based time64 layout (`struct_semid64_ds_helper.h`).
  - Legacy path includes:
    - `sem_perm` permissions.
    - `sem_otime`, `sem_ctime` (with `__sem_*_high` companions when `__TIMESIZE == 32`).
    - `sem_nsems` plus reserved fields (`__glibc_reserved3/4`).

- **Dependencies**
  - Requires types like `ipc_perm`, `__time_t`, `__syscall_ulong_t`.
  - Bound to Linux SysV semaphore kernel ABI for SPARC.

- **Integration role**
  - Data carrier used by semaphore control/introspection syscalls (notably `semctl` with IPC_STAT/IPC_SET paths).
  - Provides stable userspace struct shape across libc/kernel and time ABI modes.

- **Risks**
  - Any divergence from kernel-expected packing breaks syscall data exchange.
  - 32-time path complexity can cause incorrect timestamp handling in debuggers/parsers.
  - Reserved fields must remain untouched by application assumptions.

- **Study notes**
  - Review where glibc maps old/new `semctl` behavior with time64 redirects.
  - Validate alignment/padding assumptions on 32-bit vs 64-bit SPARC targets.

---

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/types/struct_shmid_ds.h`

- **Purpose**
  - SPARC/Linux definition of SysV shared memory descriptor `struct shmid_ds` exposed through `<sys/shm.h>`.
  - Internal-header guard (`_SYS_SHM_H`) preserves public API boundary.

- **Important symbols / configuration**
  - `__USE_TIME64_REDIRECTS` path delegates layout to `struct_shmid64_ds_helper.h`.
  - Non-redirect path includes:
    - `shm_perm` permissions.
    - `shm_atime/dtime/ctime` (with `__shm_*_high` companions when `__TIMESIZE == 32`).
    - Segment size (`shm_segsz`), creator/last-op pids, attach count (`shm_nattch`), reserved fields.

- **Dependencies**
  - Uses `__time_t`, `size_t`, `__pid_t`, `shmatt_t`, `__syscall_ulong_t`, and `ipc_perm`.
  - Mirrors SPARC kernel ABI for shared memory metadata exchange.

- **Integration role**
  - Used by `shmctl` IPC_STAT/IPC_SET flows and related SysV SHM management.
  - Critical ABI layer allowing legacy binaries and time64-capable binaries to coexist.

- **Risks**
  - ABI fragility: reordering/changing types would break compatibility.
  - 32-time split fields increase parsing complexity and potential timestamp bugs.
  - Reserved slots signal future-proofing; external code depending on them is brittle.

- **Study notes**
  - Cross-check with kernel UAPI headers to confirm exact packing rationale.
  - Examine glibc time64 redirection machinery to see when helper structs are selected at compile time.

