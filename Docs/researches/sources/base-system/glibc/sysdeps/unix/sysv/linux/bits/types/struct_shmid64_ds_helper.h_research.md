# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_shmid64_ds_helper.h

Source group: `group-003085-a1b5327f2c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/__sigset_t.h`
- **Purpose:** Defines internal signal-set storage type `__sigset_t` for Linux/glibc.
- **Important symbols/config:** `_SIGSET_NWORDS` computes array length from fixed 1024 bits and native `unsigned long` size; `__sigset_t` holds `__val[_SIGSET_NWORDS]`.
- **Dependencies:** Relies on `sizeof(unsigned long int)` and ABI assumptions about word width.
- **Integration role:** Base container used behind public `sigset_t` operations (`sigprocmask`, `pthread_sigmask`, etc.).
- **Risks:** ABI/layout sensitive; any change to bit count or element type breaks compatibility and bit semantics across archs.
- **Study notes:** 1024-bit fixed logical size decouples API width from machine word size.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/idtype_t.h`
- **Purpose:** Declares `idtype_t` enum used by `waitid`.
- **Important symbols/config:** `P_ALL`, `P_PID`, `P_PGID`, `P_PIDFD`.
- **Dependencies:** Consumed by wait-family APIs and kernel waitid semantics.
- **Integration role:** Selects child-selection mode in process waiting logic, including modern `P_PIDFD`.
- **Risks:** Enum values are ABI/API contract; reordering/renumbering would break syscall/interface behavior.
- **Study notes:** `P_PIDFD` reflects pidfd integration and race-reduction patterns in process management.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/sigevent_t.h`
- **Purpose:** Defines `sigevent_t` for POSIX async notification (timers, AIO, mq, etc.).
- **Important symbols/config:** `__SIGEV_MAX_SIZE` fixed at 64 bytes; `__SIGEV_PAD_SIZE` varies with `__WORDSIZE`; union contains `_tid` and thread-callback payload; macros `sigev_notify_function`/`sigev_notify_attributes`.
- **Dependencies:** `<bits/wordsize.h>`, `<bits/types.h>`, `__sigval_t`, forward-declared `pthread_attr_t`.
- **Integration role:** Carries notification mode (`sigev_notify`), signal number/value, and optional thread callback metadata.
- **Risks:** Strict size/layout ABI; wrong padding or mismatched thread-attr declaration can corrupt cross-lib/kernel interactions.
- **Study notes:** Structure is intentionally packed for stable user/kernel and libc API expectations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/siginfo_t.h`
- **Purpose:** Defines `siginfo_t`, the rich payload delivered with signals.
- **Important symbols/config:** `__SI_MAX_SIZE` (128 bytes), `__SI_PAD_SIZE`, architecture hooks (`<bits/siginfo-arch.h>`, `__SI_ALIGNMENT`, `__SI_BAND_TYPE`, `__SI_CLOCK_T`, etc.), large union for event-specific payloads (`_kill`, `_timer`, `_rt`, `_sigchld`, `_sigfault`, `_sigpoll`, `_sigsys`).
- **Dependencies:** `<bits/wordsize.h>`, `<bits/types.h>`, `__sigval_t`, arch overrides.
- **Integration role:** Central metadata object for handlers with `SA_SIGINFO`, `sigwaitinfo`, `waitid`-related signaling, fault reporting.
- **Risks:** Highest ABI fragility here: field order, conditional padding, macro aliases (`si_pid`, `si_addr`, etc.) must remain stable; arch-specific overrides can diverge subtly.
- **Study notes:** Read together with `bits/siginfo-arch.h` for per-arch differences and feature toggles like `__SI_HAVE_SIGSYS`.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/stack_t.h`
- **Purpose:** Defines `stack_t` for alternate signal stack management.
- **Important symbols/config:** Fields `ss_sp`, `ss_flags`, `ss_size`.
- **Dependencies:** Pulls `size_t` via `<stddef.h>` with `__need_size_t`.
- **Integration role:** Used by `sigaltstack` and signal-delivery stack switching.
- **Risks:** Minimal logic but ABI-critical field order/types; misdefinition breaks handler stack behavior.
- **Study notes:** Simple public-facing type with stable POSIX shape.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_msqid64_ds.h`
- **Purpose:** Declares internal 64-bit-time SysV message-queue descriptor type.
- **Important symbols/config:** Include guard enforces inclusion via `<sys/msg.h>`; `__TIMESIZE == 64` aliases `__msqid64_ds` to `msqid_ds`, else defines struct using helper include.
- **Dependencies:** `__TIMESIZE`, helper file `struct_msqid64_ds_helper.h`.
- **Integration role:** Supports Y2038-safe time layout while keeping compatibility on 32-bit time ABIs.
- **Risks:** Conditional aliasing can be confusing during porting; wrong include path triggers hard error by design.
- **Study notes:** Pattern repeats across SysV IPC structs (msg/sem/shm).

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_msqid64_ds_helper.h`
- **Purpose:** Shared field list for 64-bit-time message queue descriptor bodies.
- **Important symbols/config:** `msg_perm`, `msg_{s,r,c}time` as `__time64_t`, queue counters/limits, sender/receiver pids, reserved trailing slots.
- **Dependencies:** Requires surrounding struct context and prior type declarations (`ipc_perm`, `msgqnum_t`, `msglen_t`, etc.).
- **Integration role:** Single source of truth for 64-bit-time struct layout used by redirect/compat variants.
- **Risks:** Included textually into structs; even minor edits propagate ABI changes across multiple type definitions.
- **Study notes:** Comment on `msg_rtime` says “last msgsnd command” (likely comment typo); verify against kernel docs if auditing semantics.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_msqid_ds.h`
- **Purpose:** Defines public `struct msqid_ds` with time-size compatibility branches.
- **Important symbols/config:** `__USE_TIME64_REDIRECTS` path includes helper directly; else `__TIMESIZE` branch uses 32-bit time + high-word fields or native 64-bit `__time_t`.
- **Dependencies:** `<bits/types/time_t.h>`, IPC fundamental types.
- **Integration role:** User-visible structure for `msgctl` and SysV message queue state.
- **Risks:** Dual-mode layouts are easy to misuse in mixed-ABI code; reserved fields must remain for binary compatibility.
- **Study notes:** High-word companion fields encode 64-bit times on 32-bit `time_t` configurations.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_semid64_ds.h`
- **Purpose:** Declares internal 64-bit-time semaphore-set descriptor type.
- **Important symbols/config:** `<sys/sem.h>` inclusion enforcement; `__TIMESIZE` alias vs helper-based struct materialization.
- **Dependencies:** `__TIMESIZE`, `struct_semid64_ds_helper.h`.
- **Integration role:** Enables consistent 64-bit timestamp representation for SysV semaphores.
- **Risks:** Same compatibility/aliasing pitfalls as `msqid64` variant.
- **Study notes:** Mirrors the message-queue pattern nearly one-to-one.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_semid64_ds_helper.h`
- **Purpose:** Shared 64-bit-time field block for semaphore descriptors.
- **Important symbols/config:** `sem_perm`, `sem_otime`, `sem_ctime`, `sem_nsems`, reserved fields.
- **Dependencies:** Prior declaration of IPC/time/syscall-width types.
- **Integration role:** Reused in both redirected and internal `__semid64_ds` layouts.
- **Risks:** Textual include means layout drift immediately impacts ABI.
- **Study notes:** `sem_nsems` uses `__syscall_ulong_t`, tying count field width to syscall ABI conventions.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_semid_ds.h`
- **Purpose:** Defines public `struct semid_ds` with 32/64-bit time compatibility handling.
- **Important symbols/config:** `__USE_TIME64_REDIRECTS`; `__TIMESIZE == 32` adds `__sem_*_high` extension fields.
- **Dependencies:** `ipc_perm`, `__time_t`, `__syscall_ulong_t`.
- **Integration role:** Consumed by `semctl` and SysV semaphore administration APIs.
- **Risks:** Consumers must not assume single layout across build modes; reserved fields preserve forward ABI space.
- **Study notes:** Clear example of glibc Y2038 transition strategy in public structs.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_shmid64_ds.h`
- **Purpose:** Declares internal 64-bit-time shared-memory descriptor alias/struct.
- **Important symbols/config:** `<sys/shm.h>` enforcement; `__TIMESIZE` controls alias to `shmid_ds` vs explicit `__shmid64_ds`.
- **Dependencies:** `__TIMESIZE`, helper include.
- **Integration role:** Compatibility layer for shm metadata with 64-bit timestamps.
- **Risks:** Same conditional-type identity issues as other SysV IPC 64-bit wrappers.
- **Study notes:** Part of consistent trio (`msqid`, `semid`, `shmid`) migration model.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_shmid64_ds_helper.h`
- **Purpose:** Shared field definitions for 64-bit-time shared-memory descriptor body.
- **Important symbols/config:** segment size, attach/detach/change times as `__time64_t`, creator/last-op PIDs, attach count, reserved fields.
- **Dependencies:** IPC types (`ipc_perm`, `shmatt_t`, pid/time/syscall types).
- **Integration role:** Canonical 64-bit-time body reused by redirect and compat types.
- **Risks:** Directly impacts ABI footprints across multiple headers when edited.
- **Study notes:** Header comment says “semid_ds” but content is shmid fields; likely copy/paste comment artifact only.

## `sources/base-system/glibc/sysdeps/unix/sysv/linux/bits/types/struct_shmid_ds.h`
- **Purpose:** Defines public shared-memory descriptor `struct shmid_ds`.
- **Important symbols/config:** Redirect branch via `__USE_TIME64_REDIRECTS`; otherwise `__TIMESIZE` switch with optional high-word time fields (`__shm_*_high`).
- **Dependencies:** SysV IPC core types and `size_t`-sized segment field.
- **Integration role:** User-space view for `shmctl` and System V shared memory status/control.
- **Risks:** Layout differences across time modes can break binary interop if headers/libs mismatch; reserved fields should not be repurposed externally.
- **Study notes:** Includes explicit creator/last-op PID and attach-count tracking, matching kernel bookkeeping exposed to userland.

