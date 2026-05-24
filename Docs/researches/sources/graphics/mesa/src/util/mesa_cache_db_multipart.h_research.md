# Research: sources/graphics/mesa/src/util/mesa_cache_db_multipart.h

Source group: `group-021768-33ef981ed6bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/util/hash_table.c`
- **Purpose:** Core generic hash table implementation (open addressing with tombstones and double-hash probing), plus hash helpers and a u64-key wrapper.
- **Important symbols/config:** `hash_sizes[]` (prime size/rehash schedule + fast modulo magic), `_mesa_hash_table_rehash`, `hash_table_get_entry`, `_mesa_hash_table_*_pre_hashed`, `_mesa_hash_table_u64_*`.
- **Dependencies:** `ralloc` lifecycle/destructors, `util_fast_urem32` for fast modulo, `xxhash` for hash primitives, `macros.h` helpers.
- **Integration role:** Widely reused utility backing option caches and DB indices; designed for low-overhead C codepaths.
- **Risks/study notes:** Not thread-safe; insertion can invalidate entry pointers after rehash; tombstone buildup needs periodic rehash/clear; replacement-on-insert can leak caller-owned old payload unless caller handles it.

### `sources/graphics/mesa/src/util/hash_table.h`
- **Purpose:** Public API/types/macros for the util hash table, including generic iteration and u64 wrapper API.
- **Important symbols/config:** `struct hash_table`, `struct hash_entry`, `hash_table_foreach`, `hash_table_foreach_remove`, `DERIVE_HASH_TABLE(T)`.
- **Dependencies:** `macros.h`, stdint/bool; function-pointer hash/equality contracts supplied by users.
- **Integration role:** Common container contract used across util and cache components.
- **Risks/study notes:** Iterator macros are deletion-safe but not insertion-safe (documented); `_initial_storage` layout is ABI-sensitive (explicit “don’t add fields after” note).

### `sources/graphics/mesa/src/util/helpers.c`
- **Purpose:** Normalize clear-pattern sizes to 32-bit where possible.
- **Important symbols/config:** `util_lower_clearsize_to_dword`.
- **Dependencies:** Plain stdint/bool logic.
- **Integration role:** Helps lower/optimize fill/clear operations for drivers/hardware paths.
- **Risks/study notes:** Assumes caller-provided `clear_value_size` semantics are valid; for `>4`, logic checks repeated dwords only.

### `sources/graphics/mesa/src/util/helpers.h`
- **Purpose:** Declaration for clear-size lowering helper.
- **Important symbols/config:** `util_lower_clearsize_to_dword`.
- **Dependencies:** `stdbool.h`, `stdint.h`.
- **Integration role:** Shared lightweight utility header.
- **Risks/study notes:** None beyond API contract.

### `sources/graphics/mesa/src/util/hex.h`
- **Purpose:** Inline hex encode/decode helpers for byte buffers.
- **Important symbols/config:** `mesa_bytes_to_hex`, `mesa_hex_to_bytes`, `_mesa_hex_to_int`.
- **Dependencies:** None beyond C basics.
- **Integration role:** Used by hash formatting code (e.g., BLAKE3 wrappers).
- **Risks/study notes:** Decode path expects lowercase hex and does no validation/range checking.

### `sources/graphics/mesa/src/util/libdrm.h`
- **Purpose:** Conditional wrapper: include real `xf86drm.h` or provide compile-time no-op shim.
- **Important symbols/config:** `#ifdef HAVE_LIBDRM` split; shim typedefs/constants/functions returning `-ENOENT`/`-EINVAL`/`NULL`.
- **Dependencies:** libc/errno types when shimmed.
- **Integration role:** Reduces `#ifdef` spread in callers while allowing non-libdrm builds.
- **Risks/study notes:** Shim is intentionally minimal; runtime behavior degrades to “feature unavailable”.

### `sources/graphics/mesa/src/util/libsync.h`
- **Purpose:** Cross-platform sync fence helpers (`sync_wait`, `sync_merge`, validation, accumulation).
- **Important symbols/config:** Android uses system libsync; non-Android defines fallback ioctls and structs (`SYNC_IOC_MERGE`, `SYNC_IOC_FILE_INFO`), `sync_accumulate`.
- **Dependencies:** ioctl/poll/time/os_file utilities, OS detection.
- **Integration role:** Unifies fence handling in drivers/userspace synchronization flows.
- **Risks/study notes:** Fallback `sync_wait` timeout accounting appears to have a nanosecond subtraction typo (`poll_end.tv_nsec - poll_end.tv_nsec`), which can skew timeout behavior.

### `sources/graphics/mesa/src/util/list.h`
- **Purpose:** Intrusive doubly linked-list primitives and typed iteration macros.
- **Important symbols/config:** `struct list_head`, `list_add/list_del/list_splice`, `list_for_each_entry*`, validation asserts.
- **Dependencies:** `assert`, `offsetof`, macros.
- **Integration role:** Fundamental container utility across Mesa subsystems.
- **Risks/study notes:** Explicitly not thread-safe; iterator invalidation rules enforced via debug assertions.

### `sources/graphics/mesa/src/util/log.c`
- **Purpose:** Runtime-configurable cross-platform logging backend.
- **Important symbols/config:** `MESA_LOG`, `MESA_LOG_LEVEL`, `MESA_LOG_PREFIX`, once-init (`call_once`), backends (`file/syslog/android/windbg`), `log_stream`.
- **Dependencies:** OS detection, threading (`c11/threads.h`), `u_debug`, `u_process`, `ralloc`.
- **Integration role:** Central logging path used by debug/runtime diagnostics.
- **Risks/study notes:** Environment-controlled behavior can differ significantly by platform/build; invalid log level falls back with warning.

### `sources/graphics/mesa/src/util/log.h`
- **Purpose:** Public logging API/macros and log stream interface.
- **Important symbols/config:** `enum mesa_log_level`, `mesa_log*` macros (`mesa_loge/w/i/d`), `mesa_log_once`, `struct log_stream`.
- **Dependencies:** `util/macros.h` (`PRINTFLIKE`, `UNUSED`).
- **Integration role:** Lightweight callsite interface layered over `log.c`.
- **Risks/study notes:** `mesa_logd` is compiled out in non-debug builds.

### `sources/graphics/mesa/src/util/lut.c`
- **Purpose:** Precomputed minimal string representations for all 8-bit 3-input boolean LUTs.
- **Important symbols/config:** `const char *util_lut3_to_str[256]`.
- **Dependencies:** None beyond linkage.
- **Integration role:** Debug/printing/introspection support for boolean LUT operations.
- **Risks/study notes:** Data table correctness is critical; generated externally and treated as static truth table metadata.

### `sources/graphics/mesa/src/util/lut.h`
- **Purpose:** LUT2/LUT3 types and transformation helpers (invert, source swap, source inversion).
- **Important symbols/config:** `UTIL_LUT3`, `UTIL_LUT2`, `util_lut3_invert_source`, `util_lut3_swap_sources`.
- **Dependencies:** `util/macros.h` (`util_bit_swap`, `UNREACHABLE`), compiler feature guards for GNU statement expressions.
- **Integration role:** Bit-level boolean expression tooling for compiler/IR lowering paths.
- **Risks/study notes:** Non-MSVC-specific macros for compile-time expression LUT generation; source index misuse triggers `UNREACHABLE`.

### `sources/graphics/mesa/src/util/macros.h`
- **Purpose:** Core utility macro/attribute portability layer.
- **Important symbols/config:** `ARRAY_SIZE`, `likely/unlikely`, `container_of`, `UNREACHABLE`, alignment/bitfield helpers, thread-safety annotations, `util_bit_swap`.
- **Dependencies:** Compiler feature macros and platform preprocessor branching.
- **Integration role:** Foundational header used across most util code.
- **Risks/study notes:** Heavy macro surface; misuse can produce subtle portability bugs.

### `sources/graphics/mesa/src/util/memstream.c`
- **Purpose:** Portable in-memory stream abstraction (`open_memstream` on POSIX, temp-file emulation on Windows/Xbox).
- **Important symbols/config:** `u_memstream_open/flush/close`, Windows `u_memstream_update_buffer`.
- **Dependencies:** stdio/stdlib, Windows temp file APIs.
- **Integration role:** Enables FILE*-based code to emit into dynamic buffers cross-platform.
- **Risks/study notes:** Windows path uses temp files + manual sync; caller must close to finalize buffer.

### `sources/graphics/mesa/src/util/memstream.h`
- **Purpose:** Public API/struct for memstream wrapper.
- **Important symbols/config:** `struct u_memstream`, `u_memstream_get`, open/flush/close declarations.
- **Dependencies:** stdio, platform PATH limits.
- **Integration role:** Header-facing abstraction used by formatting/serialization code.
- **Risks/study notes:** Windows struct contains extra state (`bufp`, `sizep`, temp path).

### `sources/graphics/mesa/src/util/mesa-blake3.c`
- **Purpose:** Mesa-friendly BLAKE3 utility wrappers (format/parse/compute/print/compare).
- **Important symbols/config:** `_mesa_blake3_compute`, `_mesa_blake3_format`, `_mesa_blake3_from_printed_string`.
- **Dependencies:** BLAKE3 API, `hex.h`, stdio/string.
- **Integration role:** Hash canonicalization for cache/database and debug tooling.
- **Risks/study notes:** Printed-string parser is strict on exact format/length.

### `sources/graphics/mesa/src/util/mesa-blake3.h`
- **Purpose:** BLAKE3 wrapper types/constants and inline init/update/final helpers.
- **Important symbols/config:** `blake3_hash`, `BLAKE3_HEX_LEN`, `BLAKE3_PRINTED_LEN`, `mesa_blake3` alias.
- **Dependencies:** bundled `blake3/blake3.h`.
- **Integration role:** Common hashing interface for callers that avoid direct BLAKE3 API coupling.
- **Risks/study notes:** API assumes fixed output size conventions.

### `sources/graphics/mesa/src/util/mesa_cache_db.c`
- **Purpose:** Single-file-pair disk cache database (`mesa_cache.db` + `mesa_cache.idx`) with locking, reload, compaction, and LRU-based eviction scoring.
- **Important symbols/config:** file headers (`MESA_DB` magic/version/uuid), index/hash structs, `mesa_db_lock/unlock`, `mesa_db_compact`, `mesa_cache_db_entry_*`, `MESA_DISK_CACHE_DATABASE_EVICTION_SCORE_2X_PERIOD`.
- **Dependencies:** `crc32`, `hash_table_u64`, `simple_mtx`, `os_time`, file APIs, `u_qsort`, ralloc.
- **Integration role:** Backend for shader/disk cache persistence on non-Windows.
- **Risks/study notes:** Complex failure handling intentionally “zap and rebuild”; index keyed by 64-bit hash of 160-bit key (full key checked on read/remove); maintenance-sensitive due to file offsets/compaction invariants.

### `sources/graphics/mesa/src/util/mesa_cache_db.h`
- **Purpose:** Public API/types for cache DB; non-Windows real API and Windows stubs.
- **Important symbols/config:** `struct mesa_cache_db`, `struct mesa_cache_db_file`, open/read/write/remove/eviction APIs.
- **Dependencies:** `detect_os.h`, `simple_mtx.h`.
- **Integration role:** Abstracts persistent cache operations from higher-level cache logic.
- **Risks/study notes:** Windows build compiles but returns no-op/false for all operations.

### `sources/graphics/mesa/src/util/mesa_cache_db_multipart.c`
- **Purpose:** Multipart wrapper distributing cache entries across N per-part DB directories.
- **Important symbols/config:** `MESA_DISK_CACHE_DATABASE_NUM_PARTS` default 50, lazy per-part init, victim selection by `mesa_cache_db_eviction_score`.
- **Dependencies:** `mesa_cache_db.*`, `simple_mtx`, `u_debug`, filesystem (`mkdir`).
- **Integration role:** Scales contention/capacity versus single DB file pair.
- **Risks/study notes:** Linux/Unix-only path; lazy init and part probing add overhead; global part selection heuristics may imbalance workloads.

### `sources/graphics/mesa/src/util/mesa_cache_db_multipart.h`
- **Purpose:** API and state struct for multipart DB manager.
- **Important symbols/config:** `parts[]`, `num_parts`, `last_read_part`, `last_written_part`, entry ops.
- **Dependencies:** `mesa_cache_db.h`, `simple_mtx.h`.
- **Integration role:** Thin orchestration layer over per-part DBs.
- **Risks/study notes:** `volatile` fields are advisory; synchronization still relies on explicit mutex/DB locks.

### `sources/graphics/mesa/src/util/meson.build`
- **Purpose:** Build graph for `src/util` static libraries, generated sources, optional features, and tests.
- **Important symbols/config:** `files_mesa_util`, `_libmesa_util`, `idep_mesautil`, architecture-specific cache_ops, optional deps (`libdrm`, `perfetto`, `gpuvis`, `sysprof`), extensive util tests.
- **Dependencies:** Meson options/deps across zlib/zstd/threads/clock/etc.
- **Integration role:** Central composition point wiring util sources into Mesa build outputs.
- **Risks/study notes:** Conditional compilation footprint is large; platform/feature matrix can hide rarely-tested branches.

### `sources/graphics/mesa/src/util/os_drm.h`
- **Purpose:** Inlinable wrappers for DRM ioctls analogous to libdrm command helpers.
- **Important symbols/config:** `drm_ioctl`, `drm_ioctl_write`, `drm_ioctl_write_read`.
- **Dependencies:** `xf86drm.h`, `ioctl`, errno.
- **Integration role:** Avoids libdrm wrapper overhead and centralizes EINTR/EAGAIN retry pattern.
- **Risks/study notes:** Linux-oriented; explicitly excluded on Windows.

### `sources/graphics/mesa/src/util/os_file.c`
- **Purpose:** Cross-platform file utilities: unique create, cloexec dup, full-file read, fd identity checks, mkdir.
- **Important symbols/config:** `os_file_create_unique`, `os_dupfd_cloexec`, `os_read_file`, `os_same_file_description`.
- **Dependencies:** OS-specific syscalls (`fcntl`, `kcmp`, `epoll`, `sysctl`, Win CRT).
- **Integration role:** Shared low-level file/FD behavior for cache, sync, and misc utilities.
- **Risks/study notes:** Many OS-specific fallbacks; correctness depends on nuanced errno/sentinel handling in each path.

### `sources/graphics/mesa/src/util/os_file.h`
- **Purpose:** API contract for file helpers.
- **Important symbols/config:** read/dup/create/same-description/mkdir declarations and semantics.
- **Dependencies:** stdio/bool.
- **Integration role:** Uniform interface for util callers.
- **Risks/study notes:** `os_same_file_description` can return “unknown” (`<0`), callers must handle tri-state.

### `sources/graphics/mesa/src/util/os_file_notify.c`
- **Purpose:** Linux file notifier using `inotify` + worker thread + `eventfd` shutdown.
- **Important symbols/config:** `os_file_notifier_create/destroy`, callback contract `(created, deleted, dir_deleted)`.
- **Dependencies:** Linux inotify/eventfd/poll, `u_thread`, `log`.
- **Integration role:** Runtime config/file-reload style workflows.
- **Risks/study notes:** Linux-only implementation; callback can receive frequent events and must be robust/non-blocking.

### `sources/graphics/mesa/src/util/os_file_notify.h`
- **Purpose:** Public API for file notification mechanism.
- **Important symbols/config:** opaque `os_file_notifier_t`, `os_file_notify_cb`, create/destroy docs.
- **Dependencies:** stdbool/stdio.
- **Integration role:** Interface abstraction over platform-specific notifier backend.
- **Risks/study notes:** Behavior guarantees include startup callback and stop-after-directory-deletion semantics.

### `sources/graphics/mesa/src/util/os_memory.h`
- **Purpose:** Top-level include selecting std-C memory backend.
- **Important symbols/config:** includes `os_memory_stdc.h`.
- **Dependencies:** downstream memory headers.
- **Integration role:** central memory abstraction entrypoint.
- **Risks/study notes:** Minimal wrapper; behavior comes from included backend headers.

### `sources/graphics/mesa/src/util/os_memory_aligned.h`
- **Purpose:** Aligned allocation/reallocation helpers with POSIX and fallback implementations.
- **Important symbols/config:** `os_malloc_aligned`, `os_free_aligned`, `os_realloc_aligned`.
- **Dependencies:** `u_overflow.h`, stdlib, base `os_malloc/os_free`.
- **Integration role:** SIMD/driver structures requiring alignment.
- **Risks/study notes:** Fallback stores original pointer before aligned block; misuse/free mismatch is dangerous.

### `sources/graphics/mesa/src/util/os_memory_debug.h`
- **Purpose:** Debug allocation wrappers and memory checking interfaces.
- **Important symbols/config:** `debug_malloc/calloc/free/realloc`, leak tagging/check APIs, macro overrides for `os_*`.
- **Dependencies:** debug implementation elsewhere, `os_memory_aligned.h`.
- **Integration role:** Optional instrumentation for memory diagnostics.
- **Risks/study notes:** Macro redirection changes global allocation behavior in translation units including this path.

### `sources/graphics/mesa/src/util/os_memory_fd.c`
- **Purpose:** POSIX shared-memory FD allocation/import/map helpers with embedded metadata header and driver-id validation.
- **Important symbols/config:** `struct memory_header`, `os_malloc_aligned_fd`, `os_import_memory_fd`, `os_map_memory_fd_placed`, `os_free_fd`.
- **Dependencies:** mmap/fcntl/anon-file, BLAKE3, overflow helpers.
- **Integration role:** Cross-process/shared-memory transport with provenance checking.
- **Risks/study notes:** Validation is based on driver-id hash prefix (UUID-sized); wrong driver_id breaks import compatibility.

### `sources/graphics/mesa/src/util/os_memory_fd.h`
- **Purpose:** API declarations for fd-backed memory helpers.
- **Important symbols/config:** import/map/aligned-fd/free declarations.
- **Dependencies:** requires inclusion via `os_memory.h`.
- **Integration role:** public surface for shared-memory FD workflows.
- **Risks/study notes:** Contract requires matching `driver_id` across producer/consumer.

### `sources/graphics/mesa/src/util/os_memory_stdc.h`
- **Purpose:** Standard C memory backend, plus platform-specific aligned/fd extensions.
- **Important symbols/config:** macros mapping to `malloc/calloc/free/realloc`; Windows aligned variants; POSIX includes aligned + fd helpers.
- **Dependencies:** libc, OS detection, other memory headers.
- **Integration role:** default allocator abstraction for util.
- **Risks/study notes:** `os_realloc` ignores `_old_size` intentionally; macro semantics differ from function APIs.

### `sources/graphics/mesa/src/util/os_misc.c`
- **Purpose:** Misc OS services: logging sink, env/property option access, cached options, memory/page-size queries.
- **Important symbols/config:** `os_log_message`, `os_get_option*`, `os_get_option_cached` hash table cache, `os_set_option`, physical/available memory helpers.
- **Dependencies:** `hash_table`, `simple_mtx`, `os_file`, `u_debug`, many OS APIs.
- **Integration role:** Central runtime config and platform introspection utility.
- **Risks/study notes:** Option cache is sticky (later env changes ignored by cached accessor); broad platform branching increases maintenance complexity.

### `sources/graphics/mesa/src/util/os_misc.h`
- **Purpose:** API declarations/macros for misc OS utilities.
- **Important symbols/config:** `os_break`, `os_abort`, option getters/setters, memory/page info APIs.
- **Dependencies:** OS/arch detection headers.
- **Integration role:** Common header for runtime behavior and diagnostics helpers.
- **Risks/study notes:** `os_get_option` return value lifetime caveats are explicit; callers should prefer dup/cached variants where needed.

### `sources/graphics/mesa/src/util/os_mman.h`
- **Purpose:** OS-independent mmap/munmap wrapper with large-file handling notes.
- **Important symbols/config:** `os_mmap`, `os_munmap`, Android 32-bit `mmap64` path.
- **Dependencies:** POSIX `sys/mman.h`, OS detection.
- **Integration role:** portability shim for memory mapping users.
- **Risks/study notes:** POSIX-only support; unsupported OS triggers compile-time error.

### `sources/graphics/mesa/src/util/os_socket.c`
- **Purpose:** Small socket abstraction; real implementation for Linux abstract UNIX sockets and stubs elsewhere.
- **Important symbols/config:** `os_socket_listen_abstract`, `os_socket_accept/send/recv`, `os_socket_block/close`.
- **Dependencies:** Linux socket/fcntl/unix headers.
- **Integration role:** Internal IPC helpers where abstract sockets are desired.
- **Risks/study notes:** Non-Linux path is hard-disabled (`ENOSYS` behavior); Linux `sun_path` truncation handling depends on caller path size.

### `sources/graphics/mesa/src/util/os_socket.h`
- **Purpose:** Public socket helper declarations with cross-compiler `ssize_t` handling.
- **Important symbols/config:** listen/accept/send/recv/block/close API.
- **Dependencies:** stdio/bool + unistd or Win typedef compatibility.
- **Integration role:** stable interface over per-OS implementation.
- **Risks/study notes:** API availability is platform-dependent at runtime (stubbed on non-Linux).

### `sources/graphics/mesa/src/util/os_time.c`
- **Purpose:** Monotonic time, sleeps, timeout helpers, and busy-wait-until-zero utilities.
- **Important symbols/config:** `os_time_get_nano`, `os_time_sleep`, `os_time_get_absolute_timeout`, `os_wait_until_zero*`.
- **Dependencies:** `c11/time.h`, OS clock/sleep APIs, atomic helpers.
- **Integration role:** Timing primitive used across synchronization and cache logic.
- **Risks/study notes:** Wait loops can spin/yield depending on platform and timeout mode; correctness assumes monotonic clock behavior.

### `sources/graphics/mesa/src/util/os_time.h`
- **Purpose:** Public API and inline helpers/constants for time utilities.
- **Important symbols/config:** `ONE_SECOND_IN_NS`, `OS_TIMEOUT_INFINITE`, `os_time_timeout` overflow-aware logic, `os_localtime`.
- **Dependencies:** stdint/stdbool/time.
- **Integration role:** shared timeout/sleep/time arithmetic contract.
- **Risks/study notes:** Mixed absolute/relative timeout APIs require careful caller discipline.

