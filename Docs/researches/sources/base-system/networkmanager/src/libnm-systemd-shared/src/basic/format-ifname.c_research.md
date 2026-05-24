# Research: sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/format-ifname.c

Source group: `group-004062-e38fe77431c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fileio.c`
- **Purpose:** Low-level file/stream helpers for safe open/read/flush and text output formatting, with special handling for virtual kernel files and optional UNIX-socket reads.
- **Important symbols/configuration:** `READ_FULL_BYTES_MAX` (~64MiB), `READ_VIRTUAL_BYTES_MAX` (~4MiB-2), `READ_FULL_FILE_ENCODED_STRING_AMPLIFICATION_BOUNDARY`; active functions include `read_virtual_file_at()`, `read_full_stream_full()`, `read_full_file_full()`, `xfopenat_full()`, `fopen_mode_to_flags()`, `warn_file_is_world_accessible()`.
- **Dependencies:** stdio/syscalls plus internal helpers (`fd-util`, `socket-util`, `hexdecoct`, `parse-util`, `string-util`, `sync-util`, logging).
- **Integration role:** Core utility layer used by higher modules to read config/state files consistently (including procfs/sysfs semantics) and to normalize `FILE*` behavior (`__fsetlocking` by-caller mode).
- **Risks:** Many APIs are inside `#if 0 /* NM_IGNORED */` here while still declared in headers; integration must ensure only compiled symbols are referenced in this build variant. `read_virtual_file_at()` intentionally treats truncation as non-fatal (`0` return), which callers must interpret correctly.
- **Study notes:** Key subtlety is single-`read()` strategy for kernfs “raw” files and strict embedded-NUL checks when caller omits `ret_size`.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fileio.h`
- **Purpose:** Public interface for file IO helpers (write/read whole file, virtual file, line parsing, `xfopenat`, flush helpers, formatting writes).
- **Important symbols/configuration:** `WriteStringFileFlags`, `ReadFullFileFlags`, `XfopenFlags`, `LONG_LINE_MAX`, many convenience inlines (`read_full_file()`, `read_virtual_file_fd()`, etc.).
- **Dependencies:** `macro.h`, `time-util.h`, POSIX headers.
- **Integration role:** Central contract for IO usage style across the shared basic library.
- **Risks:** Header exposes functions currently compiled out in this fork (`NM_IGNORED` blocks in `fileio.c`), so portability across build variants depends on matching compile units/ifdeffing at call sites.
- **Study notes:** Flag combinations encode behavior contracts (security wipe, socket connect fallback, size enforcement) that propagate into many callers.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/format-ifname.c`
- **Purpose:** Convert interface index to name, with optional fallback formatting when name lookup fails.
- **Important symbols/configuration:** `format_ifname_full()`, `format_ifname_full_alloc()`, compile-time size assertion using `IF_NAMESIZE`.
- **Dependencies:** `if_indextoname(3)`, `snprintf_ok()`, `strdup_to()`.
- **Integration role:** Small adapter for user-facing/log-facing interface identity formatting.
- **Risks:** Fallback to numeric string only happens if flags permit; otherwise system errno from `if_indextoname` propagates.
- **Study notes:** `FORMAT_IFNAME_IFINDEX_WITH_PERCENT` is useful for contexts expecting `%ifindex` token style.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/format-ifname.h`
- **Purpose:** API and convenience macros/wrappers for ifindex formatting.
- **Important symbols/configuration:** `FormatIfnameFlag` enum, inline wrappers `format_ifname()`, `FORMAT_IFNAME_FULL(...)` compound-literal macro.
- **Dependencies:** `<net/if.h>`.
- **Integration role:** Header-only ergonomics layer for callers needing stack-buffer or temporary literal-based formatting.
- **Risks:** Macro-returned pointers have block-lifetime semantics; misuse outside expression scope is unsafe.
- **Study notes:** Good example of “fast path stack buffer, optional heap dup” API pairing.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/format-util.c`
- **Purpose:** Human-readable byte-size formatting with IEC/SI and optional fractional digit.
- **Important symbols/configuration:** `format_bytes_full()`, suffix tables for IEC (`1024^n`) and SI (`1000^n`), flags controlling decimals and trailing `B`.
- **Dependencies:** `snprintf`, integer-safe helpers/macros.
- **Integration role:** Shared presentation helper used in logs/status output.
- **Risks:** Rounding is truncation-based (single decimal), not rounded-to-nearest; callers should not treat it as exact numeric serialization.
- **Study notes:** Handles `UINT64_MAX` as invalid sentinel (`NULL` return), so callers must check return.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/format-util.h`
- **Purpose:** Formatting macros/constants for IDs/types and byte-size helpers.
- **Important symbols/configuration:** `PID_FMT/UID_FMT/GID_FMT`, `RLIM_FMT/DEV_FMT/INO_FMT`, `FormatBytesFlag`, `FORMAT_BYTES_MAX`, `FORMAT_BYTES(...)` macro.
- **Dependencies:** compile-time `SIZEOF_*` config macros and `cgroup-util.h`.
- **Integration role:** Normalizes printf format specifiers across architectures.
- **Risks:** Heavy dependence on correct compile-time type-size defines; mismatch breaks format correctness.
- **Study notes:** Compound-literal macros are convenient but scope-limited.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fs-util.c`
- **Purpose:** Filesystem utility implementations (active subset: symlink reading, temp dir discovery, conservative rename, allocation retry, CIFS parsing, robust open/create helpers).
- **Important symbols/configuration:** `readlinkat_malloc()`, `tmp_dir()`, `conservative_renameat()`, `posix_fallocate_loop()`, `parse_cifs_service()`, `openat_report_new()`, `xopenat_full()`, `XOpenFlags` behavior.
- **Dependencies:** broad internal stack (`label`, `btrfs`, `fd-util`, `path-util`, `hostname-util`, `chattr-util`, logging, random).
- **Integration role:** Safety-focused FS primitive layer for higher-level persistence/config code.
- **Risks:** `openat_report_new()` loops with bounded retries; race-resistant but not race-proof under extreme churn. `conservative_renameat()` optimizes away rename by content-equality, which may suppress expected mtime/inotify changes.
- **Study notes:** `xopenat_full()` is key: combines creation policy, regular-file enforcement, labeling, NOCOW, and empty-path fd reopen semantics.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/fs-util.h`
- **Purpose:** Public interface for filesystem helpers and open/create policies.
- **Important symbols/configuration:** `MODE_INVALID`, pointer/mode conversion macros, `XOpenFlags`, many inline wrappers (`touch`, `symlink_atomic`, `xopenat`, etc.).
- **Dependencies:** `errno-util`, `lock-util`, `time-util`, `user-util`, POSIX headers.
- **Integration role:** Primary FS operations contract for shared/basic consumers.
- **Risks:** Like `fileio.h`, includes declarations for functions currently `NM_IGNORED` in this source variant; ABI/API expectations must match build profile.
- **Study notes:** `at_flags_normalize_*` helpers are useful guardrails against follow/nofollow flag contradictions.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/glyph-util.c`
- **Purpose:** Locale/terminal-aware glyph selection with ASCII fallbacks and optional emoji.
- **Important symbols/configuration:** `emoji_enabled()` cache logic using `SYSTEMD_EMOJI`, `TERM`, and UTF-8 locale; `glyph_full()` dual lookup table keyed by UTF capability and emoji gate.
- **Dependencies:** env and locale helpers (`getenv_bool`, `is_locale_utf8`), string macros.
- **Integration role:** Shared presentation layer for CLI/log decoration.
- **Risks:** Static cache means runtime environment changes after first call are ignored.
- **Study notes:** Emoji subset is additionally gated (`_GLYPH_FIRST_EMOJI`) so non-emoji UTF glyphs can still render under UTF locales when emoji are disabled.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/glyph-util.h`
- **Purpose:** Glyph enum/API definitions and convenience helpers.
- **Important symbols/configuration:** `Glyph` enum ordering, `_GLYPH_FIRST_EMOJI` boundary, `glyph()`, `optional_glyph()`, `glyph_check_mark*()` helpers.
- **Dependencies:** `macro.h`, `<errno.h>`.
- **Integration role:** Stable symbolic IDs that decouple callers from literal glyph strings.
- **Risks:** Enum order is effectively ABI for lookup table indexing; changes require synchronized table updates.
- **Study notes:** `_GLYPH_INVALID = -EINVAL` gives a standardized invalid sentinel pattern.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hash-funcs.c`
- **Purpose:** Canonical hash/compare functions and ready-made `hash_ops` descriptors for common key types.
- **Important symbols/configuration:** `string_hash_func`, `path_hash_func`, `trivial_hash_func`, `uint64_hash_func`, and multiple `DEFINE_HASH_OPS*` instances with destructor policies.
- **Dependencies:** `siphash24`, `path-util`, `strv`.
- **Integration role:** Plugs directly into hashmap/set implementation for behavior and memory ownership semantics.
- **Risks:** `path_hash_func` normalizes duplicate/trailing slashes; callers relying on bytewise path distinction must not use path ops.
- **Study notes:** `string_hash_func` includes terminating NUL in hash input, aligning with exact C-string identity semantics.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hash-funcs.h`
- **Purpose:** Defines `hash_ops` contract and macro machinery to generate type-safe hash-op descriptors.
- **Important symbols/configuration:** `struct hash_ops`, `DEFINE_HASH_OPS*` macro family, extern declarations for shared ops.
- **Dependencies:** `alloc-util.h`, `siphash24.h`, macro metaprogramming helpers (`UNIQ_T` etc.).
- **Integration role:** Shared abstraction layer between typed caller data and generic hashmap core.
- **Risks:** Macro misuse can silently cast incompatible function signatures; current wrappers mitigate but don’t eliminate all misuse.
- **Study notes:** Destructor-aware ops are central to leak-safe container ownership transfer patterns.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hashmap.c`
- **Purpose:** Full hashmap/set/ordered-hashmap engine using open addressing + Robin Hood linear probing, with optional debug instrumentation and iteration cache.
- **Important symbols/configuration:** load factor policy via `INV_KEEP_FREE`, DIB encodings (`DIB_RAW_*`), direct-vs-indirect storage optimization, shared/per-map siphash keys, iterator sentinels (`IDX_FIRST`, `IDX_NIL`), ordered list links for insertion order.
- **Dependencies:** hash ops, siphash, random key generation, mempool allocator, sorting, extraction/string utilities, debug/thread primitives.
- **Integration role:** Foundational container implementation used widely across basic/systemd-shared codepaths.
- **Risks:** Iterator validity rules are strict (especially under mutation); debug mode asserts catch misuse but release builds won’t. Complex resize/rehash logic is correctness-critical and sensitive to DIB invariants.
- **Study notes:** Distinguish semantics:
  - `Hashmap`: key→value, undefined iteration order.
  - `OrderedHashmap`: key→value + insertion order iteration.
  - `Set`: key-only, value == key conceptually.
  Also note tiny-map direct storage path avoids separate heap allocation until growth.

### `sources/base-system/networkmanager/src/libnm-systemd-shared/src/basic/hashmap.h`
- **Purpose:** Public API for hashmap/set/ordered-hashmap creation, mutation, iteration, merge/move, sorting dumps, and debug-aware wrappers.
- **Important symbols/configuration:** `Hashmap/OrderedHashmap/Set`, `Iterator`, `ITERATOR_FIRST`, type-checking cast macros (`HASHMAP_BASE`, `PLAIN_HASHMAP`), debug source-location plumbing macros.
- **Dependencies:** `hash-funcs.h`, `macro.h`.
- **Integration role:** Main consumer-facing container interface across repository modules.
- **Risks:** Many operations assume stable key identity during iteration; replacing equal keys with different pointers can violate iterator assumptions (handled internally but still delicate).
- **Study notes:** Read APIs treat `NULL` map as empty for convenience; write APIs still require allocated map or `*_ensure_*` helpers.

