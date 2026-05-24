# Research: sources/base-system/systemd/src/test/test-reread-partition-table-manual.c

Source group: `group-008857-ce00e31ffd31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/base-system/systemd/src/test/test-pretty-print.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-pretty-print.c)
- **Purpose:** Exercises terminal-facing pretty-print helpers (`draw_cylon`, URL formatting, file cat rendering, colored marks, separators).
- **Key symbols/config:** `CYLON_WIDTH`, `CYLON_BUFFER_EXTRA`, `log_show_color()` toggling, `cat_files()` behavior on missing file and masked file (`/dev/null` symlink).
- **Dependencies:** `pretty-print.h`, `path-util.h`, `tmpfile-util.h`, `rm-rf.h`, test macros from `tests.h`.
- **Integration role:** Verifies user-visible CLI output helpers used broadly by systemd tools.
- **Risks/study notes:** Global log color state is mutated/restored; output assertions are mostly success-path and length checks (not full content snapshots).

### FILE: [sources/base-system/systemd/src/test/test-printf.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-printf.c)
- **Purpose:** Validates glibc `parse_printf_format()` interpretation across integer/float/string/pointer formats.
- **Key symbols/config:** `test_parse_printf_format_one()`, `PA_*` flags, arch-dependent tables gated by `ULLONG_MAX`, `UINTMAX_MAX`, `SIZE_MAX`.
- **Dependencies:** `<printf.h>`, `memory-util.h` (`memcmp_nn`), `strv.h`/`strjoin`, `tests.h`.
- **Integration role:** Guards correctness assumptions for format-string argument typing logic.
- **Risks/study notes:** libc-specific behavior; expectations vary with platform integer widths.

### FILE: [sources/base-system/systemd/src/test/test-prioq.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-prioq.c)
- **Purpose:** Tests priority queue ordering/removal semantics for scalar and struct payloads.
- **Key symbols/config:** `Prioq`, `prioq_put/remove/pop/peek_by_index`, `PRIOQ_FOREACH_ITEM`, custom hash ops via `DEFINE_PRIVATE_HASH_OPS`.
- **Dependencies:** `prioq.h`, `set.h`, `siphash24.h`, `sort-util.h`, allocation helpers.
- **Integration role:** Ensures core container behavior for scheduler-like and ordered-work code paths.
- **Risks/study notes:** Uses deterministic `srand(0)` but still stress-like (`SET_SIZE=4096`); relies on caller-managed lifetime for struct entries.

### FILE: [sources/base-system/systemd/src/test/test-proc-cmdline.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-proc-cmdline.c)
- **Purpose:** Comprehensive parser tests for kernel cmdline reading, tokenization, key lookup, bool parsing, and PID1 arg filtering.
- **Key symbols/config:** `SYSTEMD_PROC_CMDLINE` override, flags (`PROC_CMDLINE_STRIP_RD_PREFIX`, `PROC_CMDLINE_VALUE_OPTIONAL`, `PROC_CMDLINE_TRUE_WHEN_MISSING`), `proc_cmdline_filter_pid1_args()`.
- **Dependencies:** `proc-cmdline.h`, `initrd-util.h`, `strv`/nulstr helpers, `errno-util.h`.
- **Integration role:** Protects boot-argument handling used by early boot and manager behavior.
- **Risks/study notes:** Behavior branches on `in_initrd()`, quoting, dash/underscore equivalence, and runtime `/proc/cmdline` readability (intro skip path).

### FILE: [sources/base-system/systemd/src/test/test-process-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-process-util.c)
- **Purpose:** Large coverage suite for process/pid/pidref helpers, cmdline formatting, priority/oom/personality, thread counting, namespace/reaper logic, rootfs comparisons, pidfd IDs.
- **Key symbols/config:** `pid_get_cmdline*`, `getpid_cached`, `pidref_safe_fork`, `setpriority_closest`, `pidref_from_same_root_fs`, many `PROCESS_CMDLINE_*` flags.
- **Dependencies:** Broad: `process-util.h`, `pidref.h`, `pidfd-util.h`, `namespace-util.h`, `ioprio-util.h`, `procfs-util.h`, `rlimit-util.h`, threading/syscalls.
- **Integration role:** Core regression net for low-level process abstractions used across manager and tools.
- **Risks/study notes:** Many privilege/env gates (root, namespaces, valgrind, container); timing/asynchrony-sensitive checks (threads via `/proc`) can be weakly asserted.

### FILE: [sources/base-system/systemd/src/test/test-procfs-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-procfs-util.c)
- **Purpose:** Verifies procfs utility reads (CPU/memory/tasks) and task-limit set/get flows.
- **Key symbols/config:** `procfs_cpu_get_usage`, `procfs_memory_get_used`, `procfs_tasks_set_limit`, `procfs_get_pid_max`, `procfs_get_threads_max`.
- **Dependencies:** `procfs-util.h`, `format-util.h`, `time-util.h`, `errno-util.h`.
- **Integration role:** Ensures runtime introspection and tunable-limit helpers behave predictably.
- **Risks/study notes:** Mutates global task limits; skips on missing proc nodes or privilege/write refusal.

### FILE: [sources/base-system/systemd/src/test/test-progress-bar.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-progress-bar.c)
- **Purpose:** Manual/visual exercise of progress bar rendering and clearing.
- **Key symbols/config:** `draw_progress_bar`, `draw_progress_barf`, `clear_progress_bar`, randomized sleep delays.
- **Dependencies:** `pretty-print.h`, `random-util.h`, `process-util.h`, `time-util.h`.
- **Integration role:** Checks UX helpers for incremental progress output.
- **Risks/study notes:** Output-oriented; not deterministic timing; mostly no hard assertions.

### FILE: [sources/base-system/systemd/src/test/test-psi-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-psi-util.c)
- **Purpose:** Validates resource pressure file parser against malformed/duplicate/extra fields and valid lines.
- **Key symbols/config:** `read_resource_pressure`, `PRESSURE_TYPE_SOME/FULL`, `ResourcePressure`, `LOADAVG_*` macros.
- **Dependencies:** `psi-util.h`, `fileio.h`, temp file helpers.
- **Integration role:** Protects PSI parsing used for pressure-aware behavior.
- **Risks/study notes:** Root-only gate; parser intentionally tolerates unknown fields but rejects duplicates/invalid syntax.

### FILE: [sources/base-system/systemd/src/test/test-qmp-client-qemu.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-qmp-client-qemu.c)
- **Purpose:** Real integration tests of QMP client against launched QEMU instance.
- **Key symbols/config:** `start_qemu()`, async callback `on_test_result`, event-loop wait helper, commands (`query-qmp-schema`, `query-status`, `stop/cont`, `add-fd`, `quit`).
- **Dependencies:** `qmp-client.h`, `sd-event`, `sd-json`, `vmspawn-util.h`, `pidref/process` helpers, AF_UNIX socketpair.
- **Integration role:** Verifies handshake, large-response buffering, command-id correlation, SCM_RIGHTS fd passing.
- **Risks/study notes:** External binary/version dependent (`find_qemu_binary`); skips on unsupported QEMU features.

### FILE: [sources/base-system/systemd/src/test/test-qmp-client.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-qmp-client.c)
- **Purpose:** Unit-style QMP client tests with in-process mock server using fibers.
- **Key symbols/config:** `JsonStream` mock helpers, `QMP_TEST` macro harness, slot lifecycle/cancel tests, error/disconnect paths, fd-passing semantics.
- **Dependencies:** `qmp-client.h`, `json-stream.h`, `sd-event`, `sd-future`, `sd-json`.
- **Integration role:** Fast deterministic validation of protocol plumbing and async API contracts.
- **Risks/study notes:** Mock fidelity vs real QEMU behavior; still strong for client state-machine and callback ownership rules.

### FILE: [sources/base-system/systemd/src/test/test-qrcode-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-qrcode-util.c)
- **Purpose:** Smoke test for QR code output path.
- **Key symbols/config:** `print_qrcode(stdout, header, arg)`, forces colors via `SYSTEMD_COLORS=24bit`.
- **Dependencies:** `qrcode-util.h`, `main-func.h`, `tests.h`.
- **Integration role:** Ensures optional QR rendering path works or cleanly reports unsupported.
- **Risks/study notes:** Terminal capability/environment dependent; mainly manual visual confirmation.

### FILE: [sources/base-system/systemd/src/test/test-random-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-random-util.c)
- **Purpose:** Validates random byte APIs and rough distribution quality for `random_u64_range()`.
- **Key symbols/config:** `TOTAL=100000`, histogram/z² check (`dev_sq < 36`), `crypto_random_bytes` error-checked.
- **Dependencies:** `random-util.h`, `terminal-util.h` (`columns()`), `hexdecoct.h`.
- **Integration role:** Catches catastrophic RNG/range-mapping regressions.
- **Risks/study notes:** Statistical test is probabilistic (loose 6σ threshold), not cryptographic certification.

### FILE: [sources/base-system/systemd/src/test/test-ratelimit.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-ratelimit.c)
- **Purpose:** Tests token-bucket-like rate limiting and dropped-count accounting.
- **Key symbols/config:** `RateLimit { interval=1s, burst=10 }`, `ratelimit_below`, `ratelimit_num_dropped`.
- **Dependencies:** `ratelimit.h`, `time-util.h`.
- **Integration role:** Protects log/event throttling behavior.
- **Risks/study notes:** Uses `sleep(1)` boundaries; possible timing sensitivity on heavily loaded systems.

### FILE: [sources/base-system/systemd/src/test/test-raw-clone.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-raw-clone.c)
- **Purpose:** Verifies `raw_clone()` basic fork-like semantics and invalid flag combination handling.
- **Key symbols/config:** `raw_clone(0)`, `waitpid(...,__WCLONE)`, negative test `CLONE_FS|CLONE_NEWNS`.
- **Dependencies:** `raw-clone.h`, wait/unistd.
- **Integration role:** Ensures low-level clone wrapper contracts and errno expectations.
- **Risks/study notes:** Namespace privilege restrictions explicitly tolerated.

### FILE: [sources/base-system/systemd/src/test/test-recovery-key.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-recovery-key.c)
- **Purpose:** Tests recovery-key generation, modhex decoding, and normalization.
- **Key symbols/config:** `make_recovery_key`, `RECOVERY_KEY_MODHEX_FORMATTED_LENGTH`, `decode_modhex_char`, `normalize_recovery_key`.
- **Dependencies:** `recovery-key.h`, secure erase/free helpers.
- **Integration role:** Validates credential/recovery formatting and parsing safety.
- **Risks/study notes:** Randomness check is uniqueness across 10 samples only; format/charset coverage is good.

### FILE: [sources/base-system/systemd/src/test/test-recurse-dir.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-recurse-dir.c)
- **Purpose:** Compares custom `recurse_dir()` traversal results against `nftw()` on same mount.
- **Key symbols/config:** callback event handling (`RECURSE_DIR_*`), flags `RECURSE_DIR_SORT|ENSURE_TYPE|SAME_MOUNT`, performance timing.
- **Dependencies:** `recurse-dir.h`, `stat-util.h`, `strv.h`, `<ftw.h>`.
- **Integration role:** Regression guard for directory walker correctness and mount/depth behavior.
- **Risks/study notes:** Skips overlayfs due to nftw false mount detection; symlinks intentionally ignored.

### FILE: [sources/base-system/systemd/src/test/test-replace-var.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-replace-var.c)
- **Purpose:** Tests variable replacement and plain substring replacement utilities.
- **Key symbols/config:** `replace_var()` with custom `lookup`, `strreplace()`.
- **Dependencies:** `replace-var.h`, `string-util.h`.
- **Integration role:** Covers templating helpers used in config/text transformations.
- **Risks/study notes:** Narrow single-case assertions; edge cases (escaping/nesting) not covered here.

### FILE: [sources/base-system/systemd/src/test/test-reread-partition-table-manual.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-reread-partition-table-manual.c)
- **Purpose:** Manual CLI utility to invoke partition-table reread on a supplied device node.
- **Key symbols/config:** `reread_partition_table_fd(fd, REREADPT_BSD_LOCK|REREADPT_FORCE_UEVENT)`.
- **Dependencies:** `reread-partition-table.h`, logging/main wrappers.
- **Integration role:** Operator-focused debug tool rather than automated assertion test.
- **Risks/study notes:** Potentially disruptive on real block devices; no sandboxing in code path.

### FILE: [sources/base-system/systemd/src/test/test-reread-partition-table.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-reread-partition-table.c)
- **Purpose:** End-to-end automated test of partition table reread with loopback disk and `sfdisk`.
- **Key symbols/config:** loop setup (`loop_device_make`, `LO_FLAGS_PARTSCAN`), operations Create/Resize/Move/Remove, `REREADPT_FORCE_UEVENT`.
- **Dependencies:** `loop-util.h`, `blockdev-util.h`, `memfd-util.h`, `process-util.h`, `partition_node_of`.
- **Integration role:** Validates kernel/userspace coordination around partition-change detection.
- **Risks/study notes:** Needs `CAP_SYS_ADMIN`, not container/chroot; timing/device-node appearance can vary by environment.

### FILE: [sources/base-system/systemd/src/test/test-rlimit-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-rlimit-util.c)
- **Purpose:** Tests rlimit parsing/formatting, name mapping, closest-setting logic, and cross-process reads.
- **Key symbols/config:** `rlimit_parse/format`, `rlimit_from_string(_harder)`, `setrlimit_closest`, `pid_getrlimit`.
- **Dependencies:** `rlimit-util.h`, `process-util.h`, capability/user helpers.
- **Integration role:** Protects unit/config parsing paths and runtime limit adjustment behavior.
- **Risks/study notes:** Includes privilege drops and valgrind-specific exception for `RLIMIT_NOFILE`.

### FILE: [sources/base-system/systemd/src/test/test-rm-rf.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-rm-rf.c)
- **Purpose:** Verifies `rm_rf` behavior under restrictive permissions and chmod-assisted deletion modes.
- **Key symbols/config:** flags `REMOVE_CHMOD`, `REMOVE_CHMOD_RESTORE`, `REMOVE_ONLY_DIRECTORIES`, `REMOVE_ROOT`.
- **Dependencies:** `rm-rf.h`, capability/process/userns helpers, tmpdir creation.
- **Integration role:** Ensures robust cleanup semantics for difficult filesystem permission states.
- **Risks/study notes:** Privilege-sensitive; intentionally manipulates real `/tmp` trees and mode restoration expectations.

### FILE: [sources/base-system/systemd/src/test/test-sbat.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sbat.c)
- **Purpose:** Logs SBAT section text macros for boot/stub builds.
- **Key symbols/config:** `SBAT_BOOT_SECTION_TEXT`, `SBAT_STUB_SECTION_TEXT`, `SBAT_DISTRO`.
- **Dependencies:** `efi-config.h`, `sbat.h`.
- **Integration role:** Build/config visibility check for Secure Boot metadata content.
- **Risks/study notes:** No assertions besides compilation/config presence; mostly diagnostic output.

### FILE: [sources/base-system/systemd/src/test/test-sched-prio.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sched-prio.c)
- **Purpose:** Validates service unit parsing for CPU scheduling policy/priority combinations.
- **Key symbols/config:** manager test environment, unit fixtures (`sched_*` services), expected `exec_context.cpu_sched_*`.
- **Dependencies:** manager/unit internals (`manager.h`, `all-units.h`), fake runtime dir setup.
- **Integration role:** Ensures scheduler config normalization/defaulting in unit loading logic.
- **Risks/study notes:** Depends on testdata fixtures and cgroup availability (`enter_cgroup_subroot`).

### FILE: [sources/base-system/systemd/src/test/test-seccomp.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-seccomp.c)
- **Purpose:** Broad seccomp utility suite: parsing rules, syscall sets, namespace/arch/family restrictions, memory W^X, suid/sgid blocking, sync suppression, personality locking.
- **Key symbols/config:** `CHECK_SECCOMP` gate, many `seccomp_*` helpers, `SYSCALL_FILTER_SET_*`, arch-conditional macros and syscall-number guards.
- **Dependencies:** `seccomp-util.h`, raw syscalls, capability/container checks, set/hashmap/memory/fs helpers.
- **Integration role:** Critical security-regression net for sandbox profile generation/enforcement.
- **Risks/study notes:** Highly environment/arch/libseccomp/kernel dependent; many skips and conditional assertions to manage CI variability.

### FILE: [sources/base-system/systemd/src/test/test-secure-bits.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-secure-bits.c)
- **Purpose:** Tests conversion between securebits bitmask and textual forms (single/mixed/all bits).
- **Key symbols/config:** `secure_bits_from_string`, `secure_bits_to_string_alloc(_with_check)`, `secure_bits_to_strv`, validity checks.
- **Dependencies:** `securebits-util.h`, `strv.h`.
- **Integration role:** Protects capability-security config parsing and display paths.
- **Risks/study notes:** Focuses parser normalization/dedup; does not exercise kernel `prctl` application.

### FILE: [sources/base-system/systemd/src/test/test-selinux.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-selinux.c)
- **Purpose:** Diagnostic run through SELinux utility APIs (detect/init/finish and label queries).
- **Key symbols/config:** `mac_selinux_use/init/finish/retest`, label getters, create-file prepare/clear.
- **Dependencies:** `selinux-util.h`, socket/fd utilities, timing/logging helpers.
- **Integration role:** Sanity check that SELinux wrappers load and return plausible results.
- **Risks/study notes:** Mostly logs outcomes; assertions are minimal, so failures may appear as degraded output rather than hard test breaks.

### FILE: [sources/base-system/systemd/src/test/test-serialize.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-serialize.c)
- **Purpose:** Tests serialization/deserialization helpers for items, bool/usec, strv/env, binary (hex/base64), and string sets.
- **Key symbols/config:** `LONG_LINE_MAX` boundary checks, `serialize_*`/`deserialize_*` APIs, escape handling.
- **Dependencies:** `serialize.h`, `fileio.h`, `set.h`, `strv.h`, tempfile helpers.
- **Integration role:** Guards state persistence format used by manager/runtime components.
- **Risks/study notes:** Good boundary coverage for overlong keys/values; environment parsing includes escape/error cases.

### FILE: [sources/base-system/systemd/src/test/test-set-disable-mempool.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-set-disable-mempool.c)
- **Purpose:** Verifies `SYSTEMD_MEMPOOL` disabling behavior across main and worker thread contexts.
- **Key symbols/config:** `mempool_enabled()` weak symbol, thread test with `set_free`.
- **Dependencies:** `mempool.h`, `set.h`, `process-util.h`, pthreads.
- **Integration role:** Ensures deterministic allocator mode for debugging/perf tuning paths.
- **Risks/study notes:** Relies on env-variable caching semantics; asserts behavior remains disabled even after env flip.

### FILE: [sources/base-system/systemd/src/test/test-set.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-set.c)
- **Purpose:** Extensive API tests for set container operations and string-oriented helpers.
- **Key symbols/config:** put/remove/ensure/copy/equal/fnmatch/join/to_strv/consume semantics; custom destructor hash ops.
- **Dependencies:** `set.h`, `strv.h`, `random-util.h`.
- **Integration role:** Regression net for a fundamental collection type used throughout systemd.
- **Risks/study notes:** Some assertions allow nondeterministic ordering (`STR_IN_SET`), appropriate for hash-set behavior.

### FILE: [sources/base-system/systemd/src/test/test-sha1.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sha1.c)
- **Purpose:** Validates SHA-1 implementation against known vectors and unaligned buffer offsets.
- **Key symbols/config:** `sha1_init/process/finish`, vectors from RFC3174.
- **Dependencies:** `sha1.h`, `hexdecoct.h`, test framework.
- **Integration role:** Cryptographic primitive correctness baseline.
- **Risks/study notes:** Pure functional checks; no performance or side-channel properties tested.

### FILE: [sources/base-system/systemd/src/test/test-sha256.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sha256.c)
- **Purpose:** Validates SHA-256 implementation with ASCII/UTF-8/long-input vectors and unaligned output offsets.
- **Key symbols/config:** `sha256_*` APIs; expected digests compared via hex encoding.
- **Dependencies:** `sha256.h`, `hexdecoct.h`.
- **Integration role:** Ensures hash correctness for components relying on SHA-256.
- **Risks/study notes:** Similar to SHA-1 test scope: deterministic functional verification only.

### FILE: [sources/base-system/systemd/src/test/test-shift-uid.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-shift-uid.c)
- **Purpose:** CLI test utility for UID/GID shifting over a directory tree.
- **Key symbols/config:** `path_patch_uid(path, shift, range)`, args `PATH SHIFT RANGE`.
- **Dependencies:** `shift-uid.h`, `user-util.h`, logging.
- **Integration role:** Manual validation tool for ownership-remap logic.
- **Risks/study notes:** Mutates filesystem metadata; correctness depends on provided numeric range semantics.

### FILE: [sources/base-system/systemd/src/test/test-sigbus.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sigbus.c)
- **Purpose:** Tests SIGBUS trapping helper by mmap-ing beyond file-backed allocation.
- **Key symbols/config:** `sigbus_install/pop/reset`, mmap 16 pages over 8-page file.
- **Dependencies:** `sigbus.h`, `memory-util.h`, `fs-util.h`, temp file/fd helpers.
- **Integration role:** Verifies controlled recovery/reporting for bus errors in mapped I/O scenarios.
- **Risks/study notes:** Skips under ASAN/valgrind; signal/timing behavior can vary by platform.

### FILE: [sources/base-system/systemd/src/test/test-signal-util.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-signal-util.c)
- **Purpose:** Covers signal name/code conversion, RT range handling, block/ignore/default utilities, pending-signal pop.
- **Key symbols/config:** `signal_to_string/from_string`, `signal_code_to_string`, `BLOCK_SIGNALS`, `pop_pending_signal`.
- **Dependencies:** `signal-util.h`, `process-util.h`, `string-util.h`.
- **Integration role:** Guards signal-management helpers used in daemon lifecycle and async handling.
- **Risks/study notes:** Some expectations are libc/kernel dependent (RTMIN/RTMAX arithmetic), but tested defensively.

### FILE: [sources/base-system/systemd/src/test/test-siphash24.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-siphash24.c)
- **Purpose:** Validates SipHash-2-4 output/state transitions and chunked-input equivalence.
- **Key symbols/config:** Known vector `0xa129ca6149be45e5`, internal state checks from reference paper.
- **Dependencies:** `siphash24.h`, `memory-util.h`.
- **Integration role:** Ensures hash primitive correctness for hash tables and keyed hashing uses.
- **Risks/study notes:** Strong algorithmic checks including alignment and incremental compression behavior.

### FILE: [sources/base-system/systemd/src/test/test-sizeof.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sizeof.c)
- **Purpose:** Architecture introspection utility printing and asserting type sizes/alignment vs configured constants.
- **Key symbols/config:** `SIZEOF_*` compile-time constants, `check()` macros, enum size probes.
- **Dependencies:** libc/system headers, `shared-forward.h`.
- **Integration role:** Diagnostics for unfamiliar architectures/toolchains and ABI mismatch troubleshooting.
- **Risks/study notes:** Not a behavioral test; mainly compile/runtime sanity for platform assumptions.

### FILE: [sources/base-system/systemd/src/test/test-sleep-config.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sleep-config.c)
- **Purpose:** Parses sleep config and reports supported sleep states/modes and high-level verbs.
- **Key symbols/config:** `parse_sleep_config`, `sleep_state_supported`, `sleep_mode_supported`, `sleep_supported`, EFI secure boot check.
- **Dependencies:** `sleep-config.h`, `efivars.h`, `strv.h`.
- **Integration role:** Validates suspend/hibernate capability detection and config interpretation.
- **Risks/study notes:** Heavily hardware/kernel/sysfs dependent; output can vary widely per host.

### FILE: [sources/base-system/systemd/src/test/test-sleep.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/test/test-sleep.c)
- **Purpose:** Minimal utility to parse a duration and sleep safely.
- **Key symbols/config:** `parse_sec(argv[1])`, `usleep_safe(usec)` with default `USEC_INFINITY`.
- **Dependencies:** `time-util.h`, `main-func.h`, logging.
- **Integration role:** Simple harness for sleep/timespan parsing behavior.
- **Risks/study notes:** Default infinite sleep can hang if run without argument; primarily manual tool.

