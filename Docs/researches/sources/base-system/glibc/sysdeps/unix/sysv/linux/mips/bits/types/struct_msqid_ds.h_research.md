# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/types/struct_msqid_ds.h

Source group: `group-003116-ef0ef2ee415d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/types/stack_t.h`

- **Purpose**: Defines `stack_t` for MIPS Linux signal alternate stack ABI (used by signal stack APIs).
- **Important symbols/config**:
  - Include guard: `__stack_t_defined`.
  - Pulls `size_t` via `#define __need_size_t` + `<stddef.h>`.
  - `typedef struct { void *ss_sp; size_t ss_size; int ss_flags; } stack_t;`
- **Dependencies**: Relies on `<stddef.h>` for `size_t`; consumed through higher-level signal headers/APIs.
- **Integration role**: Low-level libc ABI type definition that must match kernel/userspace expectations for `sigaltstack`-related interfaces.
- **Risks**:
  - Any field order/type mismatch would break ABI and signal handling behavior.
  - Direct inclusion misuse is not blocked here, so correctness depends on header layering discipline elsewhere.
- **Study notes**: Very minimal file; key takeaway is ABI stability of field layout and types.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/types/struct_msqid_ds.h`

- **Purpose**: Defines MIPS/Linux SysV message queue descriptor `struct msqid_ds`.
- **Important symbols/config**:
  - Enforces include path: errors unless `_SYS_MSG_H` is set (`<sys/msg.h>` route).
  - `#ifdef __USE_TIME64_REDIRECTS` includes `struct_msqid64_ds_helper.h` (time64 view).
  - Otherwise uses inline layout with `__TIMESIZE` and `__MIPSEL__` conditionals.
  - Key fields: `msg_perm`, time fields (`msg_stime/msg_rtime/msg_ctime` + high parts on 32-bit time), queue counters, PIDs, reserved slots.
- **Dependencies**:
  - `<bits/types/time_t.h>`, plus types from SysV IPC context (`ipc_perm`, `msgqnum_t`, `msglen_t`, `__pid_t`, `__syscall_ulong_t`).
- **Integration role**: Core userspace mirror of kernel IPC metadata for `msgctl` and related SysV message queue operations.
- **Risks**:
  - Complex ABI branching (endianness + time size) is error-prone.
  - Split high/low timestamp words on 32-bit time need exact ordering per endianness.
  - Reserved fields suggest forward-compat padding; repurposing them incorrectly would be hazardous.
- **Study notes**: Focus on the time64 redirect path versus legacy layout; understand why MIPS little/big-endian gets different field ordering for compatibility.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/types/struct_semid_ds.h`

- **Purpose**: Defines MIPS SysV semaphore descriptor `struct semid_ds`.
- **Important symbols/config**:
  - Direct include blocked unless `_SYS_SEM_H` (`<sys/sem.h>`).
  - `__USE_TIME64_REDIRECTS` switches to helper-based `semid64` layout.
  - Legacy layout fields: `sem_perm`, `sem_otime`, `sem_ctime`, `sem_nsems`, plus `__sem_*_high` words.
- **Dependencies**: SysV IPC types (`ipc_perm`, `__time_t`, `__syscall_ulong_t`) provided through libc header chain.
- **Integration role**: ABI contract for semaphore control/status operations (`semctl`) and semaphore set metadata.
- **Risks**:
  - Time field/high-word handling must align with kernel ABI on MIPS.
  - Layout changes would break binary compatibility for SysV semaphore consumers.
- **Study notes**: Compared to `msqid_ds`/`shmid_ds`, this struct is simpler but still carries time64 transition complexity.

---

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/mips/bits/types/struct_shmid_ds.h`

- **Purpose**: Defines MIPS/Linux SysV shared memory descriptor `struct shmid_ds`.
- **Important symbols/config**:
  - Direct include blocked unless `_SYS_SHM_H` (`<sys/shm.h>`).
  - `__USE_TIME64_REDIRECTS` delegates to `struct_shmid64_ds_helper.h`.
  - Legacy fields: `shm_perm`, `shm_segsz`, time fields, creator/last-op PIDs, attach count.
  - `__TIMESIZE` governs trailing high-word/reserved fields (`__shm_*_high` on 32-bit time; reserved ulong fields on 64-bit time).
- **Dependencies**: SysV IPC foundational types (`ipc_perm`, `size_t`, `__time_t`, `__pid_t`, `shmatt_t`, `__syscall_ulong_t`) from libc headers.
- **Integration role**: Userspace representation for shared memory control/stat APIs (`shmctl`) and segment metadata exchange with kernel ABI.
- **Risks**:
  - Padding/reserved/high-word fields are ABI-sensitive; compiler packing or manual reinterpretation mistakes can break interoperability.
  - Time transition paths (`__USE_TIME64_REDIRECTS`) must remain consistent across related IPC structs.
- **Study notes**: This file is a strong example of glibc’s dual-layout strategy during time32/time64 compatibility maintenance on architecture-specific ABIs.

