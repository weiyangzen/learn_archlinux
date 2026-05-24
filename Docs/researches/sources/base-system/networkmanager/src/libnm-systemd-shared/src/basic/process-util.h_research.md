# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/process-util.h

Source group: `group-004064-0215f65a62ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/path-util.c`
- **Purpose:** Core path parsing/normalization/comparison helpers; many original systemd helpers are compiled out (`#if 0 /* NM_IGNORED */`), leaving a reduced active subset.
- **Important symbols/config:** `safe_getcwd()`, `path_simplify_full()`, `path_startswith_full()`, `path_compare()`, `path_compare_filename()`, `path_extend_internal()`, `path_find_first_component()`, `path_find_last_component()`, `path_extract_filename()`, `path_extract_directory()`, `path_is_valid_full()`, `path_is_normalized()`, `dot_or_dot_dot()`.
- **Dependencies:** heavy reliance on `string-util`, `macro`, `strv`, `stat-util`, `time-util`; parser logic built around `NAME_MAX`, `PATH_MAX`, and component scanning helpers.
- **Integration role:** foundational utility for process/file/path consumers; normalization and prefix checks are reused across many modules.
- **Risks:** header advertises functions that are disabled here; callers must not assume full upstream systemd surface exists in this NM-shared variant. In-place simplification modifies input buffers and tolerates invalid tails by partial copy-through.
- **Study notes:** component scanners explicitly skip repeated `/` and `./`; `accept_dot_dot` gates safety-sensitive handling.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/path-util.h`
- **Purpose:** Public API/macros for path operations, path validation, executable lookup, and path iteration helpers.
- **Important symbols/config:** `path_join/path_extend`, `PATH_FOREACH_PREFIX*`, `PATH_STARTSWITH_SET`, `path_is_valid/path_is_safe`, `prefix_roota` (deprecated), `PathSimplifyFlags`.
- **Dependencies:** imports `macro.h`, `string-util.h`, `strv.h`, `stat-util.h`, `time-util.h`.
- **Integration role:** shared contract used by higher-level code for path-safe operations.
- **Risks:** several declared functions correspond to `NM_IGNORED` code in `path-util.c`; linkage depends on build composition.
- **Study notes:** API distinguishes “valid” (`..` allowed) vs “safe” (`..` forbidden), which is important for security-sensitive callers.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/pidfd-util.c`
- **Purpose:** pidfd feature probing and stable pidfd identity extraction.
- **Important symbols/config:** `have_pidfs` cache, `pidfd_check_pidfs()`, `pidfd_get_namespace()`, `pidfd_get_inode_id()`, `pidfd_get_inode_id_self_cached()`.
- **Dependencies:** `ioctl`, `name_to_handle_at`, `fstat`, fs magic checks (`PID_FS_MAGIC`), helper predicates from `errno-util`/`mountpoint-util`.
- **Integration role:** supports robust process identity and namespace FD acquisition for pidref/process logic.
- **Risks:** behavior is kernel-version dependent; static caches (`cached_supported`, `file_handle_supported`) can lock out retries after one unsupported result. On 32-bit ino_t builds, inode-id fallback intentionally unavailable.
- **Study notes:** prefers `name_to_handle_at(FILEID_KERNFS)` for 64-bit stable ID; falls back to inode only where meaningful.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/pidfd-util.h`
- **Purpose:** pidfd utility API declaration.
- **Important symbols/config:** namespace getter, pid verification/getters, inode-id getters.
- **Dependencies:** `missing_pidfd.h`, `missing_syscall.h`.
- **Integration role:** exposes pidfd primitives consumed by pidref/process/random fallback code.
- **Risks:** header includes APIs whose implementations may be trimmed by `NM_IGNORED` in this tree.
- **Study notes:** `pidfd_get_inode_id_self_cached()` is a key optimization hook for repeated self-identity use.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/pidref.h`
- **Purpose:** Defines `PidRef`, a composite process reference (`pid`, optional `pidfd`, optional pidfd inode id).
- **Important symbols/config:** states (`PIDREF_NULL`, `PIDREF_AUTOMATIC`, remote via `fd == -EREMOTE`), setup APIs (`pidref_set_*`), lifecycle (`pidref_done/free`), signaling/waiting helpers.
- **Dependencies:** `macro.h`, `memory-util.h`, `siginfo_t`, hash hooks via `siphash`.
- **Integration role:** central abstraction for race-resistant process tracking across APIs.
- **Risks:** semantics depend on nuanced state transitions (unset/automatic/remote); misuse can produce wrong error-path behavior (`-ESRCH` vs `-EREMOTE`).
- **Study notes:** comments are authoritative about state machine and expected failure modes.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/prioq.c`
- **Purpose:** Binary-heap priority queue with optional caller-maintained index pointers.
- **Important symbols/config:** `Prioq`, `prioq_put/remove/pop/reshuffle`, internal `swap/shuffle_up/shuffle_down/find_item`.
- **Dependencies:** `alloc-util` (`GREEDY_REALLOC`, `new`), `hashmap.h` for `compare_func_t`.
- **Integration role:** reusable scheduling/order structure for subsystems needing fast top-item access.
- **Risks:** index pointer correctness is caller-visible state; stale/mismanaged `idx` pointers break O(1) locate/remove fast path.
- **Study notes:** comparator defines min-heap ordering (`compare(a,b) < 0` means higher priority).

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/prioq.h`
- **Purpose:** Public priority queue API.
- **Important symbols/config:** `PRIOQ_IDX_NULL`, `prioq_ensure_allocated`, `prioq_peek/pop`, `PRIOQ_FOREACH_ITEM`.
- **Dependencies:** `hashmap.h` (`compare_func_t`), `macro.h`.
- **Integration role:** minimal interface for heap-backed queues.
- **Risks:** `PRIOQ_FOREACH_ITEM` iterates heap array order, not globally sorted order.
- **Study notes:** `prioq_peek()` is O(1), insertion/removal expected O(log n).

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/process-util.c`
- **Purpose:** In this NM-shared cut, active code is mainly PID/TID caching and main-thread detection; most upstream process-management code is `NM_IGNORED`.
- **Important symbols/config:** `is_main_thread()`, `cached_pid` state machine (`UNSET/BUSY/value`), `getpid_cached()`, `reset_cached_pid()`, `pthread_atfork` hook.
- **Dependencies:** `threads.h`, `pthread.h`, atomic builtins, `gettid()`.
- **Integration role:** hot-path helper used across modules that need cheap PID checks and fork-awareness.
- **Risks:** global/static cache plus thread-local assumptions; correctness depends on `atfork` installation succeeding.
- **Study notes:** BUSY sentinel avoids races during first initialization and falls back to syscall when contested.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/process-util.h`
- **Purpose:** Broad process utility API surface (procfs access, waiting, fork wrappers, spawn, signals, priorities, etc.).
- **Important symbols/config:** `procfs_file_alloca`, `ProcessCmdlineFlags`, `WaitFlags`, `ForkFlags` (large behavior matrix), `getpid_cached/reset_cached_pid`.
- **Dependencies:** `pidref.h`, `time-util.h`, `fileio.h`, system headers.
- **Integration role:** central contract for process lifecycle and introspection logic.
- **Risks:** many declarations correspond to code paths disabled in this variant; consumers must match build-time availability.
- **Study notes:** header comments around namespace/fork flags capture critical threading/malloc deadlock constraints.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/random-util.c`
- **Purpose:** Random byte generation helpers with secure and best-effort modes plus bounded random integer helper.
- **Important symbols/config:** `random_bytes()`, `crypto_random_bytes()`, `crypto_random_bytes_allocate_iovec()`, `random_u64_range()`, internal `fallback_random_bytes()`.
- **Dependencies:** `getrandom`, `/dev/urandom`, `sha256`, `getauxval(AT_RANDOM)`, `getpid_cached/gettid`, `pidfd_get_inode_id_self_cached`.
- **Integration role:** shared entropy source for non-crypto and crypto callers.
- **Risks:** fallback path is explicitly non-cryptographic; nonblocking/random-device fallbacks may vary by runtime environment.
- **Study notes:** fallback mixes multiple runtime signals then hashes per block; adequate for “better than rand()”, not secrecy.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/random-util.h`
- **Purpose:** Random utility API declarations and small inline typed wrappers.
- **Important symbols/config:** `random_bytes` vs `crypto_random_bytes` contract distinction, `random_u64/random_u32`, pool size constants.
- **Dependencies:** `sys/uio.h`, `macro.h`.
- **Integration role:** single include point for randomness consumers.
- **Risks:** header still declares pool/entropy write APIs that are `NM_IGNORED` in `.c`.
- **Study notes:** call-site security choice is explicit in function naming.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ratelimit.c`
- **Purpose:** Sliding-window rate limiter primitive.
- **Important symbols/config:** `ratelimit_below()`, `ratelimit_num_dropped()`, `ratelimit_end()`, `ratelimit_left()`.
- **Dependencies:** `now(CLOCK_MONOTONIC)`, `usec_*` helpers from `time-util`.
- **Integration role:** used by logging and any repetitive-event suppression.
- **Risks:** mutable struct is not synchronized; concurrent access needs external locking.
- **Study notes:** window resets when interval elapsed; `UINT_MAX` counter saturation is treated as hard drop state.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/ratelimit.h`
- **Purpose:** RateLimit struct + logging integration macros.
- **Important symbols/config:** `RateLimit`, `RATELIMIT_OFF`, `ratelimit_reset/configured`, `log_ratelimit_*` macro family with per-callsite static state.
- **Dependencies:** `time-util.h`, logging API symbols.
- **Integration role:** convenient throttled logging wrapper used without manual state plumbing.
- **Risks:** macro uses static mutable storage per expansion site; behavior differs by callsite and is not inherently thread-safe.
- **Study notes:** macros append dropped-count message when output resumes.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/set.h`
- **Purpose:** Thin `Set` facade over hashmap internals plus ownership helpers.
- **Important symbols/config:** `set_new/free/put/get/remove`, ensure/consume helpers, string duplication helpers, iteration macros (`SET_FOREACH`, `SET_FOREACH_MOVE`), `set_fnmatch`.
- **Dependencies:** `hashmap.h`, `extract-word.h`, `macro.h`.
- **Integration role:** ubiquitous generic set container with consistent hash-ops model.
- **Risks:** ownership semantics vary (`put` vs `consume` vs `_free` hash ops); misuse can leak or double-free.
- **Study notes:** debug-source macros thread through hashmap debug plumbing automatically.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/sha256.c`
- **Purpose:** SHA-256 digest helpers for file descriptors and hex parsing.
- **Important symbols/config:** `sha256_fd()`, `parse_sha256()`.
- **Dependencies:** `sha256-fundamental` API, `unhexmem_full`, `read`.
- **Integration role:** integrity/checksum utilities reused by higher layers.
- **Risks:** `sha256_fd` is destructive on fd position (reads to EOF); caller must manage seek/reset if needed.
- **Study notes:** enforces `max_size` via overflow-safe accumulator and returns `-EFBIG` when exceeded.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/sha256.h`
- **Purpose:** SHA-256 helper declarations + validator.
- **Important symbols/config:** `SHA256_DIGEST_SIZE`, `parse_sha256`, `sha256_is_valid()`.
- **Dependencies:** `sha256-fundamental.h`, `string-util.h`.
- **Integration role:** lightweight include for checksum validation/parsing.
- **Risks:** validator is syntax-only (hex chars + exact length), not semantic provenance.
- **Study notes:** expected textual format is 64 hex chars.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/signal-util.c`
- **Purpose:** In this variant, effectively a stub translation unit; functional body is fully `NM_IGNORED`.
- **Important symbols/config:** no active function definitions from shown snippet.
- **Dependencies:** includes signal/parse/string utilities but active code path uses none.
- **Integration role:** placeholder for compatibility with upstream layout.
- **Risks:** if no alternate implementation is linked, header-declared signal helpers would be unresolved.
- **Study notes:** verify build system/object selection to confirm where actual signal utilities come from.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/signal-util.h`
- **Purpose:** Signal helper API/macros for handler reset, signal mask operations, parsing/string conversion, and pending-signal pop.
- **Important symbols/config:** `ignore_signals/default_signals`, `BLOCK_SIGNALS`, `SIGNAL_VALID`, `SIGNO_INVALID`, `sigaction_*` constants.
- **Dependencies:** `signal.h`, `assert-util.h`, `macro.h`.
- **Integration role:** common signal-manipulation surface for process management code.
- **Risks:** header expects corresponding definitions that may be absent in this NM-trimmed C file.
- **Study notes:** vararg helper macros terminate with `-1` sentinel; `0` entries are intentionally skipped.

## FILE: `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/siphash24.h`
- **Purpose:** SipHash-2-4 interface/adapters; in this branch wraps an underlying `CSipHash` implementation.
- **Important symbols/config:** `struct siphash` containing `CSipHash`, inline wrappers for `siphash24_init/compress/finalize/hash`, typed compression helpers.
- **Dependencies:** `string-util.h`, `time-util.h`, underlying `c-siphash` symbols/types.
- **Integration role:** hashing primitive used by hash ops (e.g., pidref hash functions).
- **Risks:** header shows both inline definitions and standalone declarations for same function names; this is a portability-sensitive pattern and should be checked against compiler mode/toolchain behavior.
- **Study notes:** provides convenience compressors (`boolean`, `usec_t`, string) that enforce consistent byte encoding (`htole64` for `usec_t`).

