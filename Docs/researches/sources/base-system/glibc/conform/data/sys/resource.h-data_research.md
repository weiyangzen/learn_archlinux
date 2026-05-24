# Research: sources/base-system/glibc/conform/data/sys/resource.h-data

Source group: `group-002267-05e01a6cf862`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/conform/data/sys/ipc.h-data`
- **Purpose:** Conformance contract for SysV IPC base header `sys/ipc.h` in non-ISO/POSIX profiles.
- **Key symbols/config:** Requires `struct ipc_perm`, `IPC_*` creation/control constants, `IPC_PRIVATE`, and `ftok`.
- **Dependencies:** `uid_t`, `gid_t`, `mode_t`, `key_t`.
- **Integration role:** Foundational type/constant layer reused by `sys/msg.h`, `sys/sem.h`, `sys/shm.h`.
- **Risks/study notes:** Explicit `xfail[i386-gnu]` for Bug 23082 (`ipc_perm` member type mismatches), so ABI/member typing is arch-sensitive.

## FILE: `sources/base-system/glibc/conform/data/sys/mman.h-data`
- **Purpose:** Conformance surface for memory mapping/locking/sync and POSIX shared memory interfaces.
- **Key symbols/config:** `PROT_*`, `MAP_*`, `MS_*`, `MCL_*`, `MAP_FAILED`; functions like `mmap`, `mprotect`, `msync`, `mlock*`, `shm_open`, `shm_unlink`.
- **Dependencies:** `mode_t`, `size_t`, `off_t`; optional typed-memory struct/APIs.
- **Integration role:** Bridges VM APIs with POSIX shm objects; contains optional typed-memory feature points.
- **Risks/study notes:** Many profile-gated and optional symbols (`optional-*`), so availability varies heavily by standards mode and libc feature support.

## FILE: `sources/base-system/glibc/conform/data/sys/msg.h-data`
- **Purpose:** SysV message queue conformance definitions.
- **Key symbols/config:** `struct msqid_ds`, `msgqnum_t`, `msglen_t`, `MSG_NOERROR`, `msgctl/msgget/msgrcv/msgsnd`.
- **Dependencies:** `struct ipc_perm` from `sys/ipc.h`, plus `pid_t`, `time_t`, `key_t`, `size_t`, `ssize_t`.
- **Integration role:** Message-queue layer built on IPC permission model.
- **Risks/study notes:** `xfail[i386-gnu]` Bug 23083 for `msg_lspid/msg_lrpid` type mismatch; verify field ABI on affected targets.

## FILE: `sources/base-system/glibc/conform/data/sys/resource.h-data`
- **Purpose:** Process priority/resource-limit/resource-usage conformance.
- **Key symbols/config:** `PRIO_*`, `RLIM_*`, `RLIMIT_*`, `RUSAGE_*`, `struct rlimit`, `struct rusage`, getters/setters.
- **Dependencies:** `rlim_t`, `id_t`, `struct timeval` (via allowed `sys/time.h`).
- **Integration role:** Exposes kernel resource accounting/limit control API surface.
- **Risks/study notes:** Strictly profile-gated; `RLIM_SAVED_*` portability can vary across systems/libcs.

## FILE: `sources/base-system/glibc/conform/data/sys/select.h-data`
- **Purpose:** Readiness multiplexing conformance (`select` and profile-gated `pselect`).
- **Key symbols/config:** `fd_set`, `FD_*` macros, `FD_SETSIZE`, `struct timeval`, `struct timespec`, `sigset_t`.
- **Dependencies:** `signal.h`, `sys/time.h`, `time.h`.
- **Integration role:** Core event-wait API boundary between time, signal mask, and fd sets.
- **Risks/study notes:** `xfail[x86_64-x32-linux]` Bug 16437 (`timespec.tv_nsec` type); watch data-model-specific field typing.

## FILE: `sources/base-system/glibc/conform/data/sys/sem.h-data`
- **Purpose:** SysV semaphore conformance contract.
- **Key symbols/config:** `SEM_UNDO`, `GET*/SET*` command constants, `struct semid_ds`, `struct sembuf`, `semctl/semget/semop`.
- **Dependencies:** `struct ipc_perm` via `sys/ipc.h`, plus `pid_t`, `time_t`, `key_t`, `size_t`.
- **Integration role:** Semaphore API in SysV IPC family.
- **Risks/study notes:** Bug 18232 tracked via `xfail-element` (`sem_nsems` type); member-width assumptions are unsafe across ABIs.

## FILE: `sources/base-system/glibc/conform/data/sys/shm.h-data`
- **Purpose:** SysV shared memory conformance definitions.
- **Key symbols/config:** `SHM_RDONLY`, `SHMLBA`, `SHM_RND`, `struct shmid_ds`, `shmat/shmctl/shmdt/shmget`.
- **Dependencies:** `struct ipc_perm` (`sys/ipc.h`), `pid_t`, `time_t`, `key_t`, `size_t`, `shmatt_t`.
- **Integration role:** Shared-memory segment API with permission/accounting metadata.
- **Risks/study notes:** `xfail[i386-gnu]` Bug 23085 for `shm_lpid/shm_cpid` typing; check per-arch struct layout expectations.

## FILE: `sources/base-system/glibc/conform/data/sys/socket.h-data`
- **Purpose:** BSD/POSIX socket API conformance surface.
- **Key symbols/config:** Core structs (`sockaddr`, `sockaddr_storage`, `msghdr`, `cmsghdr`, `linger`), address families, socket types/options, message flags, send/recv/connect APIs.
- **Dependencies:** `socklen_t`, `sa_family_t`, `struct iovec` (`sys/uio.h`), plus profile-gated `size_t/ssize_t`.
- **Integration role:** Central networking ABI layer and ancillary-data contract (`CMSG_*`, `SCM_RIGHTS`).
- **Risks/study notes:** Bug 16919 `xfail` markers on `msghdr/cmsghdr` length fields; these are high-impact ABI/compatibility points.

## FILE: `sources/base-system/glibc/conform/data/sys/stat.h-data`
- **Purpose:** File metadata/type/permission conformance, including modern *at and timespec APIs.
- **Key symbols/config:** `struct stat` members, `S_IF*`, `S_I*`, `S_IS*`, `UTIME_*`, and functions like `stat/fstat/lstat`, `*at`, `*utimens*`.
- **Dependencies:** Many fundamental typedefs (`dev_t`, `ino_t`, `mode_t`, etc.), conditional `timespec`.
- **Integration role:** Filesystem metadata ABI backbone used by broad libc/kernel interfaces.
- **Risks/study notes:** Multiple architecture-specific `xfail` bugs (17786, 23084, 21278, 16437). Also includes POSIX-mode typedef remapping to internal names, which matters for strict-profile builds.

## FILE: `sources/base-system/glibc/conform/data/sys/statvfs.h-data`
- **Purpose:** Filesystem capacity/limit stats conformance (`statvfs` family).
- **Key symbols/config:** `struct statvfs` fields (`f_bsize`, `f_blocks`, etc.), `ST_RDONLY`, `ST_NOSUID`, `statvfs/fstatvfs`.
- **Dependencies:** `fsblkcnt_t`, `fsfilcnt_t`.
- **Integration role:** Standardized FS-level metrics API above kernel fs stat calls.
- **Risks/study notes:** `xfail[i386-gnu]` Bug 23086 (`f_fsid` type mismatch) indicates potential ABI divergence in struct fields.

## FILE: `sources/base-system/glibc/conform/data/sys/time.h-data`
- **Purpose:** Legacy/non-POSIX profile conformance for time-of-day, interval timers, and select coupling.
- **Key symbols/config:** `timeval`, `itimerval`, `ITIMER_*`, `FD_*`, `FD_SETSIZE`, `gettimeofday`, `setitimer`, `utimes`, `select`.
- **Dependencies:** `time_t`, `suseconds_t`, `fd_set`; allows `sys/select.h`.
- **Integration role:** Historic time + fd multiplexing surface when newer POSIX profile exclusions apply.
- **Risks/study notes:** Overlaps with `sys/select.h`; duplicated readiness/time types can drift if not kept synchronized.

## FILE: `sources/base-system/glibc/conform/data/sys/timeb.h-data`
- **Purpose:** Conformance for obsolete `ftime` API and `struct timeb`.
- **Key symbols/config:** `timeb` members (`time`, `millitm`, `timezone`, `dstflag`) and `ftime`.
- **Dependencies:** `time_t`.
- **Integration role:** Legacy compatibility coverage for non-modern profiles.
- **Risks/study notes:** API is historical/obsolete on many platforms; profile guards intentionally narrow its exposure.

## FILE: `sources/base-system/glibc/conform/data/sys/times.h-data`
- **Purpose:** Process times accounting conformance (`times` + `struct tms`).
- **Key symbols/config:** `tms_utime/stime/cutime/cstime`, `clock_t`, `times`.
- **Dependencies:** `clock_t`.
- **Integration role:** CPU accounting interface used by process/runtime tooling.
- **Risks/study notes:** Minimal surface; primary concern is width/range of `clock_t` across ABIs.

## FILE: `sources/base-system/glibc/conform/data/sys/types.h-data`
- **Purpose:** Canonical typedef conformance matrix across standards profiles.
- **Key symbols/config:** Fundamental scalar/system IDs (`dev_t`, `off_t`, `pid_t`, etc.) and many pthread types with fine-grained guards.
- **Dependencies:** Standards profile macros (`POSIX`, `XPG4`, `UNIX98`, `POSIX2008`, `POSIX2024`) drive presence.
- **Integration role:** Shared type bedrock that many other header conformance files assume.
- **Risks/study notes:** Highest coupling file in this group; guard-condition mistakes propagate to many headers/tests.

## FILE: `sources/base-system/glibc/conform/data/sys/uio.h-data`
- **Purpose:** Scatter/gather I/O conformance.
- **Key symbols/config:** `struct iovec`, `readv`, `writev`, allowance for `UIO_MAXIOV`.
- **Dependencies:** `size_t`, `ssize_t`.
- **Integration role:** Reused by socket message APIs (`msghdr.msg_iov`).
- **Risks/study notes:** Small interface, but iov length/count typing is critical for large I/O portability.

## FILE: `sources/base-system/glibc/conform/data/sys/un.h-data`
- **Purpose:** Unix-domain socket address conformance.
- **Key symbols/config:** `struct sockaddr_un` with `sun_family` and `sun_path`.
- **Dependencies:** `sa_family_t`.
- **Integration role:** AF_UNIX addressing specialization layered on socket core types.
- **Risks/study notes:** `sun_path` is an unsized array in spec form; runtime path-length limits are implementation-specific.

## FILE: `sources/base-system/glibc/conform/data/sys/utsname.h-data`
- **Purpose:** System identity query conformance (`uname`).
- **Key symbols/config:** `struct utsname` fields (`sysname`, `nodename`, `release`, `version`, `machine`) and `uname`.
- **Dependencies:** None beyond base types.
- **Integration role:** Stable OS metadata surface for userland introspection.
- **Risks/study notes:** Buffer sizes are intentionally unspecified here; only member presence/shape is asserted.

## FILE: `sources/base-system/glibc/conform/data/sys/wait.h-data`
- **Purpose:** Process wait/status conformance across legacy and POSIX variants.
- **Key symbols/config:** `W*` constants/macros, `wait`, `waitpid`, optional `wait3/waitid`, profile-gated `siginfo_t` and `idtype_t` pieces.
- **Dependencies:** `pid_t`, `uid_t`, optional `struct rusage`/`timeval`, `signal.h`, `sys/resource.h`.
- **Integration role:** Child-process lifecycle/status API boundary.
- **Risks/study notes:** Complex conditional matrix and repeated constants increase drift risk; includes `xfail[sparc64-linux]` Bug 23821 (`si_band` type).

