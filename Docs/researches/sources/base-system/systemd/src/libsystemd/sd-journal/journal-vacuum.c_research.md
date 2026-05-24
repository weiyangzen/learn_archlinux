# Research: sources/base-system/systemd/src/libsystemd/sd-journal/journal-vacuum.c

Source group: `group-008707-6963e4e522a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-send.c`
- **Purpose:** Implements libsystemd’s client-side journal submission APIs (`sd_journal_print*`, `sd_journal_send*`, `sd_journal_perror*`, stream FD helpers), including structured fields and location metadata.
- **Important symbols/config:** `fd_plus_one` (process-wide shared datagram socket cache), `journal_fd()`, `SNDBUF_SIZE` (8 MiB), `ALLOCA_CODE_FUNC`, `sd_journal_sendv()` framing logic for embedded newlines.
- **Dependencies:** UNIX sockets, memfd/file-descriptor passing, string/iovec/fd utility layers (`memfd-util.h`, `socket-util.h`, `iovec-util.h`, etc.).
- **Integration role:** Core emission path to `/run/systemd/journal/socket`; fallback sends a sealed memfd via SCM_RIGHTS when datagrams are too large (`EMSGSIZE/ENOBUFS/EAGAIN`).
- **Risks:** Silent success on `ENOENT` can hide missing journald; stack-heavy `alloca` paths for large format output; strict field validation rejects malformed `KEY=VALUE`; shared global fd lifecycle is intentionally non-atomic in `close_journal_fd()` (debug/valgrind-only path).
- **Study notes:** Review newline payload encoding (field name + `\n` + LE64 length + payload + `\n`) and implicit `SYSLOG_IDENTIFIER` injection behavior.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-send.h`
- **Purpose:** Private declarations for journal send internals and stream path construction.
- **Important symbols/config:** `journal_fd_nonblock()`, `close_journal_fd()`, `journal_stream_path(log_namespace)` macro.
- **Dependencies:** `syslog-util.h` (`log_namespace_name_valid`, `strjoina` path assembly).
- **Integration role:** Provides async-signal-safe-ish path construction for `sd_journal_stream_fd*` (avoids heap allocation).
- **Risks:** Macro returns stack-backed `strjoina` pointer; must be used immediately within calling scope.
- **Study notes:** Namespace validation is centralized here; invalid namespace returns `NULL`.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-vacuum.c`
- **Purpose:** Deletes archived journal files based on size budget, file-count cap, and retention window.
- **Important symbols/config:** `VacuumInfo`, `vacuum_info_compare()`, `journal_file_empty()`, `patch_realtime()`, `journal_directory_vacuum()`.
- **Dependencies:** journal on-disk header layout (`Header`/`n_entries`), fs helpers (`unlinkat_deallocate`, `getcrtime_at`), timestamp helpers.
- **Integration role:** Used by journal maintenance/rotation to keep archive footprint bounded while preserving active files.
- **Risks:** Filename parsing is format-sensitive; unknown file names are intentionally skipped; deletion is best-effort with ratelimited warnings; ordering heuristics rely on filename timestamps patched with stat/creation times.
- **Study notes:** Archived `.journal` and corrupted `.journal~` are handled differently; empty archived files are aggressively deleted first regardless of thresholds.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-vacuum.h`
- **Purpose:** Exposes vacuum entry point.
- **Important symbols/config:** `journal_directory_vacuum(...)`.
- **Dependencies:** `sd-forward.h` types (`usec_t`, etc.).
- **Integration role:** Thin API boundary between journald logic and vacuum implementation.
- **Risks:** Callers must pass meaningful limits; all-zero limits short-circuit to no-op.
- **Study notes:** `oldest_usec` is output-only and updated based on surviving archived set.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-verify.c`
- **Purpose:** Deep integrity verification for journal files: structural checks, cross-reference checks, hash validation, and optional sealing/HMAC validation.
- **Important symbols/config:** `journal_file_object_verify()`, `verify_entry_array()`, `verify_data_hash_table()`, `contains_uint64()` (binary search over offset caches), `journal_file_verify()`.
- **Dependencies:** journal object model (`journal-def.h`, `journal-file.h`), decompression backends, mmap cache, optional gcrypt sealing verification.
- **Integration role:** Backend for tools/paths that validate corruption and authenticity of `.journal` files.
- **Risks:** Complex multi-pass logic; verification can be expensive on large files; sealed files require key or return `-ENOKEY`; unknown compatible flags fail verification (`-EOPNOTSUPP`).
- **Study notes:** Two-pass design is key: pass 1 validates objects/counters and builds offset indexes; pass 2 verifies referenced graph consistency (entry arrays and hash chains). Progress UI is TTY-gated.

### `sources/base-system/systemd/src/libsystemd/sd-journal/journal-verify.h`
- **Purpose:** Declaration for journal verification API.
- **Important symbols/config:** `journal_file_verify(...)`.
- **Dependencies:** `JournalFile` type from `journal-file.h`.
- **Integration role:** Public internal contract for verifier callers.
- **Risks:** Output timestamps (`first_contained/last_validated/last_contained`) depend on header/sealing state.
- **Study notes:** `last_validated` only meaningful when sealing verification is compiled/enabled.

### `sources/base-system/systemd/src/libsystemd/sd-journal/lookup3.c`
- **Purpose:** Vendored Bob Jenkins lookup3 non-cryptographic hash implementation with renamed symbols.
- **Important symbols/config:** `mix`/`final` macros, `jenkins_hashword*`, `jenkins_hashlittle*`, `jenkins_hashbig`, `VALGRIND_LIKE` guarded tail handling.
- **Dependencies:** endianness macros, sanitizer/valgrind feature checks.
- **Integration role:** Hash primitive used by journal internals where fast table lookup/distribution matters.
- **Risks:** Not cryptographic; code uses performance-oriented tail tricks with conditional safer path under sanitizers/valgrind; heavy macro style can be error-prone to modify.
- **Study notes:** Endianness/alignment branches are the main behavior split; retain caution around intentional fallthrough switches.

### `sources/base-system/systemd/src/libsystemd/sd-journal/lookup3.h`
- **Purpose:** Hash API declarations and a 64-bit convenience combiner.
- **Important symbols/config:** `jenkins_hashword*`, `jenkins_hashlittle*`, `jenkins_hashbig`, inline `jenkins_hash64()`.
- **Dependencies:** `sd-forward.h` integer and annotation macros (`_pure_`).
- **Integration role:** Header-level entry for consumers of lookup3 functions.
- **Risks:** `jenkins_hash64()` is composition of two 32-bit non-crypto hashes, not a cryptographic digest.
- **Study notes:** `jenkins_hash64()` uses `hashlittle2` with zero seeds, then packs `{a,b}` into high/low 32 bits.

### `sources/base-system/systemd/src/libsystemd/sd-journal/meson.build`
- **Purpose:** Build-time generation of audit type mapping artifacts for sd-journal.
- **Important symbols/config:** `audit_type_list_txt` custom target (bash script + cpp include args), `audit_type_to_name` custom target (awk to `.inc`).
- **Dependencies:** `bash`, `awk`, `cpp`, `audit_sources`, meson custom_target capture.
- **Integration role:** Produces generated include consumed by audit-related source (`audit-type.c` path explained in comments).
- **Risks:** Toolchain/shell availability and script portability affect reproducibility.
- **Study notes:** File location rationale is explicit: meson include-directory behavior drives why target is defined in this subdir.

### `sources/base-system/systemd/src/libsystemd/sd-journal/mmap-cache.c`
- **Purpose:** Implements reusable mmap window cache per FD with category pinning and SIGBUS hardening.
- **Important symbols/config:** `MMapCache`, `MMapFileDescriptor`, `Window`, `WINDOW_SIZE` (8 MiB or page-sized in debug), `mmap_cache_fd_get()`, `mmap_cache_fd_pin()`, `mmap_cache_process_sigbus()`.
- **Dependencies:** hashmap/list infra, mmap/stat/fd utilities, SIGBUS queue helper (`sigbus.h`).
- **Integration role:** Shared low-level memory-mapping substrate for journal readers/verifiers to reduce remap churn and survive truncated/corrupt backing files.
- **Risks:** Linear scans across windows/fds in some paths; aggressive `MAP_FIXED` anonymous remap on SIGBUS assumes valid prior mapping addresses; API is not obviously thread-synchronized.
- **Study notes:** Category cache + reusable unused-window pool is the core optimization; ENOMEM recovery frees old unused windows and retries mmap.

### `sources/base-system/systemd/src/libsystemd/sd-journal/mmap-cache.h`
- **Purpose:** Public internal interface and category model for mmap cache.
- **Important symbols/config:** `MMapCacheCategory` enum maps object types plus `HEADER` and `PIN`; `type_to_category()`; fd add/get/pin/free APIs.
- **Dependencies:** `journal-def.h` object type constants; `sd-forward.h`.
- **Integration role:** Connects journal object readers to mmap cache without exposing internals.
- **Risks:** Incorrect category/size usage can cause misses or pin failures (`-EADDRNOTAVAIL`).
- **Study notes:** `assert_cc` ties enum range to object-type max, protecting mapping assumptions at compile time.

