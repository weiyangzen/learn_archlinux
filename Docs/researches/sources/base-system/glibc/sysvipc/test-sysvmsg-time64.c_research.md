# Research: sources/base-system/glibc/sysvipc/test-sysvmsg-time64.c

Source group: `group-003266-816d64ade100`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysvipc/Makefile`
- **Purpose:** Declares the `sysvipc` subdir build inputs for SysV IPC APIs and tests in glibc.
- **Important symbols/config:** `headers`, `routines`, `tests`, `tests-time64`; extra CFLAGS for `msgrcv.c`/`msgsnd.c` (`-fexceptions -fasynchronous-unwind-tables`); `test-sysvsem*` linked with `$(librt)`.
- **Dependencies:** `../Makeconfig`, `../Rules`, libc build system variables (`objpfx`, `librt`).
- **Integration role:** Registers exported headers + routine objects and wires functional/time64 test targets into libc test harness.
- **Risks:** Missing/incorrect routine list causes silent ABI/test gaps; special CFLAGS suggest cancellation/unwind-sensitive paths that can regress if removed.
- **Study notes:** Compare with Linux-specific sysvipc implementations to understand where these generic stubs are overridden.

### FILE: `sources/base-system/glibc/sysvipc/Versions`
- **Purpose:** Symbol version map for SysV IPC exports from libc.
- **Important symbols/config:** `GLIBC_2.0` baseline APIs (`ftok`, msg/sem/shm set), `GLIBC_2.3.3` adds `semtimedop`, `GLIBC_PRIVATE` has `__libc_msgrcv`/`__libc_msgsnd`.
- **Dependencies:** glibc linker version-script mechanism.
- **Integration role:** Enforces ABI stability and private/public symbol split.
- **Risks:** Wrong version node assignment breaks backward compatibility; private symbol exposure mistakes can leak internals.
- **Study notes:** Correlate with actual symbol definitions in arch/sysdeps trees.

### FILE: `sources/base-system/glibc/sysvipc/ftok.c`
- **Purpose:** Implements `ftok` key generation from filesystem metadata + project ID.
- **Important symbols/config:** Uses `struct __stat64_t64`, `__stat64_time64`; key packing: low 16 bits inode, 8 bits dev, 8 bits `proj_id`.
- **Dependencies:** `<sys/ipc.h>`, `<sys/stat.h>`, internal time64 stat ABI.
- **Integration role:** Shared entry point for tests and user code to derive IPC keys.
- **Risks:** Intentional key collisions possible due to truncation; behavior depends on filesystem inode/device characteristics.
- **Study notes:** Time64 stat call indicates Y2038-safe internal plumbing even though `ftok` output is non-time-based.

### FILE: `sources/base-system/glibc/sysvipc/msgctl.c`
- **Purpose:** Generic fallback `msgctl` stub.
- **Important symbols/config:** Always sets `errno=ENOSYS`, returns `-1`; `stub_warning (msgctl)`.
- **Dependencies:** `<sys/msg.h>`, `<errno.h>`, glibc stub macros.
- **Integration role:** Provides linkable symbol where SysV message queues are unsupported.
- **Risks:** If not overridden on supported targets, runtime feature loss; tests must tolerate `ENOSYS`.
- **Study notes:** Check sysdeps overrides for real syscall bridge.

### FILE: `sources/base-system/glibc/sysvipc/msgget.c`
- **Purpose:** Generic fallback `msgget` stub.
- **Important symbols/config:** `errno=ENOSYS`, returns `-1`, `stub_warning`.
- **Dependencies:** `<sys/msg.h>`, errno/stub infra.
- **Integration role:** ABI placeholder for unsupported SysV message queues.
- **Risks:** Same as other stubs; unsupported behavior surfaces at runtime not compile-time.
- **Study notes:** Test suite explicitly treats `ENOSYS` as unsupported path.

### FILE: `sources/base-system/glibc/sysvipc/msgrcv.c`
- **Purpose:** Generic fallback `msgrcv` stub.
- **Important symbols/config:** Returns `ssize_t -1` with `ENOSYS`; `stub_warning`.
- **Dependencies:** `<sys/msg.h>`, errno/stub macros.
- **Integration role:** Placeholder for receive operation in non-support builds.
- **Risks:** Cancellation-related behavior absent in stub; special CFLAGS in Makefile hint real impl has unwind/cancel complexity.
- **Study notes:** Compare to any `__libc_msgrcv` implementation in sysdeps for cancellation points.

### FILE: `sources/base-system/glibc/sysvipc/msgsnd.c`
- **Purpose:** Generic fallback `msgsnd` stub.
- **Important symbols/config:** `ENOSYS`/`-1`, `stub_warning`.
- **Dependencies:** `<sys/msg.h>`, errno/stub infra.
- **Integration role:** Placeholder send operation.
- **Risks:** Same override risk; cancellation/unwind flags imply real path is sensitive.
- **Study notes:** Pair with `Versions` private `__libc_msgsnd` entry when tracing full stack.

### FILE: `sources/base-system/glibc/sysvipc/semctl.c`
- **Purpose:** Generic fallback `semctl` stub (variadic signature retained).
- **Important symbols/config:** Varargs API but ignores args, returns `ENOSYS`.
- **Dependencies:** `<sys/sem.h>`, errno/stub macros.
- **Integration role:** ABI-preserving fallback for semaphore control.
- **Risks:** Varargs misuse not caught here; real implementation differences hidden unless target override is active.
- **Study notes:** Keep in mind `union semun` portability issue is handled in tests, not header here.

### FILE: `sources/base-system/glibc/sysvipc/semget.c`
- **Purpose:** Generic fallback `semget` stub.
- **Important symbols/config:** `ENOSYS`, `-1`, `stub_warning`.
- **Dependencies:** `<sys/sem.h>`, errno.
- **Integration role:** Placeholder for semaphore set creation/open.
- **Risks:** Runtime unsupported path for semaphore-dependent software.
- **Study notes:** Used early in tests to decide unsupported vs functional run.

### FILE: `sources/base-system/glibc/sysvipc/semop.c`
- **Purpose:** Generic fallback `semop` stub.
- **Important symbols/config:** `ENOSYS`, `-1`, `stub_warning`.
- **Dependencies:** `<sys/sem.h>`, errno.
- **Integration role:** Placeholder atomic semaphore operation API.
- **Risks:** No atomic semantics in fallback; caller must handle unsupported errno.
- **Study notes:** Real behavior should include interrupt/restart semantics; absent here.

### FILE: `sources/base-system/glibc/sysvipc/semtimedop.c`
- **Purpose:** Generic fallback timed semaphore op implementation + alias.
- **Important symbols/config:** Internal `__semtimedop`, `weak_alias (__semtimedop, semtimedop)`, always `ENOSYS`.
- **Dependencies:** `<sys/sem.h>`, `<time.h>` via types, weak alias machinery.
- **Integration role:** Exposes both internal/public symbol shape matching `Versions` entry.
- **Risks:** Weak alias can be overridden; incorrect override ordering could affect symbol resolution.
- **Study notes:** Key file for understanding how glibc maps internal names to public API.

### FILE: `sources/base-system/glibc/sysvipc/shmat.c`
- **Purpose:** Generic fallback `shmat` stub.
- **Important symbols/config:** Returns `(void*)-1` with `ENOSYS`; `stub_warning`.
- **Dependencies:** `<sys/shm.h>`, errno.
- **Integration role:** Placeholder shared-memory attach API.
- **Risks:** Sentinel pointer return must be checked correctly by callers/tests.
- **Study notes:** Tests explicitly compare against `(void*)-1`.

### FILE: `sources/base-system/glibc/sysvipc/shmctl.c`
- **Purpose:** Generic fallback `shmctl` stub.
- **Important symbols/config:** `ENOSYS`/`-1`, `stub_warning`.
- **Dependencies:** `<sys/shm.h>`, errno.
- **Integration role:** Placeholder control API for shm segments.
- **Risks:** Missing override breaks cleanup/control operations heavily.
- **Study notes:** Test helpers rely on `IPC_RMID`; unsupported path exits early.

### FILE: `sources/base-system/glibc/sysvipc/shmdt.c`
- **Purpose:** Generic fallback `shmdt` stub.
- **Important symbols/config:** `ENOSYS`/`-1`, `stub_warning`.
- **Dependencies:** `<sys/shm.h>`, errno.
- **Integration role:** Placeholder detach API.
- **Risks:** Resource lifecycle tests fail unless overridden.
- **Study notes:** Paired with attach/readback verification in shm test.

### FILE: `sources/base-system/glibc/sysvipc/shmget.c`
- **Purpose:** Generic fallback `shmget` stub.
- **Important symbols/config:** `ENOSYS`/`-1`, `stub_warning`.
- **Dependencies:** `<sys/shm.h>`, errno.
- **Integration role:** Placeholder segment allocation/open API.
- **Risks:** Many IPC workflows fail at first call if unsupported.
- **Study notes:** Acts as feature probe in tests (`FAIL_UNSUPPORTED` on ENOSYS).

### FILE: `sources/base-system/glibc/sysvipc/test-sysvipc.h`
- **Purpose:** Shared test helper header to compute invalid command values across msg/sem/shm `*ctl` command spaces.
- **Important symbols/config:** `first_common_invalid_cmd`, `first_sem_invalid_cmd`, `first_msg_invalid_cmd`, `first_shm_invalid_cmd`; uses `array_length`; conditional inclusion of `*_STAT_ANY`.
- **Dependencies:** SysV IPC headers and internal `<include/array_length.h>`.
- **Integration role:** Keeps command-validation logic centralized across three test binaries.
- **Risks:** O(n²)-style restart loop is small but non-obvious; assumes command constants are low/contiguous enough for simple increment search.
- **Study notes:** Good pattern for portability against optional kernel/libc command defines.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvmsg-time64.c`
- **Purpose:** Time64 variant test wrapper for SysV message queue tests.
- **Important symbols/config:** Single include of `test-sysvmsg.c`.
- **Dependencies:** Build-system time64 test mode selection.
- **Integration role:** Reuses same logic under alternate ABI/config compile.
- **Risks:** Include-based duplication can hide macro/env differences if not carefully isolated.
- **Study notes:** Check compiler defines for this target to see what “time64” path changes.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvmsg.c`
- **Purpose:** Functional smoke test for message queue syscalls/wrappers.
- **Important symbols/config:** Temp file + `ftok`; `msgget/msgctl/msgsnd/msgrcv`; invalid-cmd check via `first_msg_invalid_cmd`; `IPC_NOWAIT`, `ENOMSG`; message struct with `_GNU_SOURCE`-sensitive type width.
- **Dependencies:** glibc support test libs (`support/check.h`, `temp_file.h`, test driver).
- **Integration role:** Verifies parameter passing and basic queue behavior; marks unsupported on `ENOSYS`.
- **Risks:** Not exhaustive (explicitly stated); only minimal semantic coverage.
- **Study notes:** Useful as syscall ABI sanity check more than stress/concurrency test.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvsem-time64.c`
- **Purpose:** Time64 wrapper for semaphore test.
- **Important symbols/config:** Includes `test-sysvsem.c`.
- **Dependencies:** Build time64 mode.
- **Integration role:** ABI-mode duplication without separate logic.
- **Risks:** Same include-wrapper caveats as other time64 test shims.
- **Study notes:** Verify whether `time_t` size changes exercise `semtimedop` paths.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvsem.c`
- **Purpose:** Functional semaphore API test including timed operations.
- **Important symbols/config:** `semget/semctl/semop/semtimedop`; local `union semun`; invalid-cmd validation; `_GNU_SOURCE` guarded `semtimedop` tests; `support_create_timer` for EINTR/EOVERFLOW case.
- **Dependencies:** SysV sem headers, glibc support timing/signal helpers, `intprops.h` for `TYPE_MAXIMUM(time_t)`.
- **Integration role:** Exercises creation, metadata, basic up/down ops, timeout/interruption behavior; handles `ENOSYS` as unsupported.
- **Risks:** Error-path assertions allow `{EAGAIN,ENOSYS}` in timed test, so partial support may pass broader than strict kernel semantics.
- **Study notes:** Good reference for cross-kernel variability handling in libc tests.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvshm-time64.c`
- **Purpose:** Time64 wrapper for shared memory test.
- **Important symbols/config:** Includes `test-sysvshm.c`.
- **Dependencies:** Build-system time64 variant target.
- **Integration role:** Rebuilds same shared-memory checks under time64 config.
- **Risks:** Wrapper pattern can duplicate bugs across both variants.
- **Study notes:** Since shm API is mostly non-time-based, value is mostly configuration coverage.

### FILE: `sources/base-system/glibc/sysvipc/test-sysvshm.c`
- **Purpose:** Functional shared-memory API test for create/control/attach/detach/data persistence.
- **Important symbols/config:** `sysconf(_SC_PAGESIZE)` sizing; `shmget/shmctl/shmat/shmdt`; invalid-cmd via `first_shm_invalid_cmd`; read-write then `SHM_RDONLY` reattach checks.
- **Dependencies:** SysV shm headers + glibc test support.
- **Integration role:** Confirms basic memory segment lifecycle and visibility of writes across attaches.
- **Risks:** No multi-process contention/permission stress; fixed index writes assume page is large enough (true for normal page sizes).
- **Study notes:** Strong basic semantic check for shm mapping consistency and control metadata.

