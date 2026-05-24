# Research: sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-sigrtminmax.c

Source group: `group-036967-28b1d6eae344`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-madvise.c`
- **Purpose:** Validates `madvise(..., MADV_DONTNEED)` semantics on Linux for both anonymous and file-backed private mappings, including after `mprotect` permission changes.
- **Important symbols/config:** `test_anonymous()`, `test_file()`, `MADV_DONTNEED`, `MAP_ANONYMOUS|MAP_PRIVATE`, `MAP_PRIVATE`, `PROT_READ/WRITE`, `getpagesize()`.
- **Dependencies:** POSIX VM APIs: `mmap`, `mprotect`, `madvise`, `munmap`; file APIs: `mkstemp`, `unlink`, `write`, `ftruncate`, `close`; `assert`.
- **Integration role:** Regression coverage for guest Linux syscall/memory behavior under QEMU TCG multiarch runs.
- **Risks:** Uses `assert` only (no diagnostics beyond abort); assumes one-page behavior and Linux-specific `MADV_DONTNEED` semantics (zero-fill for anonymous, file content reload for private file mapping).
- **Study notes:** Good minimal repro for “protection changes should not block reclaim/reset semantics.” File test intentionally writes `0`, then expects original file byte (`42`) after `MADV_DONTNEED`.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-shmat-maps.c`
- **Purpose:** Reproduces/guards against a bug where `shmat()` with non-NULL attach address could destabilize `/proc/self/maps` handling.
- **Important symbols/config:** `shmget(IPC_PRIVATE, ...)`, `shmat(..., (void*)0x800000, SHM_RND)`, fallback `shmat(..., NULL, 0)`, full read of `/proc/self/maps`.
- **Dependencies:** SysV SHM (`shmget/shmat/shmdt/shmctl`), file I/O (`open/read/close`), `assert`.
- **Integration role:** TCG Linux-user correctness check around guest memory map bookkeeping exposed via procfs reads.
- **Risks:** Does not validate map contents, only that read completes without failure; random fixed attach address may collide (handled by fallback).
- **Study notes:** The fallback path is key for cross-guest portability; the test is about robustness/crash prevention, not map formatting correctness.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-shmat-null.c`
- **Purpose:** Confirms `shmat(NULL)` attach works and shared-memory content persists across detach/reattach.
- **Important symbols/config:** 1-byte SysV segment, write `*p = 42`, detach via `shmdt`, reattach and verify `42`.
- **Dependencies:** SysV SHM APIs + `assert`.
- **Integration role:** Basic SysV shared-memory semantic check for Linux guest ABI behavior in TCG.
- **Risks:** Tiny segment and single-byte check only; no concurrency or permission-variant coverage.
- **Study notes:** Clean canonical “create → attach → write → detach → reattach → verify → remove” lifecycle test.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-sigrtminmax.c`
- **Purpose:** Verifies delivery/handling of lowest and highest realtime signals (`SIGRTMIN`, `SIGRTMAX`) under QEMU with explicit RT signal mapping.
- **Important symbols/config:** Env vars `QEMU` (required) and `QEMU_RTSIG_MAP` (re-exec trigger), fallback `__SIGRTMIN` define (32), `handle_signal`, `sigaction`, `kill(getpid(), ...)`.
- **Dependencies:** Signal APIs (`sigaction`, `kill`), process re-exec (`execve`), env APIs (`getenv`, `setenv`), libc memory/string.
- **Integration role:** Tests QEMU Linux-user RT signal remapping path and guest/host signal number translation boundaries.
- **Risks:** `malloc((argc + 2) + sizeof(char *))` appears under-allocated for a `char **` array (likely intended `* sizeof(char *)`), so potential memory corruption in the re-exec setup path.
- **Study notes:** Two-phase design is intentional: first run injects `QEMU_RTSIG_MAP`, second run executes actual signal assertions.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/linux-test.c`
- **Purpose:** Large syscall/ABI smoke suite covering files, dirs, stat metadata, fork/wait, timing, sockets, pipes/select, signals/timers, SysV SHM, and optional clone/thread behavior.
- **Important symbols/config:** `chk_error`/`error` helpers; `test_file`, `test_pipe`, `test_fork`, `test_time`, `test_socket`, `test_signal`, `test_shm`, optional `test_clone`; constants `FILE_BUF_SIZE`, `STACK_SIZE`, `WCOUNT_MAX`, `SHM_SIZE`.
- **Dependencies:** Broad Linux/POSIX surface: fs syscalls, networking (`socket/bind/listen/accept/connect`), scheduling/clone, signals (`sigaction`, `setitimer`), SysV SHM, `setjmp/longjmp`.
- **Integration role:** Historical end-to-end regression harness for QEMU linux-user syscall emulation across architectures; catches broad behavioral regressions quickly.
- **Risks:** Some checks are timing-sensitive (`usleep`, interval timers); clone path is explicitly marked “still considered buggy” and gated by CLI arg; uses assert/error exits (first failure aborts suite).
- **Study notes:** `test_signal()` includes important negative checks (`sigaction` on `SIGKILL`/`SIGSTOP` must fail). `test_file()` is the densest syscall-coverage block and useful for tracing filesystem ABI mismatches.

## FILE: `sources/virtualization-containers/qemu/tests/tcg/multiarch/linux/test-vma.c`
- **Purpose:** Stress-tests very large VMA allocation attempts to ensure failure paths in `mmap` are handled cleanly (especially historical OOM-in-syscall scenarios).
- **Important symbols/config:** Bit-shifted lengths from `2^28` up to `2^31` (32-bit) or `2^44` (64-bit), flags `MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE`, `PROT_NONE`.
- **Dependencies:** `mmap`, `munmap`, `MAP_FAILED`; relies on `size_t` width.
- **Integration role:** Memory-management edge-case probe for TCG linux-user host/guest address-space handling.
- **Risks:** No explicit assertion or diagnostic output; pass/fail inferred by non-crash behavior and loop break on `MAP_FAILED`.
- **Study notes:** `MAP_NORESERVE` is deliberate to probe virtual mapping limits rather than immediate physical commitment.

