# Research: sources/base-system/systemd/src/basic/missing-network.h

Source group: `group-008583-741b618b32d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/basic/iterator.h`
- **Purpose:** Defines `Iterator`, the shared iteration cursor for hashmap-style containers.
- **Important symbols/config:** `Iterator` fields (`next_key`, `idx`, debug-only counters), `ITERATOR_FIRST`, `ITERATOR_IS_FIRST`, sentinel `_IDX_ITERATOR_FIRST`.
- **Dependencies/integration:** Includes `basic-forward.h`; consumed by hashmap users that need stack-allocated iterator state.
- **Risks:** Struct is public for ABI/instantiation reasons, but direct field access is discouraged; misuse can break iterator invariants.
- **Study notes:** Debug fields (`ENABLE_DEBUG_HASHMAP`) are mutation-detection aids during iteration.

## `sources/base-system/systemd/src/basic/keyring-util.c`
- **Purpose:** Helpers to read key payloads and metadata from Linux keyrings.
- **Important symbols/config:** `keyring_read()`, `keyring_describe()`, dynamic resize loops around `keyctl(KEYCTL_READ/KEYCTL_DESCRIBE)`.
- **Dependencies/integration:** `alloc-util`, `memory-util` secure cleanup (`erase_and_freep`), `log` for debug errno paths.
- **Risks:** Kernel-returned lengths drive realloc loops; callers must handle sensitive data lifetime (`keyring_read` returns raw buffer).
- **Study notes:** `keyring_read` null-terminates defensively; `keyring_describe` asserts kernel-supplied terminal NUL.

## `sources/base-system/systemd/src/basic/keyring-util.h`
- **Purpose:** Public interface for keyring helpers.
- **Important symbols/config:** `TAKE_KEY_SERIAL`, `keyring_read()`, `keyring_describe()`.
- **Dependencies/integration:** Re-exports `<sys/keyctl.h>`; used by components that pass around `key_serial_t`.
- **Risks:** `TAKE_KEY_SERIAL` resets to `-1`; callers must treat that as invalid sentinel.
- **Study notes:** Thin API, implementation details live in `.c`.

## `sources/base-system/systemd/src/basic/label-util.c`
- **Purpose:** Pluggable global hook dispatch for pre/post labeling actions.
- **Important symbols/config:** global `label_ops`, `label_ops_set/reset/pre/post`.
- **Dependencies/integration:** Driven by `LabelOps` callbacks from higher-level security/label backends.
- **Risks:** Single global registration (`-EBUSY` on second set); no locking, so intended init-time setup.
- **Study notes:** Gracefully no-ops when hooks are unset.

## `sources/base-system/systemd/src/basic/label-util.h`
- **Purpose:** Declares label callback contract and dispatch API.
- **Important symbols/config:** `LabelOps` function pointers (`pre`, `post`), setter/resetter/wrappers.
- **Dependencies/integration:** Included by mkdir/FS paths that need optional label handling.
- **Risks:** Callback implementations must obey fd/path semantics used by callers.
- **Study notes:** Simple extension point; state managed centrally in `.c`.

## `sources/base-system/systemd/src/basic/limits-util.c`
- **Purpose:** Computes system resource ceilings (memory/tasks), including cgroup-aware limits and scaling helpers.
- **Important symbols/config:** `physical_memory*`, `system_tasks_max*`; reads `memory.max`, `pids.max`, `/proc` sysctls.
- **Dependencies/integration:** `cgroup-util`, `procfs-util`, `parse-util`, `memory-util(page_size)`, logging.
- **Risks:** Runtime behavior varies by namespace/cgroup topology; fallback paths may hide misconfiguration (debug logs only).
- **Study notes:** Memory results are page-aligned and capped by cgroup root limits when available.

## `sources/base-system/systemd/src/basic/limits-util.h`
- **Purpose:** Exposes memory/task limit query + scaling APIs.
- **Important symbols/config:** Four exported functions.
- **Dependencies/integration:** Used by subsystems needing proportional resource calculations.
- **Risks:** Scaling can return `UINT64_MAX` on overflow; callers must treat as failure/sentinel.
- **Study notes:** Header intentionally minimal.

## `sources/base-system/systemd/src/basic/list.h`
- **Purpose:** Intrusive doubly-linked-list macro toolkit.
- **Important symbols/config:** `LIST_HEAD/FIELDS`, insertion/removal/find/iteration/join/clear macros.
- **Dependencies/integration:** Heavy foundational utility used across many structs (e.g., `LogContext`).
- **Risks:** Macro-based API has no type/runtime safety beyond assertions; misuse can corrupt pointers.
- **Study notes:** Iteration variants (`WITH_NEXT`, backwards, others) support safe mutation during traversal.

## `sources/base-system/systemd/src/basic/locale-util.c`
- **Purpose:** Locale discovery/validation/install checks and UTF-8 runtime detection.
- **Important symbols/config:** `dlopen_libintl`, `get_locales`, `locale_is_valid/installed`, `is_locale_utf8`, locale variable helpers.
- **Dependencies/integration:** Glibc vs musl split paths; uses `set`, `strv`, filesystem scanning, env vars:
  `SYSTEMD_LOCALE_DIRECTORY`, `SYSTEMD_LIST_NON_UTF8_LOCALES`, `SYSTEMD_UTF8`.
- **Risks:** Archive parsing is low-level and format-sensitive; filtering defaults to UTF-8 may surprise legacy locale users.
- **Study notes:** Caches UTF-8 decision; avoids thread-unsafe `setlocale()` off main thread.

## `sources/base-system/systemd/src/basic/locale-util.h`
- **Purpose:** Locale API surface and gettext indirection support.
- **Important symbols/config:** `LocaleVariable` enum/table lookup, `_()`/`N_()` macros, `dlopen_libintl`, `freelocalep`.
- **Dependencies/integration:** `dlfcn-util` symbol indirection for optional libintl.
- **Risks:** Translation macro `_()` falls back to original string if libintl not loaded; behavior depends on runtime setup.
- **Study notes:** `format_arg(2)` on `dgettext` preserves compiler format checking through `_()`.

## `sources/base-system/systemd/src/basic/lock-util.c`
- **Purpose:** File-lock creation/release and unified locking primitives (BSD/POSIX/OFD).
- **Important symbols/config:** `make_lock_file*`, `release_lock_file`, `posix_lock`, `unposix_lock`, `lock_generic*`.
- **Dependencies/integration:** `fcntl/flock`, `xopenat_lock_full`, `pidref` fork/wait for timeout emulation.
- **Risks:** Timeout helper intentionally unsupported for POSIX locks (`-EOPNOTSUPP`); shared-lock cleanup can escalate lock state for unlink.
- **Study notes:** Maps nonblocking `EACCES` to `EAGAIN` for consistent lock contention signaling.

## `sources/base-system/systemd/src/basic/lock-util.h`
- **Purpose:** Lock abstractions and cleanup helpers.
- **Important symbols/config:** `LockFile`, `LOCK_FILE_INIT`, `LockType`, cleanup macros for auto-unlock.
- **Dependencies/integration:** Re-exports `<sys/file.h>` lock constants.
- **Risks:** Callers must `release_lock_file()` to unlink lockfiles when exclusive.
- **Study notes:** API is designed to mirror `flock`-style operation bits.

## `sources/base-system/systemd/src/basic/log-context.c`
- **Purpose:** Thread-local stack of extra structured log fields.
- **Important symbols/config:** `log_context_new*`, ref/unref, `log_context_enabled`, field counters, `log_context_swap`.
- **Dependencies/integration:** Uses intrusive list + `strv` + iovec helpers; consumed by `log.c` for journal context injection.
- **Risks:** Dedup checks rely on pointer identity, not deep content equality.
- **Study notes:** `SYSTEMD_ENABLE_LOG_CONTEXT` toggles unless max log level is debug (then always enabled).

## `sources/base-system/systemd/src/basic/log-context.h`
- **Purpose:** `LogContext` type and push/consume macros for scoped metadata attachment.
- **Important symbols/config:** `LOG_CONTEXT_PUSH*`, `LOG_CONTEXT_CONSUME*`, `LOG_CONTEXT_SET_LOG_LEVEL`.
- **Dependencies/integration:** Depends on cleanup/refcount pattern; used at call sites to annotate logs without manual teardown.
- **Risks:** Ownership variants must match allocation style to avoid leaks/double frees.
- **Study notes:** Macros are RAII-like via `_cleanup_` attributes.

## `sources/base-system/systemd/src/basic/log-ratelimit.h`
- **Purpose:** Rate-limited logging macros with dropped-message accounting.
- **Important symbols/config:** `LogRateLimit`, `log_ratelimit_internal`, level/error-aware reset behavior.
- **Dependencies/integration:** Wraps `log_internal` + `ratelimit.h`.
- **Risks:** Static per-callsite state means behavior is local to each expansion point, not global.
- **Study notes:** In debug log level, rate limiting is bypassed.

## `sources/base-system/systemd/src/basic/log.c`
- **Purpose:** Core logging backend routing to console, syslog, kmsg, journal, including structured logging.
- **Important symbols/config:** global target/levels/fds; env/cmdline parsing (`SYSTEMD_LOG_*`, `systemd.log_*`, `DEBUG_INVOCATION`); `log_dispatch_internal`, `log_struct_internal`.
- **Dependencies/integration:** Central dependency for virtually all modules (`log.h` macros call here); integrates with `log-context`.
- **Risks:** Many runtime modes and fallback paths; fd lifecycle/order is critical to avoid recursion and lost logs.
- **Study notes:** `LOG_TARGET_AUTO` resolution, target-specific max levels, and optional `open_when_needed` materially change behavior.

## `sources/base-system/systemd/src/basic/log.h`
- **Purpose:** Public logging API and macro layer (plain, errno, structured, syntax logging).
- **Important symbols/config:** `LogTarget`, `LOG_NULL`, synthetic errno encoding macros, `log_*` macro families.
- **Dependencies/integration:** Ubiquitous include across basic/systemd code; maps callsites to `PROJECT_FILE`, line, func.
- **Risks:** Macro-heavy API can obscure return semantics (`-ERRNO_VALUE` patterns, synthetic errors).
- **Study notes:** `LOG_ITEM` has special modes for message-format verification tooling.

## `sources/base-system/systemd/src/basic/login-util.c`
- **Purpose:** Minimal login-related helpers.
- **Important symbols/config:** `session_id_valid`, `logind_running`.
- **Dependencies/integration:** Charset check utility, filesystem probe `/run/systemd/seats/`.
- **Risks:** `logind_running` is heuristic existence check, not D-Bus/service health validation.
- **Study notes:** Session IDs restricted to alphanumeric only.

## `sources/base-system/systemd/src/basic/login-util.h`
- **Purpose:** Internal logind flag constants and helper declarations.
- **Important symbols/config:** `SD_LOGIND_*` bit flags; public/all masks.
- **Dependencies/integration:** Used where shutdown/sleep/logind calls need flag composition.
- **Risks:** Includes internal-only high bit (`SD_LOGIND_INTERACTIVE`); misuse outside intended interfaces possible.
- **Study notes:** Explicit split between public and internal flag masks.

## `sources/base-system/systemd/src/basic/macro.h`
- **Purpose:** Basic-layer macro extensions atop `fundamental/macro.h`.
- **Important symbols/config:** sanitizer feature detection, pointer/int conversion macros, `container_of`, numeric formatting widths, `READ_NOW`, `FOREACH_ARGUMENT`.
- **Dependencies/integration:** Foundational include for low-level portability and safety helpers.
- **Risks:** Conversion macros can truncate on misuse; some macros rely on GNU extensions and strict typing discipline.
- **Study notes:** Contains subtle UB-avoidance helpers (`PTR_SUB1`, overflow-safe math helpers).

## `sources/base-system/systemd/src/basic/math-util.c`
- **Purpose:** Efficient integer-exponent base-10 power for `double`.
- **Important symbols/config:** `xexp10i(int n)` with exact table up to `1e22` and capped loop beyond.
- **Dependencies/integration:** Implements declaration from `math-util.h`.
- **Risks:** For large `|n|`, precision loss and eventual 0/+Inf saturation are expected behavior.
- **Study notes:** Handles `INT_MIN` safely by unsigned cast-before-negation.

## `sources/base-system/systemd/src/basic/math-util.h`
- **Purpose:** Floating-point comparison helpers and `xexp10i` declaration.
- **Important symbols/config:** `iszero_safe`, `fp_equal`, `xexp10i`.
- **Dependencies/integration:** Uses `<math.h>` classification APIs.
- **Risks:** `fp_equal` intentionally treats NaN/Inf as non-equal via subtraction/classify path.
- **Study notes:** `fp_equal` forces memory roundtrip to avoid excess-precision surprises on x87.

## `sources/base-system/systemd/src/basic/memfd-util.c`
- **Purpose:** memfd creation/compat, sizing, sealing, and sealed object construction.
- **Important symbols/config:** `memfd_create_wrapper`, `memfd_new_full`, `memfd_set/get_sealed`, `memfd_new_and_seal`.
- **Dependencies/integration:** `memfd_create`, `fcntl` seals, thread name via `prctl(PR_GET_NAME)`.
- **Risks:** Partial write checks in `memfd_new_and_seal` treat short writes as `-EIO`; name generation may OOM on escape/join.
- **Study notes:** Compatibility path strips `MFD_EXEC/MFD_NOEXEC_SEAL` for older kernels.

## `sources/base-system/systemd/src/basic/memfd-util.h`
- **Purpose:** memfd utility API declarations.
- **Important symbols/config:** constructor helpers, sealed-state functions, size getters/setters.
- **Dependencies/integration:** Re-exports `<sys/mman.h>`.
- **Risks:** `memfd_new_and_seal_string` interprets `SIZE_MAX` sentinel for strlen-based sizing.
- **Study notes:** `_nonnull_if_nonzero_` annotation clarifies data/sz contract.

## `sources/base-system/systemd/src/basic/memory-util.c`
- **Purpose:** Page-size cache, reverse memdup, secure erase-and-free.
- **Important symbols/config:** `page_size`, `memdup_reverse`, `erase_and_free`.
- **Dependencies/integration:** uses thread-local cache; complements header helpers/macros.
- **Risks:** `erase_and_free` erases `MALLOC_SIZEOF_SAFE` bytes, which depends on allocator introspection support.
- **Study notes:** `page_size()` caches per-thread, avoiding repeated `sysconf`.

## `sources/base-system/systemd/src/basic/memory-util.h`
- **Purpose:** Safe memory operation wrappers and page-alignment helpers.
- **Important symbols/config:** `PAGE_ALIGN*`, `memcpy_safe`, `memcmp_nn`, `memmem_safe`, cleanup erasers.
- **Dependencies/integration:** Extends `fundamental/memory-util.h`; pervasive utility header.
- **Risks:** “safe” wrappers still assert non-null when length > 0; not silent recovery.
- **Study notes:** Provides pointer-returning variants (`mempset`, `mempmem_safe`) useful for builder-style code.

## `sources/base-system/systemd/src/basic/mempool.c`
- **Purpose:** Slab-like tile allocator with freelist and pool trimming.
- **Important symbols/config:** `mempool_alloc_tile/alloc0/free_tile`, `mempool_trim`, internal `pool` metadata.
- **Dependencies/integration:** Uses page alignment and logging (`FORMAT_BYTES`) for trim telemetry.
- **Risks:** Not thread-safe; freelist stores next pointer in tile payload (requires tile size >= pointer size).
- **Study notes:** Pool growth doubles tile count with minimum `at_least`; trim scans freelist to detect fully free pools.

## `sources/base-system/systemd/src/basic/mempool.h`
- **Purpose:** mempool struct/API and definition macro.
- **Important symbols/config:** `struct mempool`, `DEFINE_MEMPOOL`, weak `mempool_enabled`.
- **Dependencies/integration:** Consumers declare static pools per tile type.
- **Risks:** Caller must respect lifecycle; no destructor API shown here besides trimming/free via process lifetime.
- **Study notes:** `mempool_enabled` being weak allows optional global policy override.

## `sources/base-system/systemd/src/basic/memstream-util.c`
- **Purpose:** Helper lifecycle for `open_memstream` buffers and logging dumps.
- **Important symbols/config:** `memstream_init/done/finalize`, `memstream_dump_internal`.
- **Dependencies/integration:** `fileio` flush checking, `log` fallback path integration.
- **Risks:** Finalization depends on `fclose` realloc semantics; failure after close can yield OOM.
- **Study notes:** Explicitly writes terminating NUL and reports size excluding that byte.

## `sources/base-system/systemd/src/basic/memstream-util.h`
- **Purpose:** MemStream struct + API declarations.
- **Important symbols/config:** `MemStream {FILE*, buf, sz}`, `memstream_dump` macro wrapper.
- **Dependencies/integration:** Used where code assembles large dynamic log/output strings.
- **Risks:** `memstream_finalize` requires valid initialized stream state.
- **Study notes:** Cleanup order in `.c` matters because close can move buffer.

## `sources/base-system/systemd/src/basic/meson.build`
- **Purpose:** Build manifest for `src/basic` static library and generated sources.
- **Important symbols/config:** `basic_sources`, gperf/awk generation loops, `filesystem-sets` custom targets, `libbasic_static`.
- **Dependencies/integration:** Ties many basic modules into `basic` static lib with compression/crypto dependencies.
- **Risks:** Generated headers/sources are build-time critical; tooling (`bash`, `awk`, `gperf`, python script) must exist.
- **Study notes:** `basic_sources` includes files from this work item (`keyring`, `log`, `namespace`, etc.).

## `sources/base-system/systemd/src/basic/missing-drm.h`
- **Purpose:** Compatibility fallbacks for DRM master ioctls.
- **Important symbols/config:** `DRM_IOCTL_SET_MASTER`, `DRM_IOCTL_DROP_MASTER` if absent.
- **Dependencies/integration:** Guards compile on older headers lacking these constants.
- **Risks:** Assumes ioctl numbers match kernel ABI constants.
- **Study notes:** Tiny portability shim.

## `sources/base-system/systemd/src/basic/missing-network.h`
- **Purpose:** Backfill missing network constants/enums from kernel internals.
- **Important symbols/config:** `IPV4_MIN_MTU`, `LOOPBACK_IFINDEX`, netlabel enums, SSID/bonding limits.
- **Dependencies/integration:** Included where userspace headers are incomplete.
- **Risks:** Divergence risk if upstream kernel values change unexpectedly.
- **Study notes:** Documents source headers each symbol originates from.

## `sources/base-system/systemd/src/basic/mkdir.c`
- **Purpose:** Safe directory creation primitives with ownership/mode checks and recursive helpers.
- **Important symbols/config:** `mkdirat_safe_internal`, `mkdir*_parents*`, `mkdir_p*`, `mkdir_p_root_full`, `MkdirFlags`.
- **Dependencies/integration:** Path parsing/chasing, xopen/btrfs subvolume flags, uid/gid formatting, logging.
- **Risks:** Symlink-follow behavior is flag-driven and security-sensitive; wrong flag combination can weaken guarantees.
- **Study notes:** Existing-dir validation rejects too-permissive modes and owner mismatch unless ignore flags are used.

## `sources/base-system/systemd/src/basic/mkdir.h`
- **Purpose:** Exposes mkdir helper API + flags + internal hookable variants.
- **Important symbols/config:** `MkdirFlags`, wrapper inlines, `mkdirat_func_t` for label-aware/custom mkdir backends.
- **Dependencies/integration:** Internal variants enable composition with labeling wrappers elsewhere.
- **Risks:** Internal function-pointer API should pass errno-style wrappers, not raw `mkdirat`.
- **Study notes:** `mkdir_p_root_full` supports timestamp and subvolume-aware creation.

## `sources/base-system/systemd/src/basic/mountpoint-util.c`
- **Purpose:** Mountpoint/filehandle/mount-id utilities plus filesystem capability classification.
- **Important symbols/config:** `name_to_handle_at_*`, `is_mount_point_at`, `path_get_*mnt_id*`, `fstype_*` predicates, `mount_nofollow`, `mount_option_supported`.
- **Dependencies/integration:** Uses statx/new mount API syscalls, generated filesystem sets, `/proc/self/mountinfo`, logging.
- **Risks:** Kernel-version feature probing is complex; many functions intentionally degrade (`-EAGAIN`, fallbacks) and callers must branch correctly.
- **Study notes:** Handles new unique mount IDs and old IDs, plus compatibility behavior for unsupported flags.

## `sources/base-system/systemd/src/basic/mountpoint-util.h`
- **Purpose:** Public declarations/constants for mount and filesystem helpers.
- **Important symbols/config:** tmpfs limit macros, file-handle/mount-id APIs, fstype capability predicates, mount propagation converters.
- **Dependencies/integration:** Shared by namespace/mounting logic across systemd.
- **Risks:** Some declarations expose behavior dependent on modern kernel APIs (caller must handle negatives).
- **Study notes:** `path_below_api_vfs` codifies `/dev|/sys|/proc` as API-VFS roots.

## `sources/base-system/systemd/src/basic/namespace-util.c`
- **Purpose:** Namespace inspection/open/enter utilities, userns/netns acquisition, ownership checks.
- **Important symbols/config:** `namespace_info[]`, `pidref_namespace_open*`, `namespace_enter`, `is_our_namespace`, `namespace_open_by_id`, `userns_acquire*`, `netns_acquire`.
- **Dependencies/integration:** Heavy integration with `pidref`, `pidfd`, mount/user capability helpers, `/proc` files, nsfs ioctls.
- **Risks:** Privilege-sensitive paths with subtle kernel semantics (setns ordering, userns mappings, NS_GET_USERNS traversal); incorrect usage can fail with EPERM or security issues.
- **Study notes:** Contains robust fallback logic (pidfd ioctl vs `/proc`), explicit init-namespace checks, and namespace pinning patterns via frozen child processes.

## `sources/base-system/systemd/src/basic/namespace-util.h`
- **Purpose:** Namespace type model and namespace/userns API declarations.
- **Important symbols/config:** `NamespaceType`, `namespace_info`, open/enter/query helpers, userns range validation.
- **Dependencies/integration:** Central header for modules doing cross-namespace process/mount operations.
- **Risks:** Many APIs return mixed semantic errors (`-ENOPKG`, `-ENOSYS`, `-EPERM`) that callers must distinguish.
- **Study notes:** Includes inline `userns_shift_range_valid()` overflow-safe validation logic.

