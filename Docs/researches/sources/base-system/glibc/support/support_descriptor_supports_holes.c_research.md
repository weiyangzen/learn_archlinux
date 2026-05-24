# Research: sources/base-system/glibc/support/support_descriptor_supports_holes.c

Source group: `group-002613-f274a4c875b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/support/Depend`
- **Purpose:** Declares subdir dependency on `elf`.
- **Integration:** Ensures `support` build/test artifacts can reference ELF-side objects (e.g., loader/static stubs).
- **Study note:** Minimal but important for build ordering correctness.

### `sources/base-system/glibc/support/Makefile`
- **Purpose:** Build recipe for non-installed `libsupport` and support test binaries.
- **Important symbols/config:** `libsupport-routines` (large utility surface), `extra-libs-noinstall`, time64 CFLAGS overrides, `LINKS_DSO_PROGRAM` C/C++ variant logic, conditional `-lselinux/-laudit/-lcap`, `tests`/`tests-special`.
- **Dependencies/integration:** Pulls `../Makeconfig` + `../Rules`; links against `elf/static-stubs.o`; coordinates container helper binaries and resolver-related tests.
- **Risks/study notes:** Large routine list means ABI-like coupling inside tests; per-file CFLAGS (time64/path constants) are easy to regress.

### `sources/base-system/glibc/support/README`
- **Purpose:** Documents `support/` as test/build-only infrastructure, not installed libc API.
- **Key points:** Error-checking wrapper policy (`support.h`, `xsignal.h`, `xthread.h`, `xtime.h`), C90 constraint for `support.h`, test-driver entry points.
- **Integration:** Sets contributor expectations for adding helpers and tests.

### `sources/base-system/glibc/support/README-testing.c`
- **Purpose:** Minimal template showing `do_test` + inclusion of `support/test-driver.c`.
- **Integration:** Demonstrates expected test harness contract.
- **Study note:** Useful as canonical “smallest valid glibc test”.

### `sources/base-system/glibc/support/blob_repeat.c`
- **Purpose:** Allocates repeated data blobs, optimizing large repeats via alias `mmap` mappings.
- **Important symbols:** `maximum_small_size`, `minimum_stride_size`, `allocate_malloc`, `allocate_big`, `support_blob_repeat_allocate(_shared)`, `support_blob_repeat_free`.
- **Dependencies/integration:** Uses `x*` wrappers, `test_dir`, temp file backing, `mmap/MAP_FIXED`, optional shared COW behavior for memory-stress tests.
- **Risks/study notes:** Complex VM semantics (`MAP_FIXED`, `MAP_NORESERVE`, shared aliasing) can be platform-sensitive; overflow and page-size math are critical.

### `sources/base-system/glibc/support/blob_repeat.h`
- **Purpose:** Public test API for repeated-blob allocation/free.
- **Important symbols:** `struct support_blob_repeat {start,size,use_malloc}`, shared vs private allocation variants.
- **Integration:** Consumed by tests needing large patterned writable memory with optional alias-sharing.
- **Risk note:** Shared variant intentionally allows cross-region write alias effects.

### `sources/base-system/glibc/support/capture_subprocess.h`
- **Purpose:** API to run subprocesses and capture stdout/stderr/status.
- **Important symbols:** `struct support_capture_subprocess`, capture/cleanup functions, SGID self-subprogram helper, `support_capture_subprocess_check`, allow flags.
- **Integration:** Central utility for behavior/assertion tests involving process output.
- **Risk note:** Callers must free captured buffers with provided free helper.

### `sources/base-system/glibc/support/check.c`
- **Purpose:** Core failure-printing helpers used by test macros.
- **Important symbols:** `support_print_failure_impl`, `support_exit_failure_impl`, internal `print_failure`.
- **Integration:** Bridges macros in `check.h` to failure accounting (`support_record_failure`) and process exit behavior.
- **Risk note:** Prints to stdout intentionally (tests expect this channel).

### `sources/base-system/glibc/support/check.h`
- **Purpose:** Main assertion/reporting macro layer for glibc tests.
- **Important symbols:** `FAIL*`, `TEST_VERIFY*`, `TEST_COMPARE*`, blob/string compare macros, failure-recording APIs.
- **Integration:** Widely included across support and tests; relies on GNU statement expressions and static assertions.
- **Risks/study notes:** Strong type guards in `TEST_COMPARE`; not portable outside GNU toolchain assumptions.

### `sources/base-system/glibc/support/check_addrinfo.c`
- **Purpose:** Adapter to compare `addrinfo` via formatted string.
- **Integration:** `support_format_addrinfo` + `support_check_nss`.
- **Study note:** Pattern repeated across many `check_*` files.

### `sources/base-system/glibc/support/check_aliasent.c`
- **Purpose:** Compare `aliasent` results against expected formatted output.
- **Integration:** `support_format_aliasent` + `support_check_nss`.
- **Risk note:** Correctness depends on formatter behavior for null/error cases.

### `sources/base-system/glibc/support/check_dns_packet.c`
- **Purpose:** Compares raw DNS packet bytes using human-readable formatting.
- **Integration:** `support_format_dns_packet` + NSS check helper.
- **Study note:** Useful for resolver wire-format tests.

### `sources/base-system/glibc/support/check_ether_addr.c`
- **Purpose:** Compare `ether_addr` structures via formatter output.
- **Integration:** `support_format_ether_addr` + `support_check_nss`.

### `sources/base-system/glibc/support/check_group.c`
- **Purpose:** Compare `group` entries against expected text.
- **Integration:** `support_format_group` + `support_check_nss`.

### `sources/base-system/glibc/support/check_hostent.c`
- **Purpose:** Compare `hostent` data against expected text snapshot.
- **Integration:** `support_format_hostent` + `support_check_nss`.

### `sources/base-system/glibc/support/check_mem_access.h`
- **Purpose:** Declares probe to verify memory read/write accessibility by fault observation.
- **Important symbols:** `bool check_mem_access(const void*, bool write)`.
- **Risk note:** Explicitly non-thread-safe due to SIGSEGV/SIGBUS handler manipulation.

### `sources/base-system/glibc/support/check_netent.c`
- **Purpose:** Compare `netent` values via formatter + NSS diff helper.
- **Integration:** Mirrors other `check_*ent` adapters.

### `sources/base-system/glibc/support/check_nss.h`
- **Purpose:** Declares NSS/DNS comparison helpers for multiple libc structs.
- **Important symbols:** `check_*` family + `support_check_nss`.
- **Integration:** Central header unifying formatter-to-assertion workflow.

### `sources/base-system/glibc/support/check_passwd.c`
- **Purpose:** Compare `passwd` results via textual normalization.
- **Integration:** `support_format_passwd` + `support_check_nss`.

### `sources/base-system/glibc/support/check_protoent.c`
- **Purpose:** Compare `protoent` results.
- **Integration:** Formatter + common NSS checker.

### `sources/base-system/glibc/support/check_rpcent.c`
- **Purpose:** Compare `rpcent` results.
- **Integration:** Formatter + common NSS checker.

### `sources/base-system/glibc/support/check_servent.c`
- **Purpose:** Compare `servent` results.
- **Integration:** Formatter + common NSS checker.

### `sources/base-system/glibc/support/check_sgrp.c`
- **Purpose:** Compare `sgrp` results.
- **Integration:** Formatter + common NSS checker.

### `sources/base-system/glibc/support/check_spwd.c`
- **Purpose:** Compare `spwd` results.
- **Integration:** Formatter + common NSS checker.

### `sources/base-system/glibc/support/delayed_exit.c`
- **Purpose:** Schedules delayed `exit`/`_exit` from detached thread.
- **Important symbols:** `delayed_exit`, `delayed__exit`, thread request struct.
- **Dependencies/integration:** `xpthread_*`, `nanosleep`, signal-mask handling for thread creation.
- **Risk note:** Process-global exit side effects; intended for timeout/supervisor-style tests.

### `sources/base-system/glibc/support/descriptors.h`
- **Purpose:** API for snapshotting/checking open file descriptors.
- **Important symbols:** opaque `support_descriptors` + list/dump/check functions.
- **Integration:** Leak/regression checks across test phases.

### `sources/base-system/glibc/support/dtotimespec-time64.c`
- **Purpose:** Generates time64 variant of `dtotimespec` when `__TIMESIZE != 64`.
- **Integration:** Macro-remaps names then includes shared implementation file.
- **Study note:** Classic glibc dual-ABI pattern.

### `sources/base-system/glibc/support/dtotimespec.c`
- **Purpose:** Converts `double` seconds to `timespec`, rounding toward +infinity with saturation.
- **Important symbols:** `dtotimespec`, `make_timespec`, `TIMESPEC_HZ`.
- **Risk note:** Floating-point edge cases and overflow guards are key to deterministic timing tests.

### `sources/base-system/glibc/support/echo-container.c`
- **Purpose:** Minimal `/bin/echo` replacement for containerized tests.
- **Integration:** Built as helper binary from Makefile.
- **Study note:** Intentionally tiny behavior surface.

### `sources/base-system/glibc/support/file_contents.h`
- **Purpose:** File-content compare APIs and assertion macros.
- **Important symbols:** byte/string compare for open path and file path cases; `TEST_COMPARE_FILE_STRING`.
- **Integration:** Used in filesystem behavior tests.

### `sources/base-system/glibc/support/format_nss.h`
- **Purpose:** Declares formatters that normalize NSS/DNS structs into deterministic text.
- **Integration:** Feeds `check_nss` comparison pipeline.
- **Risk note:** Formatter output is effectively a test contract.

### `sources/base-system/glibc/support/fuse.h`
- **Purpose:** Full helper API for FUSE-backed filesystem testing.
- **Important symbols:** init/mount/unmount, request iteration (`support_fuse_next`), cast macros, reply builders, directory stream helpers.
- **Dependencies/integration:** Uses bundled Linux FUSE UAPI types; designed for callback-driven emulated filesystem behavior in tests.
- **Risks/study notes:** Protocol/version compatibility and request/reply ordering are delicate; API expects strict call sequencing.

### `sources/base-system/glibc/support/ignore_stderr.c`
- **Purpose:** Redirects stderr to `/dev/null` and sets `LIBC_FATAL_STDERR_`.
- **Integration:** Used by fortify/abort-path tests to suppress noisy diagnostics.
- **Risk note:** Alters process-global I/O state/environment.

### `sources/base-system/glibc/support/links-dso-program-c.c`
- **Purpose:** Force linkage against DSOs (libgcc_s, optional selinux, etc.) so testroot copies them.
- **Integration:** Never executed; scanned for runtime deps.
- **Study note:** Uses anti-optimization tricks (`cleanup`, `dladdr`) intentionally.

### `sources/base-system/glibc/support/links-dso-program.cc`
- **Purpose:** C++ variant of DSO dependency marker program.
- **Integration:** Used when C++ compiler is present to pull `libstdc++` and optional selinux deps.
- **Risk note:** Build-system-only artifact, not runtime logic.

### `sources/base-system/glibc/support/namespace.h`
- **Purpose:** APIs for test isolation via user/net/mount namespaces and chroot helpers.
- **Important symbols:** `support_become_root`, `support_enter_*_namespace`, `support_isolate_in_subprocess`, `support_chroot_*` structs/functions.
- **Integration:** Shared foundation for resolver/container/privileged tests.
- **Risk note:** Behavior depends heavily on kernel features and privileges.

### `sources/base-system/glibc/support/next_to_fault.c`
- **Purpose:** Allocates buffers adjacent to `PROT_NONE` guard pages for overrun/underrun testing.
- **Important symbols:** `support_next_to_fault_allocate(_before)`, free helper.
- **Dependencies/integration:** `xmmap/xmprotect`, page-size alignment.
- **Risk note:** Relies on precise virtual memory layout semantics.

### `sources/base-system/glibc/support/next_to_fault.h`
- **Purpose:** Declares guard-page allocation API and region metadata struct.
- **Integration:** Used by memory-safety-oriented tests.

### `sources/base-system/glibc/support/nscd_test.h`
- **Purpose:** Declares helpers to manage `nscd` lifecycle/config in tests.
- **Integration:** Assumes containerized root context with `su` directive.
- **Risk note:** External daemon/process orchestration can be flaky without strict environment prep.

### `sources/base-system/glibc/support/oom_error.c`
- **Purpose:** Standard out-of-memory fatal reporter (`printf` + `exit(1)`).
- **Integration:** Used by allocation wrappers/helpers for consistent diagnostics.

### `sources/base-system/glibc/support/process_state.h`
- **Purpose:** Declares polling APIs for process/thread state transitions.
- **Important symbols:** `enum support_process_state`, `support_process_state_wait`, `support_thread_state_wait`.
- **Risk note:** Thread-state wait warns about TID reuse hazards.

### `sources/base-system/glibc/support/readdir.h`
- **Purpose:** Unifies `readdir`/`readdir64`/`_r` variant testing through one interface.
- **Important symbols:** `support_dirent`, `support_readdir_op`, capability/width query helpers, `support_readdir`.
- **Integration:** Enables cross-ABI and compatibility-path validation.
- **Risk note:** `_r` variants have name-length limitations; API documents this.

### `sources/base-system/glibc/support/resolv_response_context_duplicate.c`
- **Purpose:** Deep-copy resolver response callback context.
- **Integration:** Supports delayed/reordered async response test patterns.
- **Risk note:** Copies query/client buffers; callers must free via paired function.

### `sources/base-system/glibc/support/resolv_response_context_free.c`
- **Purpose:** Frees deep-copied resolver context.
- **Integration:** Pair for duplication helper; frees nested buffers then struct.

### `sources/base-system/glibc/support/resolv_test.c`
- **Purpose:** Large DNS test framework: in-process UDP/TCP DNS servers + libresolv redirection + packet builder.
- **Important symbols/config:** `resolv_response_builder` API internals, query parsing (`parse_query`), server thread models (`single_thread_udp` vs per-server), `_res` rewriting, namespace/NSS init.
- **Dependencies/integration:** Uses `__nss_configure_lookup`, `_res`, `res_init/res_close`, `xsocket/xthread` wrappers, namespace helpers; central to resolver/NSS DNS tests.
- **Risks/study notes:** High complexity and concurrency; subtle lifecycle issues (commented TODO for detached TCP client tracking), protocol parsing strictness, and global resolver state mutation.

### `sources/base-system/glibc/support/resolv_test.h`
- **Purpose:** Public API for resolver redirection and DNS response construction.
- **Important symbols:** `resolv_redirect_config`, `resolv_response_context`, `resolv_response_builder` ops, start/end lifecycle.
- **Integration:** Contracts used by tests to inject DNS behavior deterministically.
- **Risk note:** Global side effects on NSS and `_res` unless `disable_redirect` is used.

### `sources/base-system/glibc/support/run_diff.h`
- **Purpose:** Declares helper to diff two strings via system `diff`.
- **Integration:** Used by mismatch reporters (notably NSS comparators) for readable failure output.

### `sources/base-system/glibc/support/set_fortify_handler.c`
- **Purpose:** Installs SIGABRT handler for fortify tests and silences stderr.
- **Integration:** Uses `sigaction` + `ignore_stderr`.
- **Risk note:** Process-global signal/I/O mutation.

### `sources/base-system/glibc/support/shell-container.c`
- **Purpose:** Minimal shell emulator for container tests (`-c` and script mode, simple builtins/redirection).
- **Important symbols:** builtins (`true/echo/cp/exit/kill/sleep`), simple tokenizer, `run_command_array`, `run_script`.
- **Dependencies/integration:** Uses support helpers (`support_copy_file_range`, `dtotimespec`, `xmalloc`) and host `fork/exec`.
- **Risks/study notes:** Intentionally incomplete parser; notable oddity: input redirection `<` opens with write flags (`O_WRONLY|O_CREAT|O_TRUNC`), likely bug-prone.

### `sources/base-system/glibc/support/subprocess.h`
- **Purpose:** Subprocess spawn/capture lifecycle API and spawn-wrap abstraction.
- **Important symbols:** `support_subprocess` struct, fork/spawn helpers, wait/terminate, `support_spawn_wrap`.
- **Integration:** Foundation for capture helpers and test execution under built glibc runtime linker env.

### `sources/base-system/glibc/support/support-open-dev-null-range.c`
- **Purpose:** Obtains contiguous range of `/dev/null` FDs, handling collisions and `RLIMIT_NOFILE`.
- **Important symbols:** `support_open_dev_null_range`, internal range tracking, `increase_nofile`.
- **Integration:** Useful for FD-number-sensitive tests.
- **Risk note:** Raises soft FD limit and opens many descriptors; side effects should be scoped in tests.

### `sources/base-system/glibc/support/support.h`
- **Purpose:** Core C90-compatible support API surface for tests.
- **Important symbols/config:** memory/x* wrappers, path-prefix globals, copy/time64/stat/select/socket/timer helpers, shared-memory allocation, OOM acceptance toggle.
- **Integration:** Most support sources and tests depend on this header.
- **Risks/study notes:** Mixes utility APIs with global configuration contracts; C90 restriction influences API shape and header layering.

### `sources/base-system/glibc/support/support_become_root.c`
- **Purpose:** Attempts privilege escalation for tests via user namespace mapping or `setuid(0)`.
- **Important symbols:** `setup_uid_gid_mapping`, `support_become_root`.
- **Dependencies/integration:** `/proc/self/{uid_map,gid_map,setgroups}`, `unshare(CLONE_NEWUSER|CLONE_NEWNS)`.
- **Risk note:** Kernel-policy dependent; produces warnings instead of hard failure in non-supported envs.

### `sources/base-system/glibc/support/support_can_chroot.c`
- **Purpose:** Probes whether process can `chroot`, without mutating caller root (subprocess probe).
- **Integration:** Uses shared memory + `support_isolate_in_subprocess`; one-time warning behavior.
- **Risk note:** Environment-sensitive and privilege-sensitive.

### `sources/base-system/glibc/support/support_capture_subprocess.c`
- **Purpose:** Implements subprocess output capture and SGID self-subprogram execution path.
- **Important symbols:** polling `transfer`, `support_capture_subprocess(_subprogram)`, `support_capture_subprogram_self_sgid`.
- **Dependencies/integration:** Builds on `subprocess.h`, `xmemstream`, temp files, group DB parsing.
- **Risks/study notes:** SGID flow is complex and environment-dependent (`/proc/self/exe`, group availability).

### `sources/base-system/glibc/support/support_capture_subprocess_check.c`
- **Purpose:** Validates captured subprocess status/output against expectations.
- **Important symbols:** allow flag checks, status decode/printing helpers.
- **Integration:** Standard assertion layer for subprocess-oriented tests.
- **Risk note:** Emits detailed diagnostics but does not itself free captured buffers.

### `sources/base-system/glibc/support/support_check_nss.c`
- **Purpose:** Shared mismatch reporter for formatted NSS/DNS comparisons.
- **Integration:** Called by all `check_*` adapters; uses `support_run_diff`.
- **Risk note:** Always frees `actual`; callers must pass heap-managed formatter output.

### `sources/base-system/glibc/support/support_check_stat_fd.c`
- **Purpose:** Uniform fatal-on-error checker for fd-based stat calls.
- **Integration:** Keeps stat error messaging consistent in tests.

### `sources/base-system/glibc/support/support_check_stat_path.c`
- **Purpose:** Uniform fatal-on-error checker for path-based stat calls.
- **Integration:** Mirrors fd checker with pathname diagnostics.

### `sources/base-system/glibc/support/support_chroot.c`
- **Purpose:** Creates test chroot directory tree and selected config files.
- **Important symbols:** `support_chroot_create/free`, internal `write_file`.
- **Dependencies/integration:** temp file tracking + `support_write_file_string`; used by resolver tests.
- **Risk note:** Creates filesystem artifacts; relies on cleanup tracking.

### `sources/base-system/glibc/support/support_compare_file_bytes.c`
- **Purpose:** Compares open-file bytes to expected payload and enforces EOF.
- **Integration:** Backend for file content assertion helpers.
- **Risk note:** Consumes stream position.

### `sources/base-system/glibc/support/support_compare_file_string.c`
- **Purpose:** String wrapper over byte-compare helper.
- **Integration:** Used by `TEST_COMPARE_FILE_STRING` path.

### `sources/base-system/glibc/support/support_copy_file.c`
- **Purpose:** Path-based file copy with mode preservation.
- **Integration:** Uses `support_copy_file_range`; fatal on partial copy/errors.
- **Risk note:** Assumes regular-file semantics and exact byte-count copy.

### `sources/base-system/glibc/support/support_copy_file_range.c`
- **Purpose:** Portable-ish copy fallback around `read/pread` + `write/pwrite`, with offset semantics.
- **Important symbols:** `support_copy_file_range` validating flags, file kinds, `O_APPEND`, partial-progress behavior.
- **Integration:** Used by `support_copy_file` and shell `cp` builtin.
- **Risks/study notes:** Implements nuanced error recovery (rewind over-read); key behavior for cross-device copies.

### `sources/base-system/glibc/support/support_create_timer.c`
- **Purpose:** Creates/deletes SIGALRM-based POSIX timers for tests.
- **Important symbols:** `support_create_timer`, `support_delete_timer`.
- **Integration:** Wrapper around `timer_create/timer_settime`, with optional callback install via `sigaction`.
- **Risk note:** Global SIGALRM handler mutation.

### `sources/base-system/glibc/support/support_descriptor_supports_holes.c`
- **Purpose:** Heuristically detects sparse-file hole support for a descriptor.
- **Important symbols:** fixed `write_offset`, `block_headroom`, block-count comparisons, fsync checkpoints.
- **Integration:** Used for filesystem capability gating.
- **Risk note:** Heuristic may vary by FS/delayed allocation behavior.

### `sources/base-system/glibc/support/support_descriptors.c`
- **Purpose:** Captures and diffs `/proc/self/fd` state to detect descriptor leaks/changes.
- **Important symbols:** dynamic descriptor list, `support_descriptors_list/dump/check`.
- **Dependencies/integration:** `/proc/self/fd`, `readlink`, `fstat64`, merge-join diff logic.
- **Risks/study notes:** Linux `/proc` dependent; catches not just opens/closes but target/dev/inode changes.

### `sources/base-system/glibc/support/support_enter_mount_namespace.c`
- **Purpose:** Enters mount namespace and makes `/` private.
- **Integration:** Supports filesystem-isolated tests.
- **Risk note:** Warns/fails softly when kernel features unavailable.

### `sources/base-system/glibc/support/support_enter_network_namespace.c`
- **Purpose:** Enters UTS/net namespaces, brings loopback up, tracks UTS success.
- **Important symbols:** `support_enter_network_namespace`, `support_in_uts_namespace`.
- **Dependencies/integration:** `unshare`, `ioctl` on `lo` interface.
- **Risk note:** Assumes loopback manipulation permissions; isolation warnings may indicate partial setup.

### `sources/base-system/glibc/support/support_format_address_family.c`
- **Purpose:** Formats address family constants into readable tokens.
- **Integration:** Used by higher-level NSS formatters for diagnostics.

### `sources/base-system/glibc/support/support_format_addrinfo.c`
- **Purpose:** Rich formatter for `getaddrinfo` outputs/errors.
- **Important symbols:** flag/canonname consistency checks, per-record formatting, family-specific decoding.
- **Integration:** Feeds `check_addrinfo` expected-text comparisons.
- **Risk note:** Encodes ordering/consistency assumptions (flags and canonname across list entries).

### `sources/base-system/glibc/support/support_format_aliasent.c`
- **Purpose:** Formats `aliasent` structs.
- **Integration:** Used by `check_aliasent`.
- **Risk note:** Null-path appears buggy: `if (e == NULL) xasprintf(...)` lacks `return`, so dereference likely occurs.

### `sources/base-system/glibc/support/support_format_dns_packet.c`
- **Purpose:** Parses DNS packet bytes into test-friendly textual summary.
- **Important symbols:** incremental buffer extractors, `dn_expand` name parsing, selective RR rendering.
- **Integration:** Enables stable diffs for resolver packet checks.
- **Risk note:** Focused on specific query/record types; unsupported/malformed paths intentionally report errors.

### `sources/base-system/glibc/support/support_format_ether_addr.c`
- **Purpose:** Formats Ethernet MAC address structures or errno-based error text.
- **Integration:** Used by `check_ether_addr`.

### `sources/base-system/glibc/support/support_format_group.c`
- **Purpose:** Formats `group` entries including member list.
- **Integration:** Used in NSS group-related tests.

### `sources/base-system/glibc/support/support_format_herrno.c`
- **Purpose:** Maps `h_errno` values to symbolic strings.
- **Integration:** Shared by host/net formatter error paths.
- **Risk note:** Unknown values rendered explicitly as invalid.

### `sources/base-system/glibc/support/support_format_hostent.c`
- **Purpose:** Formats `hostent` structures with aliases/addresses and validation notes.
- **Integration:** Used by host lookup checks.
- **Risk note:** Reports `h_length`/family mismatches, aiding ABI/behavior debugging.

### `sources/base-system/glibc/support/support_format_netent.c`
- **Purpose:** Formats `netent` results, including aliases and network value.
- **Integration:** Used by netdb lookup tests.
- **Study note:** Emits `h_errno`-based error text for null results.

### `sources/base-system/glibc/support/support_format_passwd.c`
- **Purpose:** Formats `passwd` entries with canonical field dump.
- **Integration:** Used by passwd NSS checks.

### `sources/base-system/glibc/support/support_format_protoent.c`
- **Purpose:** Formats `protoent` entries.
- **Integration:** Used by protocol database tests.

### `sources/base-system/glibc/support/support_format_rpcent.c`
- **Purpose:** Formats `rpcent` entries (RPC netdb).
- **Integration:** Used by RPC NSS tests.

### `sources/base-system/glibc/support/support_format_servent.c`
- **Purpose:** Formats `servent` entries with decoded port/proto.
- **Integration:** Used by services database tests.

