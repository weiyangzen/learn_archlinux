# Research: sources/base-system/glibc/io/tst-posix_fallocate-common.c

Source group: `group-002351-7e2715d2b374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/io/openat.c`
- Purpose: Generic fallback `openat` implementation.
- Important symbols/config: `__openat`, `__OPEN_NEEDS_MODE`, `AT_FDCWD`, `__fstat64`, `stub_warning`.
- Dependencies: `fcntl.h`, `sys/stat.h`, varargs handling, errno helpers.
- Integration role: Validates obvious caller errors, then returns `ENOSYS`; overridden by sysdeps on supported targets.
- Risks: Non-directory `fd` check may differ from kernel edge behavior; always-fail fallback can surprise if override missing.
- Study notes: Compare with architecture-specific `openat` syscall wrappers.

### `sources/base-system/glibc/io/openat64.c`
- Purpose: Large-file variant fallback for `openat64`.
- Important symbols/config: `__openat64`, `openat64` alias, `__OPEN_NEEDS_MODE`, `stub_warning`.
- Dependencies: Same validation path as `openat.c`.
- Integration role: ABI compatibility symbol when 64-bit off_t interfaces are exposed.
- Risks: `stub_warning (__openat_2)` looks inconsistent (likely intended `__openat64_2`).
- Study notes: Check symbol map and generated warnings for this mismatch.

### `sources/base-system/glibc/io/openat64_2.c`
- Purpose: `_FORTIFY_SOURCE` checked wrapper for `openat64`.
- Important symbols/config: `__openat64_2`, `__OPEN_NEEDS_MODE`, `__fortify_fail`.
- Dependencies: Fortify runtime support and `__openat64`.
- Integration role: Enforces compile/runtime hardening for missing `mode` with `O_CREAT/O_TMPFILE`.
- Risks: Hard abort on misuse (intentional) can break buggy callers.
- Study notes: Pair with fortified header macros that route calls here.

### `sources/base-system/glibc/io/openat_2.c`
- Purpose: `_FORTIFY_SOURCE` checked wrapper for `openat`.
- Important symbols/config: `__openat_2`, `__fortify_fail`.
- Dependencies: `__openat` fallback/real implementation.
- Integration role: Safety gate for variadic misuse.
- Risks: Same fail-fast behavior as `openat64_2`.
- Study notes: Compare diagnostics string parity with open/open64 fortify wrappers.

### `sources/base-system/glibc/io/pipe.c`
- Purpose: Generic `pipe` stub.
- Important symbols/config: `__pipe`, weak alias `pipe`, `stub_warning`.
- Dependencies: errno and unistd.
- Integration role: Placeholder if platform has no backend.
- Risks: Only NULL-check + `ENOSYS`; no descriptor creation.
- Study notes: Check sysdeps overrides for real `pipe` syscall entry.

### `sources/base-system/glibc/io/pipe2.c`
- Purpose: Generic `pipe2` stub with flags parameter.
- Important symbols/config: `__pipe2`, weak alias `pipe2`.
- Dependencies: unistd/errno.
- Integration role: ABI symbol exposure for kernels/platforms lacking support.
- Risks: Ignores `flags` semantics entirely in fallback.
- Study notes: Real implementation should validate unsupported flag bits.

### `sources/base-system/glibc/io/poll.c`
- Purpose: Stub `poll`.
- Important symbols/config: `__poll`, weak alias `poll`, `stub_warning`.
- Dependencies: `<sys/poll.h>`.
- Integration role: Cancellation-point target for `ppoll` wrapper even in fallback builds.
- Risks: All callers fail with `ENOSYS`.
- Study notes: Verify that real `ppoll` behavior depends on overriding `__poll`.

### `sources/base-system/glibc/io/poll.h`
- Purpose: Local thin forwarding header.
- Important symbols/config: includes `<sys/poll.h>` only.
- Dependencies: system poll declarations.
- Integration role: Internal include normalization.
- Risks: Minimal; mostly build-organization artifact.
- Study notes: Search where internal source includes `"poll.h"` vs system header.

### `sources/base-system/glibc/io/posix_fadvise.c`
- Purpose: Stub `posix_fadvise`.
- Important symbols/config: returns error code directly (`ENOSYS`) per POSIX style.
- Dependencies: `<fcntl.h>`.
- Integration role: Keeps API available even without kernel support.
- Risks: Different convention (return code, not `-1`/`errno`) easy to misuse.
- Study notes: Confirm callers test return value, not `errno`.

### `sources/base-system/glibc/io/posix_fadvise64.c`
- Purpose: 64-bit offset variant stub.
- Important symbols/config: `posix_fadvise64`, `__off64_t`.
- Dependencies: same as above.
- Integration role: LFS ABI surface.
- Risks: Same return-convention pitfall.
- Study notes: Compare with `posix_fallocate64` behavior.

### `sources/base-system/glibc/io/posix_fallocate.c`
- Purpose: Stub `posix_fallocate`.
- Important symbols/config: returns `ENOSYS` directly.
- Dependencies: `<fcntl.h>`.
- Integration role: API placeholder.
- Risks: Programs expecting storage reservation will silently get nonzero error code.
- Study notes: Track tests using `FAIL_UNSUPPORTED` paths.

### `sources/base-system/glibc/io/posix_fallocate64.c`
- Purpose: 64-bit variant stub for `posix_fallocate64`.
- Important symbols/config: `__off64_t` interface.
- Dependencies: same base headers.
- Integration role: LFS compatibility.
- Risks: No fallback emulation; always unsupported.
- Study notes: Confirm feature-test macros controlling exposure.

### `sources/base-system/glibc/io/ppoll.c`
- Purpose: Userspace `ppoll` emulation via `poll` + `sigprocmask`.
- Important symbols/config: timeout conversion with overflow handling; `valid_nanoseconds`.
- Dependencies: `__poll`, `__sigprocmask`, signal/time headers.
- Integration role: Provides `ppoll` even where dedicated syscall absent.
- Risks: Mask switch + poll is not atomic (documented race); inherits `__poll` stub failure if not overridden.
- Study notes: Compare with sysdeps implementations that use true kernel `ppoll`.

### `sources/base-system/glibc/io/pwd.c`
- Purpose: Small helper executable printing CWD for debugging.
- Important symbols/config: `mtrace`, `getcwd(NULL,0)`.
- Dependencies: malloc tracing and stdio.
- Integration role: Diagnostic utility, not libc core API.
- Risks: Behavior depends on `getcwd` implementation availability.
- Study notes: Useful sanity binary when debugging memory/getcwd issues.

### `sources/base-system/glibc/io/read.c`
- Purpose: Generic `read` stub with basic argument checks.
- Important symbols/config: `__libc_read`, aliases `__read`/`read`, hidden defs.
- Dependencies: errno/unistd.
- Integration role: Central symbol plumbing; overridden in sysdeps.
- Risks: Null buffer rejected even for zero length avoided via early `nbytes==0` return.
- Study notes: Check cancellation/restart semantics in real implementations.

### `sources/base-system/glibc/io/readlink.c`
- Purpose: Stub `readlink`.
- Important symbols/config: `__readlink`, weak alias.
- Dependencies: unistd/errno.
- Integration role: Symbol fallback only.
- Risks: No prevalidation; always `ENOSYS`.
- Study notes: Contrast with `readlinkat` which does some validation.

### `sources/base-system/glibc/io/readlinkat.c`
- Purpose: Stub `readlinkat` with light input validation.
- Important symbols/config: checks `path==NULL`, invalid relative `fd`.
- Dependencies: `AT_FDCWD`/fcntl.
- Integration role: `*at` API exposure in generic layer.
- Risks: Condition `fd != AT_FDCWD && fd < 0 && *path != '/'` intentionally narrow; still always `ENOSYS` after checks.
- Study notes: Validate this matches POSIX EBADF rules for absolute paths.

### `sources/base-system/glibc/io/rmdir.c`
- Purpose: Stub `rmdir`.
- Important symbols/config: `__rmdir`, weak alias, NULL path check.
- Dependencies: unistd/errno.
- Integration role: Placeholder.
- Risks: Only `EINVAL`/`ENOSYS` path.
- Study notes: Real behavior lives in sysdeps syscall wrappers.

### `sources/base-system/glibc/io/same-inode.h`
- Purpose: Portable inode identity helpers.
- Important symbols/config: `PSAME_INODE`, `SAME_INODE`, inline `psame_inode`.
- Dependencies: platform macros (`_WIN32`, VMS), `S_TYPEISSHM`, `struct stat`.
- Integration role: Shared utility used in file identity/changedetection logic.
- Risks: Platform-specific macro branches are subtle; false negatives for unsupported inode metadata are intentional.
- Study notes: Understand difference between macro compare and guarded `psame_inode` function.

### `sources/base-system/glibc/io/sendfile.c`
- Purpose: Stub `sendfile`.
- Important symbols/config: POSIX-like signature with `off_t *offset`.
- Dependencies: `<sys/sendfile.h>`.
- Integration role: ABI presence.
- Risks: Always `ENOSYS`; callers need fallback copy loops.
- Study notes: Check higher-level code paths for transparent fallback.

### `sources/base-system/glibc/io/sendfile64.c`
- Purpose: Stub `sendfile64`.
- Important symbols/config: `off64_t *offset`.
- Dependencies: sendfile headers.
- Integration role: LFS variant.
- Risks: same unsupported behavior.
- Study notes: Verify symbol aliases vs `_FILE_OFFSET_BITS` redirects.

### `sources/base-system/glibc/io/stat.c`
- Purpose: `stat` wrapper implemented via `__fstatat`.
- Important symbols/config: `__stat`, `AT_FDCWD`, weak alias `stat`.
- Dependencies: `<sys/stat.h>`.
- Integration role: Canonical path-based stat funnels into at-style backend.
- Risks: Depends entirely on `__fstatat` correctness.
- Study notes: Pattern mirrors other wrappers (`lstat`, `fstatat` family).

### `sources/base-system/glibc/io/stat64.c`
- Purpose: `stat64` wrapper via `__fstatat64`.
- Important symbols/config: `hidden_def (__stat64)`, weak alias `stat64`.
- Dependencies: stat64 ABI.
- Integration role: LFS compatibility wrapper.
- Risks: Legacy symbol availability varies by configuration.
- Study notes: Observe interaction with `_FILE_OFFSET_BITS=64` tests.

### `sources/base-system/glibc/io/statfs.c`
- Purpose: Stub `statfs`.
- Important symbols/config: `__statfs`, hidden def + weak alias.
- Dependencies: `<sys/statfs.h>`.
- Integration role: API placeholder.
- Risks: Always `ENOSYS`.
- Study notes: `statvfs` tests compare this with `statvfs`.

### `sources/base-system/glibc/io/statfs64.c`
- Purpose: Stub `statfs64`.
- Important symbols/config: `__statfs64`, weak alias `statfs64`.
- Dependencies: statfs64 struct type.
- Integration role: LFS export.
- Risks: unsupported path only.
- Study notes: Check where `statfs64` is still consumed in tree.

### `sources/base-system/glibc/io/statvfs.c`
- Purpose: Stub `statvfs`.
- Important symbols/config: `__statvfs`, weak alias, hidden weak.
- Dependencies: `<sys/statvfs.h>`.
- Integration role: POSIX filesystem stats API surface.
- Risks: always `ENOSYS`.
- Study notes: Compare test expectations with fallback behavior.

### `sources/base-system/glibc/io/statvfs64.c`
- Purpose: Stub `statvfs64`.
- Important symbols/config: `__statvfs64`, weak alias.
- Dependencies: statvfs64 definition.
- Integration role: LFS variant.
- Risks: always unsupported.
- Study notes: Usually superseded by redirected `statvfs` on modern ABIs.

### `sources/base-system/glibc/io/statx.c`
- Purpose: Exposes `statx` using generic helper.
- Important symbols/config: includes `"statx_generic.c"` and calls `statx_generic`.
- Dependencies: `struct statx`, `fstatat64` via helper.
- Integration role: fallback statx implementation when kernel/sysdeps path absent.
- Risks: Only approximates kernel statx semantics.
- Study notes: Companion tests explicitly validate fallback differences.

### `sources/base-system/glibc/io/statx_generic.c`
- Purpose: Emulates `statx` using `__fstatat64`.
- Important symbols/config: flag filtering, `STATX_BASIC_STATS`, timestamp conversion, device major/minor extraction.
- Dependencies: `<bits/types/struct_statx.h>`, `major/minor`, `memcpy`.
- Integration role: core compatibility layer for statx API.
- Risks: Unsupported sync flags return `EINVAL`; metadata may be over-reported vs real fs capabilities.
- Study notes: Key file for understanding glibc statx behavior on old kernels.

### `sources/base-system/glibc/io/symlink.c`
- Purpose: Stub `symlink`.
- Important symbols/config: `__symlink`, NULL arg checks.
- Dependencies: unistd/errno.
- Integration role: placeholder symbol.
- Risks: always `ENOSYS`.
- Study notes: Used by tests expecting `ENOSYS` skip paths on unsupported targets.

### `sources/base-system/glibc/io/symlinkat.c`
- Purpose: Stub `symlinkat` with input checks.
- Important symbols/config: validates args and relative invalid `fd`.
- Dependencies: `AT_FDCWD`.
- Integration role: `*at` API export.
- Risks: returns `EBADF` only for specific relative cases; then `ENOSYS`.
- Study notes: Compare with `openat`/`readlinkat` validation style.

### `sources/base-system/glibc/io/test-lfs.c`
- Purpose: Functional LFS test around 2 GiB boundary.
- Important symbols/config: `TWO_GB`, `lseek64`, `stat64`, `openat64`, `fseeko64/ftello64`.
- Dependencies: glibc test skeleton + support helpers.
- Integration role: Ensures large-file interfaces and overflow behavior are coherent.
- Risks: Environment sensitive (disk space, sparse-file support, rlimits).
- Study notes: Good reference for expected EOVERFLOW semantics of non-LFS APIs.

### `sources/base-system/glibc/io/test-stat.c`
- Purpose: ABI-layout consistency checks between `stat` and `stat64` under `_FILE_OFFSET_BITS=64`.
- Important symbols/config: `assert`, many `offsetof` comparisons.
- Dependencies: test skeleton.
- Integration role: catches struct layout regressions.
- Risks: architecture-specific optional fields intentionally skipped.
- Study notes: Pure compile/runtime ABI sanity, no filesystem dependency.

### `sources/base-system/glibc/io/test-stat2.c`
- Purpose: Runtime field-by-field comparison of `stat` vs `stat64`.
- Important symbols/config: macro `TEST(name)` prints and aggregates mismatches.
- Dependencies: command-line paths; stdio.
- Integration role: diagnostic tool for compatibility.
- Risks: tolerates `EOVERFLOW`/`ENOSYS` in some paths; partial signal only.
- Study notes: Useful manual triage utility more than strict harness test.

### `sources/base-system/glibc/io/test-utime.c`
- Purpose: Standalone utime behavior test including `NULL` times case.
- Important symbols/config: race window handling via `time()` before/after and sleeps.
- Dependencies: mkstemp/stat/utime/time APIs.
- Integration role: validates timestamp-setting semantics.
- Risks: time-source precision differences; uses sleeps to mitigate.
- Study notes: Older-style manual test, not support framework.

### `sources/base-system/glibc/io/tst-close_range.c`
- Purpose: Comprehensive `close_range` tests (normal, clone/shared table, unshare, CLOEXEC).
- Important symbols/config: `CLOSE_RANGE_UNSHARE`, `CLOSE_RANGE_CLOEXEC`, `CLONE_FILES`.
- Dependencies: glibc support framework (`support_descriptors`, clone helpers).
- Integration role: regression coverage for fd-range closing semantics.
- Risks: Linux/feature-flag conditional behavior; `/proc` assumptions in descriptor checks.
- Study notes: Good map of expected close semantics including holes and flags.

### `sources/base-system/glibc/io/tst-closefrom.c`
- Purpose: Smoke and edge-case tests for `closefrom`.
- Important symbols/config: RLIMIT_NOFILE exhaustion path.
- Dependencies: support descriptor helpers, open/fcntl.
- Integration role: verifies mass-close behavior and EMFILE conditions.
- Risks: Relies on predictable descriptor numbering ranges.
- Study notes: Complements `close_range` coverage for libc-provided interface.

### `sources/base-system/glibc/io/tst-copy_file_range.c`
- Purpose: Behavioral tests for `copy_file_range` offsets/sizes/short copies.
- Important symbols/config: pointer-vs-current-offset matrix (`do_inoff`,`do_outoff`), `typical_sizes`.
- Dependencies: temp files, support wrappers, `pread64`.
- Integration role: validates kernel/libc semantics around offsets and sparse behavior.
- Risks: filesystem-specific behavior could affect corner cases.
- Study notes: Excellent reference for expected offset side effects.

### `sources/base-system/glibc/io/tst-faccessat-setuid.c`
- Purpose: Permission matrix test for `faccessat` with real/effective UID/GID permutations.
- Important symbols/config: `AT_EACCESS`, subprocess isolation after `setreuid/setregid`.
- Dependencies: root privileges, passwd database diversity.
- Integration role: verifies access-check identity semantics.
- Risks: requires root and at least 3 non-root uid/gid combos.
- Study notes: Strong coverage for subtle credential handling.

### `sources/base-system/glibc/io/tst-faccessat.c`
- Purpose: Basic `faccessat` functional/error-path tests.
- Important symbols/config: ENOTDIR/EBADF checks, `AT_EACCESS`.
- Dependencies: temp dir and *at syscalls.
- Integration role: baseline behavior regression test.
- Risks: root euid changes write-access expectations.
- Study notes: Pattern reused by many *at tests in this directory.

### `sources/base-system/glibc/io/tst-fchmod-errors.c`
- Purpose: Focused error-code testing for `fchmod`.
- Important symbols/config: EPERM for `/dev/null` non-root, EBADF cases.
- Dependencies: uid context and `/dev/null` semantics.
- Integration role: validates errno contracts.
- Risks: privileged execution skips one branch.
- Study notes: Short targeted conformance test.

### `sources/base-system/glibc/io/tst-fchmod-fuse.c`
- Purpose: FUSE protocol-level test ensuring `fchmod` issues correct `SETATTR`.
- Important symbols/config: atomic `expected_mode`, checks ignored extra type bits.
- Dependencies: support FUSE harness.
- Integration role: validates libc/kernel translation and POSIX mode masking.
- Risks: requires functioning FUSE test environment.
- Study notes: High-value for protocol correctness, not just syscall return code.

### `sources/base-system/glibc/io/tst-fchmodat.c`
- Purpose: Legacy-style functional test for `fchmodat`.
- Important symbols/config: ENOTDIR/EBADF checks, mode transition validation.
- Dependencies: test-skeleton, *at syscalls.
- Integration role: regression for relative-dirfd semantics.
- Risks: manual output/error style less structured than new support tests.
- Study notes: Similar structure to `tst-fchownat`, `tst-fstatat`, etc.

### `sources/base-system/glibc/io/tst-fchownat.c`
- Purpose: Functional tests for `fchownat`.
- Important symbols/config: root requirement logic via `_PC_CHOWN_RESTRICTED`.
- Dependencies: privilege model and filesystem chown behavior.
- Integration role: validates ownership changes through dirfd-based API.
- Risks: privilege/environment dependent; may auto-skip.
- Study notes: Parallel to `tst-fchmodat` scaffolding.

### `sources/base-system/glibc/io/tst-fcntl-lock-lfs.c`
- Purpose: LFS-mode instantiation of lock tests.
- Important symbols/config: `_FILE_OFFSET_BITS 64`; includes `tst-fcntl-lock.c`.
- Dependencies: preprocessor redirection.
- Integration role: ensures same logic under 64-bit off_t compilation.
- Risks: none beyond included test behavior.
- Study notes: Wrapper-only file.

### `sources/base-system/glibc/io/tst-fcntl-lock.c`
- Purpose: Adapts lockf semantics onto `fcntl`/`fcntl64` then reuses shared lockf test body.
- Important symbols/config: `fcntl_lockf`, `fcntl64_lockf`, includes `tst-lockf.c`.
- Dependencies: fcntl lock commands and `flock{,64}`.
- Integration role: cross-validates `lockf` API semantics with underlying fcntl locking.
- Risks: subtle differences in EACCES/EAGAIN expectations across kernels.
- Study notes: Useful bridge showing exact lockf-to-fcntl mapping logic.

### `sources/base-system/glibc/io/tst-fcntl-time64.c`
- Purpose: Time64 build variant wrapper for `tst-fcntl.c`.
- Important symbols/config: direct include.
- Dependencies: compile-time environment.
- Integration role: duplicate coverage under time64 ABI.
- Risks: none standalone.
- Study notes: Wrapper-only.

### `sources/base-system/glibc/io/tst-fcntl.c`
- Purpose: General `fcntl` behavior test (flags, CLOEXEC, dup semantics).
- Important symbols/config: `F_GETFL/F_SETFL`, `F_GETFD/F_SETFD`, `F_DUPFD`.
- Dependencies: temp file setup via test skeleton.
- Integration role: core API regression coverage.
- Risks: assumes `/dev/null` availability for free-fd baseline.
- Study notes: Confirms access mode immutability with `F_SETFL`.

### `sources/base-system/glibc/io/tst-file_change_detection.c`
- Purpose: Tests internal file-change fingerprinting utility.
- Important symbols/config: `__file_change_detection_for_path/fp`, `__file_is_unchanged`.
- Dependencies: support temp/file helpers, symlink/fifo creation.
- Integration role: validates glibc internal mechanism for “has file changed?” checks.
- Risks: timestamp granularity can cause loop waiting for detectable change.
- Study notes: Demonstrates design choice: missing/dangling/loop treated as “empty”.

### `sources/base-system/glibc/io/tst-fstatat.c`
- Purpose: Functional and errno tests for `fstatat64`.
- Important symbols/config: ENOTDIR/ENOENT/EBADF checks.
- Dependencies: *at syscalls and temp directory.
- Integration role: regression for dirfd-relative stat behavior.
- Risks: legacy/manual harness style.
- Study notes: Mirrors patterns in other *at API tests.

### `sources/base-system/glibc/io/tst-fts-bz22944.c`
- Purpose: Regression test for long-path handling in `fts` (BZ 22944).
- Important symbols/config: very long component name, depth 150.
- Dependencies: filesystem path-length capability.
- Integration role: verifies dynamic buffer growth/no failure.
- Risks: skips on FS `ENAMETOOLONG`; cleanup depends on chdir state.
- Study notes: Focused on traversal stability under deep long paths.

### `sources/base-system/glibc/io/tst-fts-lfs.c`
- Purpose: LFS wrapper for `tst-fts.c`.
- Important symbols/config: `_FILE_OFFSET_BITS 64`.
- Dependencies: included base test.
- Integration role: ABI-mode duplication.
- Risks: wrapper-only.
- Study notes: none beyond included test.

### `sources/base-system/glibc/io/tst-fts-newflags.c`
- Purpose: Tests gnulib-imported/new `fts` flags.
- Important symbols/config: `FTS_TIGHT_CYCLE_CHECK`, `FTS_CWDFD`, `FTS_DEFER_STAT`, `FTS_MOUNT`, `FTS_VERBATIM`.
- Dependencies: temp tree, `/proc` for mount test.
- Integration role: verifies extended traversal options and internal-flag rejection.
- Risks: `FTS_MOUNT` assumes `/proc` is different mount.
- Study notes: Good behavioral spec for newly adopted flag semantics.

### `sources/base-system/glibc/io/tst-fts-time64-y2038.c`
- Purpose: Enables Y2038-specific variant of `tst-fts.c`.
- Important symbols/config: `TST_FTS_Y2038`.
- Dependencies: included base test sets directory times past 2038.
- Integration role: regression for time64-sensitive changedir logic.
- Risks: depends on filesystem time range support.
- Study notes: wrapper-only trigger file.

### `sources/base-system/glibc/io/tst-fts-time64.c`
- Purpose: time64 build inclusion wrapper for `tst-fts.c`.
- Important symbols/config: plain include.
- Dependencies: compile config.
- Integration role: duplicate coverage in time64 mode.
- Risks: wrapper-only.
- Study notes: none.

### `sources/base-system/glibc/io/tst-fts.c`
- Purpose: Core functional `fts` traversal test with ordering and counts.
- Important symbols/config: custom comparator by name length; `children()` usage.
- Dependencies: temporary tree creation, `fts_open/read/children/close`.
- Integration role: baseline regression for traversal events (`FTS_D`, `FTS_DP`, etc.).
- Risks: strict expected file/dir counts; relies on deterministic setup.
- Study notes: demonstrates logical vs physical mode switch for Y2038 bug path.

### `sources/base-system/glibc/io/tst-ftw-bz26353.c`
- Purpose: Regression for stack overflow with huge `ftw` `nopenfd`.
- Important symbols/config: sets stack rlimit, subprocess execution.
- Dependencies: `ftw`, rlimit, support capture.
- Integration role: ensures large `nopenfd` no longer causes stack blowup.
- Risks: system rlimit behavior may vary.
- Study notes: tests robustness to pathological parameter values.

### `sources/base-system/glibc/io/tst-ftw-bz28126.c`
- Purpose: Regression for `ftw` path-buffer reallocation on long nested paths.
- Important symbols/config: near-`NAME_MAX` folder names, nested tree.
- Dependencies: filesystem path length support.
- Integration role: verifies internal buffer growth.
- Risks: may skip on filesystems with smaller effective limits.
- Study notes: similar intent to long-path `fts` tests.

### `sources/base-system/glibc/io/tst-ftw-lnk.c`
- Purpose: Tests `nftw` symlink reporting in physical vs logical modes (BZ 23501).
- Important symbols/config: callbacks validate `FTW_SL`/`FTW_SLN` and stat consistency.
- Dependencies: filesystem symlink operations.
- Integration role: ensures link handling and stat source correctness.
- Risks: relies on working directory setup under build tree.
- Study notes: includes rich debug output for mismatch triage.

### `sources/base-system/glibc/io/tst-futimens-time64.c`
- Purpose: time64 wrapper for `tst-futimens.c`.
- Important symbols/config: include-only.
- Dependencies: base test.
- Integration role: ABI-mode coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-futimens.c`
- Purpose: Validates `futimens` timestamp updates via `statx`.
- Important symbols/config: `TEST_CALL` macro feeding common skeleton.
- Dependencies: `tst-utimensat-skeleton.c`.
- Integration role: per-API adapter into shared timestamp test matrix.
- Risks: relies on filesystem time64 support checks in skeleton.
- Study notes: model for futimes/lutimes/utime wrappers.

### `sources/base-system/glibc/io/tst-futimes-time64.c`
- Purpose: time64 wrapper for `tst-futimes.c`.
- Important symbols/config: include-only.
- Dependencies: base file.
- Integration role: duplicate ABI coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-futimes.c`
- Purpose: Tests `futimes` timestamp behavior.
- Important symbols/config: timeval-based adapter to shared skeleton.
- Dependencies: `statx` checks.
- Integration role: validates seconds-level correctness.
- Risks: microseconds not deeply validated here.
- Study notes: complements `futimens` nanos API test.

### `sources/base-system/glibc/io/tst-futimesat-time64.c`
- Purpose: time64 wrapper for `tst-futimesat.c`.
- Important symbols/config: includes `io/tst-futimesat.c`.
- Dependencies: base test.
- Integration role: time64 mode coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-futimesat.c`
- Purpose: Basic `futimesat` functional test.
- Important symbols/config: dirfd temp setup; `statx` before/after mtime check.
- Dependencies: *at syscalls, timeval API.
- Integration role: regression for legacy `futimesat`.
- Risks: only coarse checks, limited error-path coverage.
- Study notes: older test style with explicit temp-dir mechanics.

### `sources/base-system/glibc/io/tst-getcwd-abspath.c`
- Purpose: Regression for BZ 22679 (`getcwd`/`realpath` must not return non-absolute path).
- Important symbols/config: chroot into directory without cwd ancestry; expect `ENOENT`.
- Dependencies: root/chroot capability, subprocess isolation.
- Integration role: security/correctness edge-case coverage.
- Risks: privilege/environment dependent.
- Study notes: verifies failure semantics, not successful-path formatting.

### `sources/base-system/glibc/io/tst-getcwd.c`
- Purpose: Stress/behavior test for `getcwd` buffer sizing semantics.
- Important symbols/config: checks exact-size failures, memory overwrite guards, `getcwd(NULL,size)`.
- Dependencies: libc-diag pragmas to suppress nonnull warnings.
- Integration role: catches incorrect success-on-small-buffer bugs.
- Risks: fixed 4096 stack path cap can skip very deep cwd contexts.
- Study notes: strong low-level API contract checks.

### `sources/base-system/glibc/io/tst-lchmod-time64.c`
- Purpose: time64-enabled wrapper for `tst-lchmod.c`.
- Important symbols/config: `CHECK_TIME64`.
- Dependencies: included base test.
- Integration role: extends lchmod/fchmodat symlink tests to 64-bit timestamp-sensitive setups.
- Risks: none standalone.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-lchmod.c`
- Purpose: Extensive tests for `lchmod`/`fchmodat(...,AT_SYMLINK_NOFOLLOW)`.
- Important symbols/config: tests regular/symlink/dangling/loop/missing, fd exhaustion, optional /proc-less namespace.
- Dependencies: support namespace/descriptors/mount helpers.
- Integration role: validates Linux behavior where changing symlink mode returns `EOPNOTSUPP`.
- Risks: complex environment manipulation; fallback paths can change errno under FD exhaustion.
- Study notes: high-value conformance + robustness coverage.

### `sources/base-system/glibc/io/tst-linkat.c`
- Purpose: Functional test for `linkat`.
- Important symbols/config: verifies hard-link inode/dev equality and non-symlink nature.
- Dependencies: dirfd APIs and `fstatat64`.
- Integration role: regression for link creation semantics.
- Risks: limited cross-filesystem/error-path coverage.
- Study notes: similar scaffolding to other *at creation tests.

### `sources/base-system/glibc/io/tst-lockf.c`
- Purpose: Core lockf/lockf64 record-lock behavior tests with subprocess contention.
- Important symbols/config: range locks around `INT32_MAX`, `F_LOCK/F_TLOCK/F_TEST/F_ULOCK`.
- Dependencies: support capture subprocess, temp files.
- Integration role: validates lock inheritance/conflict semantics and LFS boundaries.
- Risks: timing/process scheduling could expose flaky lock assumptions.
- Study notes: included by `tst-fcntl-lock.c` with API remapping.

### `sources/base-system/glibc/io/tst-lstat-nofollow-time64.c`
- Purpose: time64 wrapper for lstat symlink non-follow test.
- Important symbols/config: include-only.
- Dependencies: base FUSE test.
- Integration role: coverage duplication.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-lstat-nofollow.c`
- Purpose: Ensures `lstat/lstat64` do not trigger symlink target resolution.
- Important symbols/config: FUSE server fails test on `FUSE_READLINK`.
- Dependencies: FUSE support harness.
- Integration role: validates strict non-follow semantics at protocol level.
- Risks: requires FUSE environment.
- Study notes: very direct detection of incorrect behavior.

### `sources/base-system/glibc/io/tst-lutimes-time64.c`
- Purpose: time64 wrapper for `tst-lutimes.c`.
- Important symbols/config: include-only.
- Dependencies: base test.
- Integration role: ABI-mode coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-lutimes.c`
- Purpose: Tests `lutimes` on symlink itself, preserving target timestamps.
- Important symbols/config: `AT_SYMLINK_NOFOLLOW` `statx` comparisons.
- Dependencies: shared timestamp skeleton.
- Integration role: symlink-specific timestamp semantics coverage.
- Risks: platform behavior differences for symlink timestamp updates.
- Study notes: good complementary case to `utimensat(...NOFOLLOW)`.

### `sources/base-system/glibc/io/tst-mkdirat.c`
- Purpose: Functional test for `mkdirat` including mode/umask and dirent visibility.
- Important symbols/config: checks mode with default and custom umask scenarios.
- Dependencies: dirfd APIs, `fstatat64`, directory scans.
- Integration role: validates creation semantics through dirfd.
- Risks: relies on d_type availability only conditionally.
- Study notes: verifies both permission masking and removal cleanup.

### `sources/base-system/glibc/io/tst-mkfifoat.c`
- Purpose: Functional test for `mkfifoat`.
- Important symbols/config: FIFO type validation via `S_ISFIFO` and dirent type.
- Dependencies: dirfd APIs.
- Integration role: ensures FIFO creation and enumeration through *at API.
- Risks: limited negative-path testing.
- Study notes: structure mirrors `tst-mkdirat`/`tst-mknodat`.

### `sources/base-system/glibc/io/tst-mknodat.c`
- Purpose: Functional test for `mknodat` (FIFO case).
- Important symbols/config: `S_IFIFO` creation and verification.
- Dependencies: dirfd APIs.
- Integration role: broadens *at node-creation coverage.
- Risks: only tests FIFO, not device node privilege paths.
- Study notes: near-duplicate harness with different syscall target.

### `sources/base-system/glibc/io/tst-nftw-bz33882.c`
- Purpose: Regression for deep-directory stack-overflow risk in `nftw` (BZ 33882).
- Important symbols/config: depth 5000 with reduced `RLIMIT_STACK`.
- Dependencies: deep path creation support.
- Integration role: verifies traversal uses bounded stack strategy.
- Risks: filesystem path limits may force unsupported skip.
- Study notes: stress test focused on recursion/stack robustness.

### `sources/base-system/glibc/io/tst-open-tmpfile.c`
- Purpose: Comprehensive `O_TMPFILE` behavior tests across open/openat/open64/openat64.
- Important symbols/config: deleted-file check through `/proc/self/fd`, optional `O_EXCL` linkability behavior.
- Dependencies: kernel/filesystem `O_TMPFILE` support, `/dev/urandom`, `/proc`.
- Integration role: validates core semantics (mode, unnamed inode, optional linking).
- Risks: FS-specific support variance; environment may return unsupported.
- Study notes: excellent executable spec for expected `O_TMPFILE` behavior.

### `sources/base-system/glibc/io/tst-openat.c`
- Purpose: Functional/errno tests for `openat`.
- Important symbols/config: ENOTDIR and EBADF validation, dirfd-relative creation/deletion.
- Dependencies: temp dir and dirfd operations.
- Integration role: baseline `openat` semantics regression.
- Risks: legacy harness style, limited flag-matrix coverage.
- Study notes: pairs naturally with `openat` stub/wrapper files.

### `sources/base-system/glibc/io/tst-posix_fallocate-common.c`
- Purpose: Shared test logic for posix_fallocate tests.
- Important symbols/config: `do_test_with_offset`, temp file prepare hook.
- Dependencies: `posix_fallocate`, `fstat`.
- Integration role: reusable verification of size growth/non-shrink behavior.
- Risks: failure messages contain some hardcoded expected constants.
- Study notes: included by both 32-bit and `_FILE_OFFSET_BITS=64` variants.

### `sources/base-system/glibc/io/tst-posix_fallocate.c`
- Purpose: Basic posix_fallocate test using common helper.
- Important symbols/config: initial size zero precheck.
- Dependencies: common include file.
- Integration role: non-LFS baseline.
- Risks: inherits helper assumptions.
- Study notes: minimal wrapper.

### `sources/base-system/glibc/io/tst-posix_fallocate64.c`
- Purpose: `_FILE_OFFSET_BITS=64` posix_fallocate test including >4GiB offsets.
- Important symbols/config: second run with `UINT32_MAX + 512`.
- Dependencies: common helper.
- Integration role: LFS correctness check for allocation API.
- Risks: large-offset behavior depends on filesystem/kernel support.
- Study notes: key delta vs non-64 test is high-offset path.

### `sources/base-system/glibc/io/tst-read-zero.c`
- Purpose: Fortify smoke test for reads into zero-sized struct arrays.
- Important symbols/config: anonymous empty struct array; read from `/dev/zero`.
- Dependencies: compiler extension support and `/dev/zero`.
- Integration role: ensures no false overflow diagnostics in fortified builds.
- Risks: expects `read(..., size)` returns 0 for zero-sized object byte count.
- Study notes: mainly compile/runtime fortify regression.

### `sources/base-system/glibc/io/tst-readlinkat.c`
- Purpose: Functional test for `readlinkat`.
- Important symbols/config: symlink creation, `AT_SYMLINK_NOFOLLOW` validation, content compare.
- Dependencies: symlinkat/readlinkat/fstatat64.
- Integration role: checks link content retrieval via dirfd.
- Risks: simple positive-path focus.
- Study notes: good counterpart to `readlinkat` stub file.

### `sources/base-system/glibc/io/tst-renameat.c`
- Purpose: Functional and errno tests for `renameat`.
- Important symbols/config: ENOTDIR, EBADF, ENOENT checks; inode continuity after rename.
- Dependencies: dirfd and stat64 calls.
- Integration role: regression for rename semantics in *at API.
- Risks: no cross-directory/cross-fs rename cases.
- Study notes: clear expected error contract coverage.

### `sources/base-system/glibc/io/tst-stat-lfs.c`
- Purpose: LFS wrapper for `tst-stat.c`.
- Important symbols/config: `_FILE_OFFSET_BITS 64`.
- Dependencies: included base test.
- Integration role: duplicate stat-family checks under LFS ABI.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-stat-time64.c`
- Purpose: Time64-focused stat-family consistency check against `statx`.
- Important symbols/config: tests `stat/lstat/fstat/fstatat` comparables and timestamp nanoseconds.
- Dependencies: temp file, `statx`.
- Integration role: validates 64-bit time stat interfaces map correctly.
- Risks: does not validate every field (e.g., atime not always checked).
- Study notes: complements generic `tst-stat.c` with stronger timestamp emphasis.

### `sources/base-system/glibc/io/tst-stat.c`
- Purpose: Basic stat/lstat/fstat/fstatat consistency vs `statx`.
- Important symbols/config: includes invalid-input checks (BZ 27559), symlink nofollow behavior.
- Dependencies: `statx`, support helpers.
- Integration role: core regression for metadata interface coherence.
- Risks: nanosecond comparisons conditional on FS support.
- Study notes: central reference test for stat-family behavior.

### `sources/base-system/glibc/io/tst-statvfs.c`
- Purpose: Light sanity test comparing `statvfs` and `statfs`.
- Important symbols/config: checks `f_type` and prints free blocks/flags.
- Dependencies: command-line mount paths.
- Integration role: smoke test for export/functionality presence.
- Risks: intentionally shallow; cannot detect subtle field bugs.
- Study notes: useful quick probe, not exhaustive.

### `sources/base-system/glibc/io/tst-statx.c`
- Purpose: Validates `statx` ABI layout and runtime behavior (kernel vs generic fallback).
- Important symbols/config: `_Static_assert` layout checks, `kernel_supports_statx`, includes `statx_generic.c`.
- Dependencies: syscall layer (`__NR_statx`), temp files.
- Integration role: ensures both native and emulated implementations meet expectations.
- Risks: behavior branches by kernel support; test logic must track both.
- Study notes: high-value for understanding fallback limitations (sync flags).

### `sources/base-system/glibc/io/tst-symlinkat.c`
- Purpose: Functional test for `symlinkat`.
- Important symbols/config: validates created link type and target equivalence.
- Dependencies: *at stat/unlink functions.
- Integration role: regression for symlink creation semantics.
- Risks: limited error-path matrix.
- Study notes: pairs with `tst-readlinkat.c` for round-trip behavior.

### `sources/base-system/glibc/io/tst-ttyname_r.c`
- Purpose: Error-path smoke test for `ttyname_r`.
- Important symbols/config: expects `EBADF` for invalid fd, `ENOTTY` for regular file fd.
- Dependencies: temp file creation, `_SC_TTY_NAME_MAX`.
- Integration role: verifies errno contract of reentrant tty lookup API.
- Risks: minimal coverage (no success path on real TTY).
- Study notes: useful quick conformance check for stub/real mismatch.

### `sources/base-system/glibc/io/tst-unlinkat.c`
- Purpose: Functional test for `unlinkat`.
- Important symbols/config: create file via `openat`, delete via `unlinkat`, verify directory listing.
- Dependencies: dirfd operations and directory scanning.
- Integration role: baseline unlink-via-dirfd coverage.
- Risks: not testing `AT_REMOVEDIR` branch.
- Study notes: notable because stub `unlinkat.c` currently rejects `AT_REMOVEDIR`.

### `sources/base-system/glibc/io/tst-utime-time64.c`
- Purpose: time64 wrapper for `tst-utime.c`.
- Important symbols/config: include-only.
- Dependencies: base test.
- Integration role: ABI-mode timestamp coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-utime.c`
- Purpose: Tests `utime` correctness via `statx`.
- Important symbols/config: `TEST_CALL` adapter with `struct utimbuf`.
- Dependencies: shared timestamp skeleton.
- Integration role: verifies legacy seconds-based API behavior.
- Risks: no micro/nano precision coverage by design.
- Study notes: one of several adapters using same skeleton matrix.

### `sources/base-system/glibc/io/tst-utimensat-skeleton.c`
- Purpose: Shared timestamp test matrix for utime/utimes/futimes/lutimes/utimensat/futimens.
- Important symbols/config: Y2038/Y2106 boundary vectors; support-path capability gating.
- Dependencies: support temp/time64 helpers.
- Integration role: central reusable harness preventing duplicated edge-case lists.
- Risks: some tests skipped based on filesystem/time_t limits.
- Study notes: key file for understanding time64 test strategy across APIs.

### `sources/base-system/glibc/io/tst-utimensat-time64.c`
- Purpose: time64 wrapper for `tst-utimensat.c`.
- Important symbols/config: include-only.
- Dependencies: base test.
- Integration role: ABI-mode duplication.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-utimensat.c`
- Purpose: Comprehensive `utimensat` test including `NULL` path with fd and symlink nofollow.
- Important symbols/config: toggled timestamps, `AT_SYMLINK_NOFOLLOW`, `AT_EMPTY_PATH` via `xstatx`.
- Dependencies: shared skeleton and statx helpers.
- Integration role: principal high-resolution timestamp API coverage.
- Risks: semantics for `utimensat(fd,NULL,...)` are Linux-specific; portability constrained.
- Study notes: strong behavioral spec for nuanced API paths.

### `sources/base-system/glibc/io/tst-utimes-time64.c`
- Purpose: time64 wrapper for `tst-utimes.c`.
- Important symbols/config: include-only.
- Dependencies: base test.
- Integration role: time64 coverage.
- Risks: none.
- Study notes: wrapper-only.

### `sources/base-system/glibc/io/tst-utimes.c`
- Purpose: Tests `utimes` (timeval API) via `statx`.
- Important symbols/config: `TEST_CALL` timeval adapter.
- Dependencies: shared timestamp skeleton.
- Integration role: validates legacy microsecond-interface behavior at second granularity.
- Risks: microsecond precision not asserted.
- Study notes: complements `utime` and `utimensat`.

### `sources/base-system/glibc/io/ttyname.c`
- Purpose: Generic `ttyname` stub.
- Important symbols/config: global `__ttyname`, function returns NULL + `ENOSYS`.
- Dependencies: unistd/errno.
- Integration role: symbol placeholder until sysdeps implementation provided.
- Risks: callers must handle `ENOSYS`; global buffer contract absent in stub.
- Study notes: compare with `ttyname_r` for expected real relationship.

### `sources/base-system/glibc/io/ttyname_r.c`
- Purpose: Generic `ttyname_r` stub.
- Important symbols/config: returns `ENOSYS` and sets errno.
- Dependencies: unistd/errno.
- Integration role: reentrant API placeholder.
- Risks: returns error code directly; callers expecting only errno side-channel may mis-handle.
- Study notes: test file expects specific EBADF/ENOTTY in real implementations.

### `sources/base-system/glibc/io/umask.c`
- Purpose: Stub `umask`.
- Important symbols/config: `__umask`, weak alias `umask`.
- Dependencies: sys/stat types.
- Integration role: placeholder for process-mask syscall wrapper.
- Risks: returns `-1` cast to `mode_t` with `ENOSYS`; not meaningful mask.
- Study notes: real implementations must preserve old mask semantics atomically.

### `sources/base-system/glibc/io/unlink.c`
- Purpose: Stub `unlink` with NULL-path check.
- Important symbols/config: `__unlink`, weak alias.
- Dependencies: unistd/errno.
- Integration role: symbol fallback.
- Risks: always `ENOSYS` after basic validation.
- Study notes: compare with `unlinkat` semantics and tests.

### `sources/base-system/glibc/io/unlinkat.c`
- Purpose: Stub `unlinkat` with argument checks.
- Important symbols/config: rejects `AT_REMOVEDIR` as `EINVAL`, validates `fd`.
- Dependencies: fcntl constants.
- Integration role: generic placeholder.
- Risks: rejection of `AT_REMOVEDIR` differs from full API intent; indicates incomplete stub semantics.
- Study notes: ensure sysdeps override present where directory unlink support is needed.

### `sources/base-system/glibc/io/utime.c`
- Purpose: Stub `utime` with NULL-file guard.
- Important symbols/config: `libc_hidden_def (utime)`, `stub_warning`.
- Dependencies: `<utime.h>`.
- Integration role: legacy timestamp API symbol.
- Risks: always `ENOSYS` in fallback.
- Study notes: tests rely on real override for coverage.

### `sources/base-system/glibc/io/utime.h`
- Purpose: Public `<utime.h>` declaration header with time64 redirects.
- Important symbols/config: `struct utimbuf`, `__USE_TIME64_REDIRECTS`, `utime->__utime64` redirect.
- Dependencies: feature macros and internal type headers.
- Integration role: ABI-facing API contract and time64 transition layer.
- Risks: macro-driven redirection complexity across build modes.
- Study notes: crucial for understanding symbol selection on 32-bit time_t platforms.

### `sources/base-system/glibc/io/utimensat.c`
- Purpose: Stub `utimensat`.
- Important symbols/config: signature includes `fd`, `path`, `timespec[2]`, `flags`.
- Dependencies: `<sys/stat.h>`.
- Integration role: placeholder for high-resolution timestamp API.
- Risks: no parameter validation; always `ENOSYS`.
- Study notes: real behavior tested extensively by `tst-utimensat*`.

### `sources/base-system/glibc/io/write.c`
- Purpose: Generic `write` stub with basic validation.
- Important symbols/config: `__libc_write`, aliases `__write` and `write`, hidden symbols.
- Dependencies: unistd/errno/sysdep.
- Integration role: central symbol plumbing for write path.
- Risks: returns `EINVAL` for NULL buffer unless `nbytes==0`; otherwise always `ENOSYS` in generic build.
- Study notes: pair with `read.c`; both are minimal precheck + unsupported fallback.

