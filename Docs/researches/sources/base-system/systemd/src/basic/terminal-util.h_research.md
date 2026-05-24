# Research: sources/base-system/systemd/src/basic/terminal-util.h

Source group: `group-008586-f6518889a547`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/basic/stdio-util.h`
- Purpose: Small formatting-safety helpers around `snprintf`/`asprintf` plus `va_list` advancement.
- Important symbols/configuration: `snprintf_ok()`, `xsprintf` (asserts on truncation), `asprintf_safe()`, `VA_FORMAT_ADVANCE(format, ap)` using `parse_printf_format()`.
- Dependencies: glibc `<printf.h>` internals (`PA_*`, `PA_FLAG_*`), project assert/macros (`ELEMENTSOF`, `HAS_FEATURE_MEMORY_SANITIZER`).
- Integration role: Common low-level formatting API used by other basic modules for safer fixed-buffer writes and vararg plumbing.
- Risks: `VA_FORMAT_ADVANCE` is libc/ABI-sensitive and capped at 128 parsed args; unknown format classes trigger `assert_not_reached()`.
- Study notes: Trace where `xsprintf` is preferred over raw `snprintf` to understand systemd’s truncation policy.

### `sources/base-system/systemd/src/basic/strbuf.c`
- Purpose: Deduplicating string buffer backed by a reverse trie to reuse identical strings and suffix tails.
- Important symbols/configuration: `strbuf_new/free/complete`, `strbuf_add_string_full()`, `bubbleinsert()` with sorted children for `typesafe_bsearch`.
- Dependencies: `alloc-util.h` (`new`, `new0`, `GREEDY_REALLOC`, `TAKE_PTR`), `sort-util.h`, C string/memory ops.
- Integration role: Space-optimization primitive for large token/string sets (noted in udev rules comment).
- Risks: `children_count` is `uint8_t` (branch fanout limit concerns), trie cleanup after `strbuf_complete()` makes further adds invalid, subtle offset arithmetic needs careful invariants.
- Study notes: Read with `strbuf.h` to map stats fields (`in_len`, `dedup_len`, `nodes_count`) to dedup effectiveness.

### `sources/base-system/systemd/src/basic/strbuf.h`
- Purpose: Public API/types for the deduplicating trie-backed string buffer.
- Important symbols/configuration: `struct strbuf`, `struct strbuf_node`, `struct strbuf_child_entry`, `strbuf_add_string()` inline wrapper with `SIZE_MAX`.
- Dependencies: `basic-forward.h`, cleanup helper macro `DEFINE_TRIVIAL_CLEANUP_FUNC`.
- Integration role: Declares ownership/lifecycle contract consumed by modules that accumulate many repeated strings.
- Risks: Exposed `uint8_t children_count` and mutable struct fields require callers to treat internals as implementation details.
- Study notes: Check all call sites for proper `strbuf_complete()` usage before discard/serialization stages.

### `sources/base-system/systemd/src/basic/string-table.c`
- Purpose: Generic enum/index ↔ string lookup helpers, including boolean and numeric fallback parsing.
- Important symbols/configuration: `string_table_lookup_to_string`, `_from_string`, `_with_boolean`, `_fallback` variants.
- Dependencies: `parse_boolean`, `safe_atou`, `asprintf_safe`, `streq_ptr`.
- Integration role: Shared implementation behind many generated `*_to_string()`/`*_from_string()` APIs across systemd.
- Risks: Linear search (`O(n)`) for reverse lookup; fallback parser only accepts bounded unsigned numeric forms.
- Study notes: Pair with macro layer in `string-table.h` to understand how per-enum helpers are generated.

### `sources/base-system/systemd/src/basic/string-table.h`
- Purpose: Macro framework for defining string-table conversion functions with optional boolean/numeric fallback behavior.
- Important symbols/configuration: `DEFINE_STRING_TABLE_LOOKUP*` family, `DUMP_STRING_TABLE`.
- Dependencies: `basic-forward.h`, stdio, lookup functions from `string-table.c`.
- Integration role: Standardizes conversion APIs and reduces repeated boilerplate in enum-heavy modules.
- Risks: Macro-generated `name##_from_string` collisions if multiple macro variants are mixed for one symbol.
- Study notes: Expand one macro manually when debugging type/scope issues in generated conversion functions.

### `sources/base-system/systemd/src/basic/string-util.c`
- Purpose: Core string toolbox: trimming, case ops, replacement, safe duplication, line/token utilities, UTF-8/ANSI-aware ellipsizing, and validation.
- Important symbols/configuration: `ellipsize_mem`, `cellescape`, `strip_tab_ansi`, `strextend*`, `string_is_safe`, `strlevenshtein`, `make_cstring`.
- Dependencies: Broad basic stack (`utf8`, `extract-word`, `memstream`, `path/util`, `locale`, `log`, `strv`, etc.).
- Integration role: Foundational utility layer used almost everywhere for parsing, formatting, and sanitization.
- Risks: Many APIs mutate buffers in place; ANSI parsing intentionally partial; performance can degrade on repeated realloc/linear scans for large strings.
- Study notes: Group functions by behavior (in-place mutation vs allocation vs validation) before reuse to avoid ownership bugs.

### `sources/base-system/systemd/src/basic/string-util.h`
- Purpose: Public declarations and inline/macro convenience wrappers for string operations.
- Important symbols/configuration: conversion helpers (`strnull`, `empty_to_null`), builders (`strjoin`, `strextend*`), safety flags (`StringSafeFlags`), search helpers (`find_line*`, `strrstr*`).
- Dependencies: `alloc-util.h`, `basic-forward.h`, exported `../fundamental/string-util.h`.
- Integration role: Stable entrypoint for string primitives and conventions across basic and higher layers.
- Risks: Heavy macro use (`strjoina`, `strrepa`, generic const-casting wrappers) can obscure lifetime/stack-allocation limits.
- Study notes: Review flag semantics in `string_is_safe()` before applying to user-controlled input paths.

### `sources/base-system/systemd/src/basic/strv.c`
- Purpose: Comprehensive utilities for NULL-terminated string vectors (search, copy, split/join, append/consume, set-like ops, hashmap integration).
- Important symbols/configuration: `strv_extend*_with_size`, `strv_split_*`, `strv_sort_uniq`, `strv_find_closest`, `string_strv_hashmap_put/remove`.
- Dependencies: parsing/extraction, escaping, hashmap, UTF-8 width, sorting, logging, `string-util`.
- Integration role: Main container helper for argument lists, config lists, environment-like pairs, and tokenized text.
- Risks: Ownership-sensitive APIs (`extend` vs `consume`); duplicate filtering and contains checks are often `O(n²)`; partial rollback complexity on allocation failure.
- Study notes: Standardize internal usage on `_with_size` variants in hot paths to avoid repeated length scans.

### `sources/base-system/systemd/src/basic/strv.h`
- Purpose: Public API/macros for `strv` management and iteration patterns.
- Important symbols/configuration: `STRV_FOREACH_*`, `STRV_IGNORE`/`STRV_IFNOTNULL`, `STR_IN_SET` helpers, cleanup/replacement macros.
- Dependencies: `basic-forward.h`, exported `../fundamental/strv.h`.
- Integration role: Defines the idiomatic list abstraction used pervasively in systemd code.
- Risks: Macro-heavy interface can hide evaluation/order pitfalls; callers must follow ownership semantics of consume/push APIs.
- Study notes: Learn the iterator macros and sentinel conventions first; many higher-level modules assume them.

### `sources/base-system/systemd/src/basic/strxcpyx.c`
- Purpose: Bounded string copy/concat primitives that always track remaining capacity and truncation.
- Important symbols/configuration: `strnpcpy_full`, `strpcpy_full`, `strpcpyf_full`, `strpcpyl_full`, plus stack-buffer variants `strnscpy_full`/`strscpyl_full`.
- Dependencies: libc `vsnprintf`, `mempcpy`, varargs, assertions.
- Integration role: Safer alternative to ad-hoc `strncpy`/`strcat` patterns in fixed buffers.
- Risks: `size==0` intentionally no-ops (no terminator written); callers must honor returned remaining size and truncation flags.
- Study notes: Follow destination-pointer advancement semantics carefully in chained append code.

### `sources/base-system/systemd/src/basic/strxcpyx.h`
- Purpose: Declarations and convenience wrappers for bounded copy/append helpers.
- Important symbols/configuration: `_full` APIs with optional `ret_truncated`, shorthand macros (`strpcpyf`, `strpcpyl`, `strscpyl`).
- Dependencies: `basic-forward.h`.
- Integration role: Public contract for fixed-buffer construction in basic and adjacent modules.
- Risks: Macro wrappers hide `NULL` truncation pointer defaults; misuse can silently drop truncation signal.
- Study notes: Prefer `_full` forms in new code when truncation reporting matters.

### `sources/base-system/systemd/src/basic/sync-util.c`
- Purpose: fsync/sync helpers for files, parent directories, and paths.
- Important symbols/configuration: `fsync_directory_of_file`, `fsync_full`, `fsync_path_at`, `fsync_parent_at`, `fsync_path_and_parent_at`, `syncfs_path`.
- Dependencies: fd/path/fs utilities (`fd_get_path`, `open_parent`, `fd_is_opath`), errno/log wrappers.
- Integration role: Durability primitive used after file updates/renames to improve crash consistency.
- Risks: Behavior differs by fd type (`-ENOTTY` paths ignored by some wrappers); `/proc` unavailability can skip parent syncing.
- Study notes: Validate caller expectations around syncing data-only vs data+directory metadata.

### `sources/base-system/systemd/src/basic/sync-util.h`
- Purpose: Public declarations for sync helpers.
- Important symbols/configuration: path-based and fd-based fsync/syncfs APIs.
- Dependencies: `basic-forward.h`.
- Integration role: Thin interface boundary for persistence operations.
- Risks: None in header itself beyond exposing semantics that vary by file type/context.
- Study notes: Use with `sync-util.c` to choose the minimal durability scope required by each write flow.

### `sources/base-system/systemd/src/basic/sysctl-util.c`
- Purpose: Read/write helpers for `/proc/sys` keys, including IP/interface-specific property builders.
- Important symbols/configuration: `sysctl_normalize`, `sysctl_write_full`, `sysctl_read`, `sysctl_write_ip_property*`, neighbor-property helpers, shadow hashmap updates.
- Dependencies: file I/O, path simplification/normalization, AF helpers, interface-name validation, parse helpers.
- Integration role: Centralizes sysctl path formation, validation, logging, and write/read behavior.
- Risks: Normalization logic intentionally swaps `.` and `/` in specific cases; shadow map can diverge from kernel state if write fails later.
- Study notes: Track `shadow` lifecycle in callers that batch/apply sysctl settings and need rollback/reporting.

### `sources/base-system/systemd/src/basic/sysctl-util.h`
- Purpose: Public sysctl API and typed convenience writers.
- Important symbols/configuration: `sysctl_write*`/`read*` prototypes, `DEFINE_SYSCTL_WRITE_IP_PROPERTY` macro-generated typed writers, `xsprintf` dependency.
- Dependencies: `basic-forward.h`, `stdio-util.h`.
- Integration role: Exposes reusable sysctl operations with consistent formatting and type conversion.
- Risks: Macro-generated formatters depend on correct `format`/type pairing.
- Study notes: Prefer typed wrappers (`_boolean`, `_uint32`, macro-generated) to avoid manual conversion bugs.

### `sources/base-system/systemd/src/basic/syslog-util.c`
- Purpose: Syslog priority parsing and facility/level string-table conversions; log namespace validation.
- Important symbols/configuration: `syslog_parse_priority`, `log_facility_unshifted_table`, `log_level_table`, `log_namespace_name_valid`.
- Dependencies: syslog constants, string-table macros, safe-string checks, unit instance validation, `sd-id128` sizing constants.
- Integration role: Bridges textual log config/input with numeric syslog semantics.
- Risks: Priority parser is strict and returns “not parsed” (`0`) for many malformed forms; caller must distinguish parse-fail vs no-prefix.
- Study notes: Confirm call-site handling of `with_facility` mode, since it preserves existing facility bits when disabled.

### `sources/base-system/systemd/src/basic/syslog-util.h`
- Purpose: Declarations for syslog conversion/parsing/validation helpers.
- Important symbols/configuration: `DECLARE_STRING_TABLE_LOOKUP_WITH_FALLBACK` usage for facility/level APIs.
- Dependencies: `basic-forward.h`.
- Integration role: Public interface consumed by logging/config parsing layers.
- Risks: Header typo in parameter name (`faciliy`) is cosmetic but worth noting for grep consistency.
- Study notes: Pair with generated lookup macros from `string-table.h` to trace actual function bodies.

### `sources/base-system/systemd/src/basic/terminal-util.c`
- Purpose: Large terminal/TTY control module: acquisition/release, resets, interactive input, VT ops, terminal querying, and console environment detection.
- Important symbols/configuration: `acquire_terminal` flags/modes, `terminal_reset_*`, `ask_string_full`, `show_menu`, `terminal_get_size` (CSI18/DSR), DCS terminfo query, cache globals (`cached_columns/lines/on_tty`).
- Dependencies: extensive Linux-specific APIs (`ioctl` VT/KD/TIOC*), inotify/poll/termios, many basic helpers (fd, fs, namespace, parsing, utf8, ansi).
- Integration role: Core runtime terminal abstraction used for boot/runtime console handling, interactive prompts, and TTY-safe behavior.
- Risks: Highly stateful terminal mode transitions; timing-sensitive ANSI query parsing; platform/kernel behavior differences can cause partial capability fallback.
- Study notes: Study by subsystem (interactive I/O, VT management, ANSI query parsers, PTY helpers) rather than linearly; many cleanup patterns rely on scoped cleanup macros.

### `sources/base-system/systemd/src/basic/terminal-util.h`
- Purpose: Public API/constants/types for terminal and VT handling.
- Important symbols/configuration: ANSI sequence constants (`ANSI_OSC`, `ANSI_ST`), `AcquireTerminalFlags`, `TerminalResetFlags`, `TERMIOS_NULL`, cleanup helper `CLEANUP_TERMIOS_RESET`, defaults like `FALLBACK_TERM`, `VTNR_MAX`.
- Dependencies: `basic-forward.h`.
- Integration role: Contract for higher-level components needing TTY detection, querying, resets, PTY allocation, and console policy decisions.
- Risks: API surface is broad; misuse of flag combinations or query functions on non-matching fds leads to subtle runtime failures.
- Study notes: Treat this header as capability map; then trace specific workflows in `terminal-util.c` (e.g., acquire/reset/query/restore) for correct call ordering.

