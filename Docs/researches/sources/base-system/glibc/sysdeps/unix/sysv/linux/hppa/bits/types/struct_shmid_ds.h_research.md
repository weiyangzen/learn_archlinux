# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/types/struct_shmid_ds.h

Source group: `group-003092-d9dd66dba127`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/types/struct_msqid_ds.h`

- **Purpose**: Defines HPPA/Linux `struct msqid_ds`, the userspace layout for SysV message queue metadata used via `<sys/msg.h>`.
- **Important symbols/config**: `_SYS_MSG_H` include guard enforcement; `__USE_TIME64_REDIRECTS` switches to helper layout; `__TIMESIZE == 32` adds `*_high` fields for split time representation; fields include `msg_perm`, `msg_stime/msg_rtime/msg_ctime`, queue size/count fields, last sender/receiver PIDs, reserved ABI slots.
- **Dependencies**: `bits/types/time_t.h`, `struct ipc_perm`, `msgqnum_t`, `msglen_t`, `__pid_t`, `__syscall_ulong_t`, optional `bits/types/struct_msqid64_ds_helper.h`.
- **Integration role**: Part of glibc arch-specific ABI contract matching kernel IPC structures and glibc time64 transition behavior on HPPA.
- **Risks**: ABI break risk if field order/width changes; 32-bit time split fields are error-prone for interop/serialization; comment for `msg_rtime` says “last msgsnd command” (likely stale wording), which can mislead readers.
- **Study notes**: Compare with other arch variants and the `*_64_ds_helper` to understand time64 redirection strategy and reserved-field forward-compat design.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/types/struct_semid_ds.h`

- **Purpose**: Defines HPPA `struct semid_ds` for SysV semaphore set metadata exposed through `<sys/sem.h>`.
- **Important symbols/config**: `_SYS_SEM_H` enforcement; `__USE_TIME64_REDIRECTS` helper include path; otherwise inline layout with `sem_perm`, split time fields (`__sem_otime_high`/`sem_otime`, `__sem_ctime_high`/`sem_ctime`), `sem_nsems`, and reserved fields.
- **Dependencies**: `struct ipc_perm`, `__time_t`, `__syscall_ulong_t`, optional `bits/types/struct_semid64_ds_helper.h`.
- **Integration role**: Maintains binary-compatible semaphore metadata layout for HPPA, including Y2038-related time handling via redirect helpers.
- **Risks**: Tight ABI coupling to kernel/userspace expectations; split time fields on this arch require careful handling in compat code; reserved fields must remain stable.
- **Study notes**: Sem variant differs from others by always carrying explicit high time words in non-time64-redirect path; verify how `semctl` conversion code maps these fields.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/hppa/bits/types/struct_shmid_ds.h`

- **Purpose**: Defines HPPA/Linux `struct shmid_ds` for SysV shared memory segment metadata via `<sys/shm.h>`.
- **Important symbols/config**: `_SYS_SHM_H` enforcement; `__USE_TIME64_REDIRECTS` helper branch; `__TIMESIZE == 32` split fields (`__shm_*time_high` + `shm_*time`) plus reserved word; common fields `shm_segsz`, creator/last-op PIDs, attach count, extra reserved words.
- **Dependencies**: `struct ipc_perm`, `__time_t`, `size_t`, `__pid_t`, `shmatt_t`, `__syscall_ulong_t`, optional `bits/types/struct_shmid64_ds_helper.h`.
- **Integration role**: Arch-specific IPC ABI surface for shared memory, bridging kernel layout and glibc headers while supporting time64 transition.
- **Risks**: Field packing/order is critical for syscall interoperability; mixed 32-bit time handling and reserved slots increase maintenance complexity across compat paths.
- **Study notes**: Cross-check with `sysv/linux` generic and other arch implementations to see which fields are HPPA-specific versus common IPC ABI patterns.

