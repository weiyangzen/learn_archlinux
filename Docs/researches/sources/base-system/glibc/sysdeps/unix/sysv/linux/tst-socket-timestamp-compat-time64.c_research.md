# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/tst-socket-timestamp-compat-time64.c

Source group: `group-003061-e041a09de3a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `tst-getcwd-smallbuff.c`
- Purpose: Regression test for CVE-2021-3999/BZ #28769, ensuring `getcwd` with size `1` returns `ERANGE` and does not underflow adjacent buffer bytes in a tricky mount namespace scenario.
- Important symbols/configuration: `do_cleanup`, `send_fd`/`recv_fd` (SCM_RIGHTS), `child_func`, `proc_setgroups_write`, `CLONE_NEWUSER|CLONE_NEWNS`, `MOUNT_NAME`, sentinel-filled `buf`.
- Dependencies: Linux namespaces, bind mounts, Unix domain sockets, glibc support helpers (`xclone`, `support_create_and_chdir_toolong_temp_directory`, `TEST_*`).
- Integration role: Security-hardening test for path-resolution internals under namespace+mount edge conditions.
- Risks: Environment sensitivity (user namespace/mount support, permissions); relies on `/proc/.../(uid_map|gid_map|setgroups)` semantics.
- Study notes: Good reference for unprivileged namespace setup plus fd passing to force `fchdir` into controlled mount target.

### `tst-getdents64.c`
- Purpose: Validates `getdents64` iteration correctness and large-size argument handling (bug 24740 wraparound concern).
- Important symbols/configuration: `do_test_by_size`, `large_buffer_checks`, multi-pass with `xlseek`/`rewinddir`, compares entries to `readdir64`.
- Dependencies: `getdents64`, `dirent64`, optional huge `mmap` region, GCC overflow builtins.
- Integration role: ABI correctness test for raw directory syscall wrapper and buffer-size boundary behavior.
- Risks: Assumes stable directory enumeration order for side-by-side comparison.
- Study notes: Demonstrates parsing variable-length dirent records safely (`d_reclen` bounds checks).

### `tst-getpid1-internal.c`
- Purpose: Ensures `__clone_internal` child creation does not alter parent PID state.
- Important symbols/configuration: `__clone_internal`, `struct clone_args`, `TEST_CLONE_FLAGS`, realtime signal via `sigqueue`, `sigwaitinfo`.
- Dependencies: internal glibc clone API (`clone_internal.h`), `__WCLONE` wait semantics.
- Integration role: Internal syscall-wrapper correctness check distinct from public `clone`.
- Risks: Depends on clone flag combinations and signal behavior across kernels.
- Study notes: Useful pattern for validating child PID identity via both `si_int` and `si_pid`.

### `tst-getpid1.c`
- Purpose: Public `clone` variant of parent-PID-stability test.
- Important symbols/configuration: stack-direction handling (`_STACK_GROWS_DOWN/_UP`), `clone`, `sigqueue`, `waitpid(__WCLONE)`.
- Dependencies: `<stackinfo.h>` and kernel clone semantics.
- Integration role: Verifies public wrapper behavior mirrors internal expectations.
- Risks: Architecture stack-growth assumptions must be correct.
- Study notes: Compare with `tst-getpid1-internal.c` to see public vs internal clone paths.

### `tst-gettid-kill.c`
- Purpose: Demonstrates `kill(tid, sig)` targets thread group semantics, not strictly one blocked thread.
- Important symbols/configuration: `target_tid`, `signal_thread`, `sigusr1_handler`, barrier coordination, pipe fallback for timing race.
- Dependencies: pthreads, `gettid`, signals, async interruption of `read`.
- Integration role: Behavioral documentation test for Linux TID/process signal delivery interaction.
- Risks: Timing-sensitive; correctness guarded with barrier and dual-path assertions.
- Study notes: Clear example of signal delivery landing on an unblocked sibling thread.

### `tst-gettid.c`
- Purpose: Smoke tests for `gettid` across main thread, new threads, subprocesses, and `vfork`.
- Important symbols/configuration: `initial_tid`, `support_isolate_in_subprocess`, `test_vfork`.
- Dependencies: glibc thread/process support wrappers.
- Integration role: Basic API contract test: PID==TID only for single-thread main/process context.
- Risks: Minimal; mostly semantic.
- Study notes: Compact matrix for PID/TID relationships in common execution contexts.

### `tst-gettimeofday-clobber.c`
- Purpose: Confirms `gettimeofday` does not clobber `errno`.
- Important symbols/configuration: loops over small errno set, `TEST_COMPARE(errno, original_errno)`.
- Dependencies: `gettimeofday`.
- Integration role: Wrapper side-effect correctness for legacy API.
- Risks: None significant.
- Study notes: Tiny but important non-functional ABI guarantee test.

### `tst-glibcsyscalls.py`
- Purpose: Cross-checks glibc syscall number/name tables against kernel headers and global syscall name list.
- Important symbols/configuration: `load_arch_syscall_header`, `SyscallNamesList`, version-based strictness logic.
- Dependencies: `glibcextract`, `glibcsyscalls`, compiler-probed kernel headers.
- Integration role: Build-time metadata consistency gate for syscall tables.
- Risks: Header-version skew can produce warnings/errors depending on recorded kernel version.
- Study notes: Distinguishes hard errors vs informational drift based on version ordering.

### `tst-linux-mremap1.c`
- Purpose: Tests `mremap` with `MREMAP_DONTUNMAP` semantics.
- Important symbols/configuration: fixed hole creation via `xmmap`+`xmunmap`, expected move to `fixed_addr`, checks via writes.
- Dependencies: `mremap`, kernel support helper `mremap_failure_exit`.
- Integration role: Validates newer mapping semantics in glibc wrapper path.
- Risks: Kernel feature variability; returns unsupported via helper.
- Study notes: Good pattern for deterministic address-availability setup.

### `tst-memfd_create.c`
- Purpose: Verifies `memfd_create` functionality, flags, sealing behavior, and consistency when unsupported.
- Important symbols/configuration: `is_cloexec`, `get_seals`, `MFD_CLOEXEC`, `MFD_ALLOW_SEALING`, `/proc/self/fd` link checks.
- Dependencies: `fcntl` seal APIs, procfs symlink behavior.
- Integration role: Tests Linux anonymous in-memory file descriptor API integration.
- Risks: Assertion appears to use `TEST_VERIFY(strcmp(...))` (truthy on mismatch), worth scrutinizing for intended equality check.
- Study notes: Captures nuanced state machine for `F_ADD_SEALS` and default `F_SEAL_SEAL`.

### `tst-misalign-clone.c`
- Purpose: Ensures glibc `clone` wrapper realigns intentionally misaligned child stack.
- Important symbols/configuration: `PTR_ALIGN_UP(...)+1` misalignment, `TEST_STACK_ALIGN()`, child exit code validation.
- Dependencies: architecture stack-growth macros, clone semantics.
- Integration role: ABI safety test for stack alignment guarantees.
- Risks: Arch-dependent alignment rules; test relies on `tst-stack-align.h` correctness.
- Study notes: Good minimal reproducer for stack-alignment wrapper logic.

### `tst-mlock2.c`
- Purpose: Tests `mlock2` baseline compatibility and `MLOCK_ONFAULT` behavior.
- Important symbols/configuration: fallback expectation (`mlock2(...,0)` should behave like `mlock`), `EINVAL` treated as unsupported syscall.
- Dependencies: `mlock`, `mlock2`, anonymous `mmap`.
- Integration role: Wrapper and fallback behavior validation.
- Risks: Kernel support differences for `MLOCK_ONFAULT`.
- Study notes: Shows privilege assumptions and small-page locking strategy.

### `tst-mman-consts.py`
- Purpose: Checks `sys/mman.h` `MAP_*` constants against kernel headers.
- Important symbols/configuration: baseline `linux_version_glibc=(6,17)`, curated exclusion list for known intentional differences.
- Dependencies: `glibcextract.compare_macro_consts`, kernel headers.
- Integration role: Header ABI drift detection.
- Risks: Version skew can produce tolerated differences.
- Study notes: Exclusion comments capture architecture- and history-specific exceptions.

### `tst-mount-compile.py`
- Purpose: Compile-compatibility tests for combining glibc `sys/mount.h` with Linux mount/fs headers in both include orders.
- Important symbols/configuration: `_ISOMAC`, `-Werror`, four snippet combinations.
- Dependencies: `glibcextract.compile_c_snippet`, kernel headers presence.
- Integration role: Prevents macro/type clashes between libc and UAPI headers.
- Risks: Toolchain/header variants can expose order-sensitive regressions.
- Study notes: Practical header-interoperability guard, not runtime behavior test.

### `tst-mount-consts.py`
- Purpose: Constant parity checks for mount API macros.
- Important symbols/configuration: version gate `(6,17)`, regex groups (`FSOPEN_.*`, `MOUNT_ATTR_.*`), excluded unstable macros.
- Dependencies: `glibcextract`, `glibcsyscalls`, kernel headers.
- Integration role: Ensures glibc exported mount constants track kernel.
- Risks: evolving kernel constants require updating baseline/exclusions.
- Study notes: Clear pattern for grouped macro verification with exception handling.

### `tst-mount.c`
- Purpose: Runtime smoke test for new mount API family (`fsopen`, `fsconfig`, `fsmount`, `move_mount`, `fspick`, `open_tree`, `mount_setattr`).
- Important symbols/configuration: root+mount namespace entry, `_Static_assert` on `struct mount_attr`, expected errno checks.
- Dependencies: privileged operations, namespace helpers.
- Integration role: End-to-end API availability and error-path verification.
- Risks: environment/capability heavy; may skip on unsupported kernels or restricted containers.
- Study notes: Useful map of minimum-kernel feature split (e.g., `mount_setattr` newer than base API).

### `tst-mseal-pkey.c`
- Purpose: Validates interaction between `mseal` and protection keys for mapping-operation blocking semantics.
- Important symbols/configuration: `pkey_alloc`, `pkey_mprotect`, `pkey_set`, `MADV_DONTNEED` behavior conditional on PKRU write-disable.
- Dependencies: kernel `mseal`, pkey hardware+kernel support.
- Integration role: Security-oriented tests for sealing + pkey policy interplay.
- Risks: feature availability varied; many unsupported exits expected.
- Study notes: Distinguishes operations always blocked vs conditionally blocked under write-disabled PKRU.

### `tst-mseal.c`
- Purpose: Basic `mseal` contract checks: alignment, mapping holes, idempotence, and prohibited mapping changes.
- Important symbols/configuration: unaligned `mseal` => `EINVAL`, oversized span => `ENOMEM`, post-seal `mprotect/munmap/mremap/madvise` => `EPERM`.
- Dependencies: `mseal`, VM syscalls.
- Integration role: Core semantic test for new sealing syscall wrapper.
- Risks: kernel feature gating (`ENOSYS/EPERM`) and VM behavior differences.
- Study notes: Demonstrates seal application over non-contiguous mapping failure cases.

### `tst-nolink-libc.c`
- Purpose: Verifies a minimal program can run without linking `libc.so` and without glibc API usage.
- Important symbols/configuration: custom `_start`, `INTERNAL_SYSCALL_CALL(exit_group,0)`.
- Dependencies: low-level sysdep macros only.
- Integration role: Toolchain/rtld sanity check for ultra-minimal entrypoint scenarios.
- Risks: architecture/sysdep macro portability.
- Study notes: Pure syscall exit path example.

### `tst-ntp_adjtime-time64.c`
- Purpose: Time64 variant wrapper that reuses `tst-ntp_adjtime.c`.
- Important symbols/configuration: single include.
- Dependencies: build-time `_TIME_BITS`/ABI configuration.
- Integration role: Ensures same test logic runs under time64 configuration.
- Risks: none beyond included test.
- Study notes: Pattern used broadly for dual-ABI coverage.

### `tst-ntp_adjtime.c`
- Purpose: Adapts generic clock-adjustment test harness to `ntp_adjtime`.
- Important symbols/configuration: `#define ADJTIME_CALL ... ntp_adjtime`, includes `tst-clock_adjtime.c`.
- Dependencies: `sys/timex.h` and shared harness.
- Integration role: Reuse-driven specialization of common adjtime tests.
- Risks: inherited from shared harness behavior.
- Study notes: Macro-based test composition idiom.

### `tst-ntp_gettime-time64.c`
- Purpose: Time64 wrapper around `tst-ntp_gettime.c`.
- Important symbols/configuration: include-only.
- Dependencies: build variant setup.
- Integration role: duplicate coverage for time64 ABI.
- Risks: none unique.
- Study notes: minimal indirection file.

### `tst-ntp_gettime.c`
- Purpose: Checks `ntp_gettime` timestamp sec field consistency with surrounding `CLOCK_REALTIME`.
- Important symbols/configuration: `NTP_GETTIME_SYSCALL` macro hook, rollover-avoid loop.
- Dependencies: `ntp_gettime`, `xclock_now`.
- Integration role: sanity check for NTP time query wrappers.
- Risks: slight timing race mitigated by same-second loop.
- Study notes: demonstrates deterministic wall-clock comparison technique.

### `tst-ntp_gettimex-time64.c`
- Purpose: Time64 wrapper reusing `tst-ntp_gettimex.c`.
- Important symbols/configuration: include-only.
- Dependencies: same as base.
- Integration role: ABI coverage.
- Risks: none unique.
- Study notes: identical pattern as other `*-time64.c` stubs.

### `tst-ntp_gettimex.c`
- Purpose: Specializes `tst-ntp_gettime.c` to call `ntp_gettimex`.
- Important symbols/configuration: `#define NTP_GETTIME_SYSCALL ntp_gettimex`.
- Dependencies: base test file.
- Integration role: variant coverage with shared logic.
- Risks: inherited.
- Study notes: macro switch allows one source to validate two APIs.

### `tst-o_path-locks.c`
- Purpose: Ensures closing `O_PATH` descriptors does not release POSIX advisory locks.
- Important symbols/configuration: `probe_lock` via subprocess `fcntl64(F_SETLK)`, compares normal `O_RDONLY` close vs `O_PATH` close.
- Dependencies: shared-memory helper, `fcntl64` locks, subprocess isolation.
- Integration role: validates nuanced Linux lock lifetime semantics.
- Risks: errno comment says Linux uses EACCES but assertion expects `EAGAIN`; behavior depends on kernel/filesystem.
- Study notes: strong example of lock-state probing through independent process.

### `tst-ofdlocks-compat.c`
- Purpose: Regression around OFD lock behavior in compat/non-LFS ABI path (BZ #20251).
- Important symbols/configuration: `compat_symbol_reference` to old `fcntl` symbol, high-offset `flock64`, `F_OFD_SETLKW`, `F_OFD_GETLK`.
- Dependencies: kernel OFD lock support, compatibility symbol machinery.
- Integration role: protects ABI compatibility behavior on mixed 32/64-bit environments.
- Risks: kernel-version-specific historical bugs; may skip on unsupported kernels.
- Study notes: focuses on avoiding unexpected `EOVERFLOW` in compat route.

### `tst-ofdlocks.c`
- Purpose: Non-compat variant of OFD non-representable range test.
- Important symbols/configuration: large first lock via `fcntl64`, conflicting query via 32-bit `struct flock`, conditional expected `EOVERFLOW`.
- Dependencies: OFD locks, LFS/non-LFS ABI distinction (`sizeof(off_t)` check).
- Integration role: verifies wrapper translation correctness across ABI widths.
- Risks: depends on architecture word size and kernel OFD support.
- Study notes: clear test for representability mismatch between `flock` and `flock64`.

### `tst-openat2-consts.py`
- Purpose: Validates `RESOLVE_*` constants in glibc `bits/openat2.h` against kernel `linux/openat2.h`.
- Important symbols/configuration: include trick with `_FCNTL_H`, version baseline `(6,17)`.
- Dependencies: `glibcextract`, `glibcsyscalls`, kernel headers.
- Integration role: constant drift detection for openat2 resolve flags.
- Risks: kernel-header age mismatch affects strictness.
- Study notes: only checks resolve flags, not runtime behavior.

### `tst-openat2-lfs.c`
- Purpose: LFS wrapper including core `tst-openat2.c`.
- Important symbols/configuration: include-only.
- Dependencies: underlying test and build ABI flags.
- Integration role: exercises same logic under large-file ABI mode.
- Risks: none unique.
- Study notes: standard glibc dual-build coverage pattern.

### `tst-openat2.c`
- Purpose: Comprehensive runtime test of `openat2` struct sizing, flag validation, resolve policy semantics, and basic fd behavior.
- Important symbols/configuration: `open_how` size/extension tests (`E2BIG`), many invalid flag combos (`EINVAL`), `RESOLVE_BENEATH`/`RESOLVE_IN_ROOT` symlink scenarios, temp tree setup.
- Dependencies: Linux `openat2`, symlink and temp-file helpers.
- Integration role: primary semantic validation for `openat2` wrapper and policy constraints.
- Risks: filesystem-specific behavior (e.g., `O_TMPFILE` may return `EOPNOTSUPP`) intentionally handled.
- Study notes: rich catalog of expected errno matrix for `openat2`.

### `tst-personality.c`
- Purpose: Regression for personality wrapper behavior (BZ #19408), including errno preservation.
- Important symbols/configuration: `personality(0xffffffff)` query, invalid persona set/get cycle, `errno` sentinel `0xdefaced`.
- Dependencies: `sys/personality.h`.
- Integration role: ABI correctness around return value and errno side effects.
- Risks: sandbox/LSM filters can block syscall argument (`EPERM`) and trigger unsupported.
- Study notes: useful example of testing wrappers under filtered syscall environments.

### `tst-pidfd-consts.py`
- Purpose: Compares `PIDFD_*` constants in glibc and kernel headers.
- Important symbols/configuration: excludes `PIDFD_GET_INFO` because kernel-side size-dependent value can vary.
- Dependencies: `glibcextract`, `glibcsyscalls`.
- Integration role: header-level pidfd API consistency.
- Risks: expected divergence for excluded macro.
- Study notes: documents forward-compat issue for struct-size-coupled constants.

### `tst-pidfd.c`
- Purpose: Broad pidfd feature test: `pidfd_open`, `pidfd_getpid`, `pidfd_send_signal`, `pidfd_getfd`, `waitid(P_PIDFD)`.
- Important symbols/configuration: parent/child signal payload validation, `PIDFD_SELF`/`PIDFD_SELF_PROCESS` probing, zombie/reaped-state `ESRCH` checks.
- Dependencies: pidfd syscalls, process-state helpers, sockets.
- Integration role: end-to-end pidfd wrapper validation including permission-sensitive paths.
- Risks: `pidfd_getfd` can fail with `EPERM` under ptrace/LSM restrictions; test marks unsupported.
- Study notes: strong reference for pidfd lifecycle semantics.

### `tst-pidfd_getinfo.c`
- Purpose: Tests `PIDFD_GET_INFO` ioctl over pidfd and verifies returned identity fields.
- Important symbols/configuration: `struct pidfd_info`, `mask = PIDFD_INFO_CGROUPID`, fallback on `ENOTTY/EINVAL`.
- Dependencies: pidfd support, ioctl path.
- Integration role: covers newer pidfd info-query interface.
- Risks: kernel may lack ioctl support even if base pidfd exists.
- Study notes: demonstrates capability discovery through targeted errno checks.

### `tst-pidfd_getpid.c`
- Purpose: Focuses on namespace-crossing behavior of `pidfd_getpid` (expected `EREMOTE`/legacy `ESRCH`).
- Important symbols/configuration: nested `unshare(CLONE_NEWNS|NEWUSER|NEWPID)`, proc remount, multi-child coordination.
- Dependencies: namespaces, mount permissions, pidfds.
- Integration role: validates behavior when pidfd refers to process outside current PID namespace view.
- Risks: highly environment-sensitive (containers, permissions, kernel config).
- Study notes: good template for namespace-based semantic tests with unsupported exits.

### `tst-pkey.c`
- Purpose: Extensive functional test for memory protection keys across threads, signals, faults, and key reuse edge cases.
- Important symbols/configuration: key array with rights permutations, `check_page_access` + SIGSEGV handler (`SEGV_PKUERR`), barrier/thread inheritance tests, free/reallocate behavior probing.
- Dependencies: pkey hardware/kernel/glibc support, threading and signal facilities.
- Integration role: core validation of pkey wrappers (`pkey_alloc/get/set/free`, `pkey_mprotect`) and runtime semantics.
- Risks: architecture-specific signal behavior accepted via dual-condition checks; complex timing/state interactions.
- Study notes: comprehensive study target for PKU semantics and thread-local rights inheritance.

### `tst-posix_spawn-setsid-pidfd.c`
- Purpose: Runs generic `posix_spawn` setsid tests via pidfd-enabled spawn hooks.
- Important symbols/configuration: includes `tst-spawn-pidfd.h` and `posix/tst-posix_spawn-setsid.c`.
- Dependencies: pidfd spawn extension and shared posix tests.
- Integration role: ensures extension path passes existing setsid contract tests.
- Risks: kernel support for `CLONE_PIDFD` required.
- Study notes: demonstrates test reuse through macro indirection.

### `tst-ppoll-time64.c`
- Purpose: Time64 wrapper for `ppoll` timeout tests.
- Important symbols/configuration: include-only.
- Dependencies: base `tst-ppoll.c`.
- Integration role: ABI variant coverage.
- Risks: none unique.
- Study notes: simple wrapper file.

### `tst-ppoll.c`
- Purpose: Tests `ppoll` immediate timeout, half-second timeout, and very-large timeout behavior.
- Important symbols/configuration: `TEST_TIMESPEC_NOW_OR_AFTER`, timer interrupt for large timeout expecting `EINTR` or `EOVERFLOW`.
- Dependencies: `ppoll`, support timing helpers.
- Integration role: syscall timeout semantics validation.
- Risks: wall-clock scheduling jitter; assertions are tolerant.
- Study notes: useful pattern for robust timeout assertions.

### `tst-prctl-time64.c`
- Purpose: Time64 wrapper around `tst-prctl.c`.
- Important symbols/configuration: include-only.
- Dependencies: base test.
- Integration role: ABI variant execution.
- Risks: none unique.
- Study notes: minimal wrapper.

### `tst-prctl.c`
- Purpose: Smoke test for `prctl(PR_SET_NAME/PR_GET_NAME)`.
- Important symbols/configuration: 16-byte name buffer, blob comparison to expected zero-padded result.
- Dependencies: `sys/prctl.h`.
- Integration role: verifies basic wrapper functionality and string round-trip.
- Risks: low.
- Study notes: straightforward wrapper sanity check.

### `tst-process_madvise.c`
- Purpose: Validates `process_madvise` success/failure paths using pidfd-targeted remote mappings.
- Important symbols/configuration: child shares two `iovec` mappings (valid and unmapped), checks success bytes and `ENOMEM`, plus `IOV_MAX+1` -> `EINVAL`.
- Dependencies: `pidfd_open`, `process_madvise`, sockets, waitid.
- Integration role: tests remote memory advice API integration in glibc.
- Risks: kernel support and permissions; unsupported on `ENOSYS`.
- Study notes: clean design for remote address-space test orchestration.

### `tst-process_mrelease.c`
- Purpose: Basic checks for `process_mrelease` error behavior and pidfd signal lifecycle.
- Important symbols/configuration: invalid fd `EBADF`, running-process `EINVAL`, post-kill `ESRCH` on repeat signal.
- Dependencies: `process_mrelease`, pidfd, waitid.
- Integration role: wrapper smoke coverage for new syscall.
- Risks: kernel support gating.
- Study notes: intentionally avoids race-prone “successful release” assertion.

### `tst-quota.c`
- Purpose: Confirms glibc quota interface structs match expected kernel-style aliases in size.
- Important symbols/configuration: `CHECK_SIZE(struct if_dqblk, struct dqblk)` and `if_dqinfo/dqinfo`.
- Dependencies: `<sys/quota.h>`.
- Integration role: ABI layout guard for quota structs.
- Risks: size mismatch indicates serious header ABI regression.
- Study notes: outputs info/error lines, returns failure flag.

### `tst-readdir64-compat.c`
- Purpose: Tests GLIBC_2.1 compatibility symbol for `readdir64` against current `readdir64` behavior.
- Important symbols/configuration: custom `__old_dirent64`, `compat_symbol_reference`, dual stream comparison.
- Dependencies: symbol versioning, directory iteration stability.
- Integration role: ensures old symbol ABI remains behaviorally compatible.
- Risks: race if directory contents mutate during test.
- Study notes: good symbol-version compatibility testing example.

### `tst-rlimit-infinity.c`
- Purpose: Verifies consistent handling of infinity and finite values across `getrlimit*`, `setrlimit*`, and `prlimit*` APIs.
- Important symbols/configuration: probes standard resources for one with infinite hard limit, uses test value `0x42420000`.
- Dependencies: resource limit syscalls/wrappers.
- Integration role: checks 32/64-bit limit translation correctness.
- Risks: may skip if no resource with infinite hard limit found.
- Study notes: thorough cross-API matrix for same semantic state.

### `tst-rseq-disable-static.c`
- Purpose: Static build variant wrapper for `tst-rseq-disable.c`.
- Important symbols/configuration: include-only.
- Dependencies: base rseq-disable test.
- Integration role: static-link path coverage.
- Risks: none unique.
- Study notes: wrapper file.

### `tst-rseq-disable.c`
- Purpose: Confirms rseq can be disabled via tunable and that glibc internal rseq state reflects disabled registration.
- Important symbols/configuration: checks `__rseq_size/__rseq_offset/__rseq_flags`, manual `syscall(__NR_rseq)` register/unregister using thread-local `local_rseq`.
- Dependencies: `RSEQ_SIG`, TLS model macros, auxv, thread pointer.
- Integration role: validates opt-out behavior of glibc rseq integration.
- Risks: architecture/TLS-model-dependent assertions; feature gating via `RSEQ_SIG`.
- Study notes: key reference for expected disabled-state invariants.

### `tst-rseq-nptl-static.c`
- Purpose: Static wrapper for multithreaded rseq test.
- Important symbols/configuration: include-only `tst-rseq-nptl.c`.
- Dependencies: base test.
- Integration role: static build coverage.
- Risks: none unique.
- Study notes: wrapper pattern.

### `tst-rseq-nptl.c`
- Purpose: Validates rseq registration across many NPTL contexts (threads, signals, atfork, destructors, cancellation, subprocess).
- Important symbols/configuration: `rseq_thread_registered`, key destructor, atexit, pthread_atfork handlers, signal handler checks.
- Dependencies: `RSEQ_SIG`, pthreads, rseq availability helper.
- Integration role: broad lifecycle/integration test for threaded rseq behavior.
- Risks: complex concurrency and destructor execution ordering.
- Study notes: comprehensive rseq context-coverage map; strong study target.

### `tst-rseq-static.c`
- Purpose: Static build wrapper for single-threaded rseq tests.
- Important symbols/configuration: include-only `tst-rseq.c`.
- Dependencies: base test.
- Integration role: static path coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-rseq-tls-range-4096-static.c`
- Purpose: Static+specific TLS alignment variant wrapper for TLS/rseq overlap test.
- Important symbols/configuration: include `tst-rseq-tls-range.c`.
- Dependencies: build flags/variant naming.
- Integration role: variant coverage for larger TLS alignment scenario.
- Risks: none unique.
- Study notes: wrapper file only.

### `tst-rseq-tls-range-4096.c`
- Purpose: Non-static variant wrapper for TLS-range test (4096 alignment variant by build setup).
- Important symbols/configuration: include-only.
- Dependencies: base file.
- Integration role: ABI/config coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-rseq-tls-range-mod.c`
- Purpose: Provides TLS symbol in a module used by `dlopen` during overlap testing.
- Important symbols/configuration: `__thread int mod_thread_var` with `initial-exec`.
- Dependencies: dynamic loader and TLS model.
- Integration role: supplies additional TLS block for overlap checks post-`dlopen`.
- Risks: none significant.
- Study notes: auxiliary fixture module.

### `tst-rseq-tls-range-static.c`
- Purpose: Static wrapper for TLS/rseq overlap test.
- Important symbols/configuration: include-only.
- Dependencies: base test.
- Integration role: static coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-rseq-tls-range.c`
- Purpose: Detects overlap between rseq area and TLS ranges (initial and after `dlopen`).
- Important symbols/configuration: address-range collection/sort/check logic, `add_rseq`, `dl_iterate_phdr` TLS discovery, fallback to `mod_thread_var`.
- Dependencies: TLS internals, auxv (`AT_RSEQ_ALIGN`), dynamic linker APIs.
- Integration role: guards memory-layout correctness of thread control/TLS/rseq placement.
- Risks: static `dlopen` TLS limitations handled via fallback heuristics.
- Study notes: valuable for understanding TLS/rseq address-space layout invariants.

### `tst-rseq.c`
- Purpose: Single-threaded and light multi-context rseq registration validation without explicit libpthread linkage intent.
- Important symbols/configuration: checks `__rseq_*`, alignment, TLS-relative placement, duplicate registration yields `EBUSY`.
- Dependencies: `RSEQ_SIG`, `tst-rseq.h`, auxv, thread helpers.
- Integration role: baseline rseq integration correctness in main/thread/subprocess.
- Risks: kernel feature gating.
- Study notes: canonical expectations for enabled rseq state.

### `tst-rseq.h`
- Purpose: Shared helper utilities for rseq tests.
- Important symbols/configuration: `rseq_thread_registered`, `sys_rseq`, `rseq_available` (`ENOSYS` vs `EINVAL` logic).
- Dependencies: `rseq-internal.h`, syscall interface, TLS.
- Integration role: centralizes probing and assertions for all rseq tests.
- Risks: unexpected errno paths treated as hard failures.
- Study notes: concise API for portable rseq test logic.

### `tst-sched-affinity-inheritance.c`
- Purpose: Linux-specific binding of generic affinity inheritance skeleton.
- Important symbols/configuration: `get_my_affinity`/`set_my_affinity` wrappers, includes NPTL skeleton.
- Dependencies: `sched_getaffinity`/`sched_setaffinity`, shared skeleton file.
- Integration role: validates affinity inheritance semantics through common cross-thread harness.
- Risks: relies on skeleton expectations and environment CPU topology.
- Study notes: adapter layer, real logic in included skeleton.

### `tst-sched-consts.py`
- Purpose: Compares `SCHED_*` constants between glibc and kernel headers.
- Important symbols/configuration: baseline kernel version `(6,17)`, excludes `SCHED_ISO`, `SCHED_OTHER`, `SCHED_FLAG_ALL`.
- Dependencies: `glibcextract`, `glibcsyscalls`.
- Integration role: scheduler constant ABI drift check.
- Risks: kernel growth of flags may trigger expected differences.
- Study notes: explicit exclusions explain semantic non-parity constants.

### `tst-sched_setattr-thread.c`
- Purpose: Multi-threaded validation of `sched_setattr`/`sched_getattr` per-thread nice value behavior.
- Important symbols/configuration: barrier choreography, `pthread_gettid_np`, expected inheritance and updates.
- Dependencies: `sched_attr` APIs, pthreads.
- Integration role: ensures thread-targeted scheduling attributes are applied and observable correctly.
- Risks: requires ability to set nice values; may be restricted.
- Study notes: good practical test for TID-based sched attribute manipulation.

### `tst-sched_setattr.c`
- Purpose: Single-thread API contract tests for `sched_setattr`/`sched_getattr`.
- Important symbols/configuration: oversized struct with padding for `E2BIG` unknown-field checks, `SCHED_OTHER==SCHED_NORMAL` assert, null-arg `EINVAL` tests.
- Dependencies: scheduler syscall wrappers, priority APIs.
- Integration role: validates struct-size negotiation and input validation semantics.
- Risks: behavior depends on kernel support details but uses broad expected contracts.
- Study notes: instructive example of probing extensible kernel structs.

### `tst-scm_rights-time64.c`
- Purpose: Time64 wrapper for SCM_RIGHTS smoke test.
- Important symbols/configuration: include-only.
- Dependencies: base test.
- Integration role: ABI variant coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-scm_rights.c`
- Purpose: Smoke test for fd passing via `SCM_RIGHTS` using both `sendmsg/recvmsg` and `sendmmsg/recvmmsg`.
- Important symbols/configuration: child opens `/etc`, transfers fd plus marker payload, parent validates via `stat`.
- Dependencies: Unix sockets, ancillary data APIs, subprocess management.
- Integration role: verifies descriptor-passing behavior through libc wrappers.
- Risks: assumes `/etc` exists and is accessible.
- Study notes: clear end-to-end template for SCM_RIGHTS use.

### `tst-sem_getvalue-affinity.c`
- Purpose: Cross-CPU threaded stress/consistency check for `sem_getvalue`.
- Important symbols/configuration: uses affinity skeleton, pinned-thread creation per CPU, shared semaphore initialized to `12345`.
- Dependencies: pthread affinity APIs, semaphores, large shared harness.
- Integration role: regression/stability check under multi-CPU scheduling.
- Risks: depends on CPU-affinity support and system topology.
- Study notes: combines affinity and semaphore correctness in one harness.

### `tst-sigabbrev_np-strings.c`
- Purpose: Ensures `sigabbrev_np` and `sigdescr_np` return unique strings for known signals and `NULL` out of range.
- Important symbols/configuration: tests `-128..128`, accepted known range `[1,31]`, `VERIFY_UNIQUE_STRINGS`.
- Dependencies: helper `tst-verify-unique-strings.c`.
- Integration role: validates non-standard signal string API tables.
- Risks: assumes fixed known-signal interval per target ABI in this test.
- Study notes: table-quality check, not locale-dependent semantics.

### `tst-sigcontext-get_pc.c`
- Purpose: Verifies `sigcontext_get_pc` result matches one of `backtrace` frames inside signal handler.
- Important symbols/configuration: SA_SIGINFO handler, `sigcontext_get_pc(ctx)`, callstack scan for exact address.
- Dependencies: arch `sigcontextinfo.h`, unwinder/backtrace.
- Integration role: ensures GET_PC macro/extraction aligns with unwinder conventions.
- Risks: exact address matching may be sensitive to toolchain/unwinder nuances.
- Study notes: useful for signal-context and unwind consistency debugging.

### `tst-signal-numbers.py`
- Purpose: Compares glibc signal-number macros to kernel `asm/signal.h`.
- Important symbols/configuration: regex `SIG[A-Z]+`, excludes aliases/obsolete/non-number macros.
- Dependencies: `glibcextract`.
- Integration role: signal constant ABI consistency check.
- Risks: architecture-specific signal namespaces may require exclusion updates.
- Study notes: focused on numeric parity, not semantic behavior.

### `tst-sigtimedwait-time64.c`
- Purpose: Time64 wrapper for `sigtimedwait` timeout tests.
- Important symbols/configuration: include-only.
- Dependencies: base test.
- Integration role: ABI variant coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-sigtimedwait.c`
- Purpose: Tests `sigtimedwait` immediate timeout, delayed timeout, and huge timeout interruption/overflow.
- Important symbols/configuration: waits on SIGUSR1-only set without sending it; large timeout expects `EINTR` or `EOVERFLOW`.
- Dependencies: timing helpers and signal APIs.
- Integration role: timeout semantics validation for signal wait wrapper.
- Risks: clock/scheduler timing variations handled with tolerant checks.
- Study notes: mirrors structure of `ppoll` timeout tests.

### `tst-skeleton-affinity.c`
- Purpose: Generic reusable harness for CPU affinity API testing across varying CPU set sizes.
- Important symbols/configuration: requires local `getaffinity`, `setaffinity`, `early_test`; probes kernel mask size; validates set/get round-trips and CPU execution constraints.
- Dependencies: sched affinity APIs, `CPU_ALLOC_*` macros, `getcpu`, test skeleton.
- Integration role: central scaffold used by multiple Linux/NPTL affinity tests.
- Risks: complex interaction with kernel mask-size probing and unusual topologies.
- Study notes: foundational harness worth understanding before child tests.

### `tst-skeleton-thread-affinity.c`
- Purpose: Multithreaded extension of affinity skeleton stressing pinned and unpinned thread scheduling.
- Important symbols/configuration: burn threads, barriers, PASS timeouts, per-thread seen CPU sets, early_test coverage logic.
- Dependencies: pthreads, sched APIs, included base skeleton.
- Integration role: validates affinity semantics under concurrent scheduling pressure.
- Risks: timing-sensitive; high thread counts can stress constrained environments.
- Study notes: good stress-harness design for affinity correctness.

### `tst-socket-consts.py`
- Purpose: Compares intersecting `SOL?/SO_*` constants between glibc socket headers and kernel `asm/socket.h` under multiple feature-macro modes.
- Important symbols/configuration: `allow_extra_1/2=True`, three preprocessor environments (`_GNU_SOURCE`, `_POSIX_SOURCE`).
- Dependencies: `glibcextract`.
- Integration role: detects accidental macro-number mismatches while tolerating non-overlapping macro sets.
- Risks: intentionally partial due to header ecosystem mismatch.
- Study notes: pragmatic intersection-based constant checking approach.

### `tst-socket-timestamp-compat-time64.c`
- Purpose: Time64 wrapper for compat timestamp ancillary-data test.
- Important symbols/configuration: include-only.
- Dependencies: base compat test.
- Integration role: ABI variant coverage.
- Risks: none unique.
- Study notes: wrapper file.

### `tst-socket-timestamp-compat.c`
- Purpose: Validates recvmsg/recvmmsg behavior when 32-bit timestamp socket options coexist with 64-bit-capable interfaces.
- Important symbols/configuration: checks presence/absence of `*_NEW` cmsg types, buffer size truncation (`MSG_CTRUNC`) behavior.
- Dependencies: UDP loopback sockets, `socket-constants-time64.h`.
- Integration role: compatibility-path correctness for ancillary timestamp conversion.
- Risks: only meaningful for ABIs where 32-bit timestamp compatibility exists.
- Study notes: careful split between large-buffer and small-buffer expected outcomes.

### `tst-socket-timestamp-time64.c`
- Purpose: Time64 wrapper around main socket timestamp test.
- Important symbols/configuration: include-only.
- Dependencies: base test.
- Integration role: ABI variant coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-socket-timestamp.c`
- Purpose: Tests recvmsg/recvmmsg ancillary timestamp handling, including extra slack space needs for 32->64 conversion and multiple cmsg coexistence.
- Important symbols/configuration: `support_socket_so_timestamp_time64`, `support_next_to_fault` guard-page buffer, `SO_TIMESTAMP/SO_TIMESTAMPNS`, `IP_RECVORIGDSTADDR`.
- Dependencies: UDP sockets, ancillary parsing, support helpers.
- Integration role: verifies robust timestamp conversion/injection behavior in libc wrappers.
- Risks: kernel feature differences influence expected timestamp presence.
- Study notes: strong example of boundary-safe ancillary buffer testing.

### `tst-spawn-cgroup.c`
- Purpose: Tests `POSIX_SPAWN_SETCGROUP` extension by spawning into a newly created cgroup v2 subgroup.
- Important symbols/configuration: restart mode via `--restart`, `/proc/self/cgroup` parsing, `posix_spawnattr_setcgroup_np`.
- Dependencies: cgroup v2 mount, privileges to create subgroup, `posix_spawn` extensions.
- Integration role: validates Linux-specific spawn attribute plumbing.
- Risks: highly environment-dependent (`EPERM`, read-only cgroupfs, no cgroup2).
- Study notes: good end-to-end extension test with self-reexec verification.

### `tst-spawn-chdir-pidfd.c`
- Purpose: Runs generic spawn-chdir tests through pidfd spawn extension.
- Important symbols/configuration: includes pidfd hook header + shared posix test.
- Dependencies: pidfd spawn support.
- Integration role: extension-path parity with existing spawn-chdir behavior.
- Risks: kernel `CLONE_PIDFD` support required.
- Study notes: thin adapter.

### `tst-spawn-pidfd.c`
- Purpose: Runs generic `tst-spawn.c` using pidfd spawn APIs.
- Important symbols/configuration: include `tst-spawn-pidfd.h`.
- Dependencies: pidfd spawn wrappers.
- Integration role: broad regression reuse for pidfd-enabled spawn path.
- Risks: unsupported kernels skip/fail via helper.
- Study notes: wrapper adapter.

### `tst-spawn-pidfd.h`
- Purpose: Macro/adaptor layer redirecting generic spawn tests to `pidfd_spawn/pidfd_spawnp` and `waitid(P_PIDFD,...)`.
- Important symbols/configuration: `POSIX_SPAWN`, `POSIX_SPAWNP`, `WAITID` macros; unsupported handling on `ENOSYS`.
- Dependencies: spawn extension APIs, waitid semantics.
- Integration role: enables reuse of existing posix spawn test corpus for pidfd extension.
- Risks: macro indirection could mask semantic differences if shared tests assume PID semantics.
- Study notes: central integration glue for all `*-pidfd.c` include tests.

### `tst-spawn2-pidfd.c`
- Purpose: pidfd-adapted wrapper for `posix/tst-spawn2.c`.
- Important symbols/configuration: include-only with pidfd header.
- Dependencies: shared spawn2 test logic.
- Integration role: parity testing for second spawn test suite with pidfd path.
- Risks: none unique.
- Study notes: thin adapter.

### `tst-spawn3-pidfd.c`
- Purpose: pidfd-adapted wrapper for spawn file-actions test (`posix/tst-spawn3.c`).
- Important symbols/configuration: include-only.
- Dependencies: shared file-action tests.
- Integration role: confirms file-actions work under pidfd spawn extension.
- Risks: none unique.
- Study notes: wrapper.

### `tst-spawn4-pidfd.c`
- Purpose: pidfd-adapted wrapper for `posix/tst-spawn4.c`.
- Important symbols/configuration: include-only.
- Dependencies: shared spawn4 logic.
- Integration role: additional parity coverage.
- Risks: none unique.
- Study notes: wrapper.

### `tst-spawn5-pidfd.c`
- Purpose: pidfd-adapted wrapper for `posix/tst-spawn5.c`.
- Important symbols/configuration: include-only.
- Dependencies: shared spawn5 logic.
- Integration role: extension parity.
- Risks: none unique.
- Study notes: wrapper.

### `tst-spawn6-pidfd.c`
- Purpose: pidfd-adapted wrapper for `posix/tst-spawn6.c`.
- Important symbols/configuration: include-only.
- Dependencies: shared spawn6 logic.
- Integration role: extension parity.
- Risks: none unique.
- Study notes: wrapper.

### `tst-spawn7-pidfd.c`
- Purpose: pidfd-adapted wrapper for `posix/tst-spawn7.c`.
- Important symbols/configuration: include-only.
- Dependencies: shared spawn7 logic.
- Integration role: extension parity.
- Risks: none unique.
- Study notes: wrapper.

### `tst-strerror-strings.c`
- Purpose: Verifies `strerror` returns unique strings per error number and sensible unknown-error formatting.
- Important symbols/configuration: derives authoritative error range from internal `errlist.h` mapping; checks `-N..N`.
- Dependencies: locale setup, unique-string helper.
- Integration role: guards user-facing error-string table quality and ambiguity.
- Risks: locale/environment interference mitigated by forcing `"C"` locale and unsetting `LANGUAGE`.
- Study notes: base harness reused by `strerror_r` and `strerror_l` variants.

### `tst-strerror_l-strings.c`
- Purpose: Reuses base strerror-uniqueness harness for `strerror_l`.
- Important symbols/configuration: `wrap_strerror_l` with cached `locale_t`.
- Dependencies: `newlocale`, `strerror_l`, included base test file.
- Integration role: locale-specific variant coverage.
- Risks: minimal.
- Study notes: elegant wrapper injection pattern.

### `tst-strerror_r-strings.c`
- Purpose: Reuses base harness for GNU `strerror_r`, including return-pointer semantics checks.
- Important symbols/configuration: verifies unknown errors use caller buffer; known errors may return static strings.
- Dependencies: GNU `strerror_r`.
- Integration role: API contract coverage beyond string uniqueness.
- Risks: assumes GNU semantics (not POSIX int-return variant).
- Study notes: captures subtle but important pointer behavior contract.

### `tst-strerrordesc_np-strings.c`
- Purpose: Ensures `strerrordesc_np` known descriptions are unique and returns `NULL` for out-of-range errors.
- Important symbols/configuration: skips unused known slots where return may be `NULL`, filters out “Unknown error” strings.
- Dependencies: internal errlist mapping and uniqueness helper.
- Integration role: quality check for non-portable description API.
- Risks: sparse error-map entries mean partial set uniqueness.
- Study notes: complements `strerror` tests by focusing on exact descriptor table.

### `tst-strsignal-strings.c`
- Purpose: Tests uniqueness and categorization of `strsignal` output across `-128..128`.
- Important symbols/configuration: validates known range `1..31`, unknown ranges, and realtime signal prefix behavior.
- Dependencies: locale controls and signal constants.
- Integration role: signal-string table quality and classification correctness.
- Risks: assumptions tied to Linux signal-number conventions in this range.
- Study notes: checks both uniqueness and class-specific prefixes.

### `tst-sync_file_range.c`
- Purpose: Basic argument-validation and smoke tests for `sync_file_range`.
- Important symbols/configuration: invalid fd/fifo/flags/offset/nbytes cases with expected errno, successful basic and large-offset calls.
- Dependencies: temp file + fifo setup, LFS (`_FILE_OFFSET_BITS 64`).
- Integration role: syscall wrapper correctness for error mapping and large-offset path.
- Risks: uses `mktemp` (test-only context) and filesystem-specific errno on fifo.
- Study notes: emphasizes API contract checks over actual I/O flushing effects.

### `tst-syscall-list.sh`
- Purpose: Shell-based consistency checker between architecture syscall-number list and global syscall-name list.
- Important symbols/configuration: compares `LINUX_VERSION_CODE` vs `__GLIBC_LINUX_VERSION_CODE`, requires `getpid/getxpid`, uses `comm` diffs.
- Dependencies: `gawk`, coreutils (`sort`, `comm`, `mktemp`), generated macro/list files.
- Integration role: build-time integrity gate for syscall metadata maintenance.
- Risks: kernel newer than glibc downgrades some mismatches to warnings by design.
- Study notes: concise policy script encoding when missing syscall names are fatal vs tolerated.

