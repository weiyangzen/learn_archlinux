# Research: sources/base-system/systemd/src/basic/filesystem-sets.py

Source group: `group-008581-6fed65ae5024`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/basic/errno-util.h`
- **Purpose:** Centralize errno handling patterns around systemd’s “negative errno return” convention and errno-preserving helpers.
- **Important symbols/configuration:** `RET_NERRNO()`, `RET_GATHER()`, `PROTECT_ERRNO`/`UNPROTECT_ERRNO`, `negative_errno()`, `errno_or_else()`, `STRERROR*` macros, and grouped classifiers like `ERRNO_IS_*`.
- **Dependencies:** Relies on `basic-forward.h` macros/types (`IN_SET`, `ABS`, `assert_return`, cleanup attrs) and libc errno/string APIs.
- **Integration role:** Used pervasively by low-level helpers to normalize syscall/libc error behavior and reduce repetitive error mapping code.
- **Risks:** Misuse of compound-literal string buffers (`STRERROR`) outside immediate expression scope; classifier APIs expect either negative or absolute errno forms depending on wrapper used.
- **Study notes:** `_DEFINE_ABS_WRAPPER` pattern is key: every `ERRNO_IS_NEG_*` has `ERRNO_IS_*` counterpart handling positive/negative inputs safely (except `INTMAX_MIN`).

### `sources/base-system/systemd/src/basic/escape.c`
- **Purpose:** Implement string escaping/unescaping utilities (C escapes, shell escaping, UTF-8-aware escaping, truncating display escapes).
- **Important symbols/configuration:** `cescape_char`, `cescape_length`, `cunescape_one`, `cunescape_length_with_prefix`, `xescape_full`, `octescape_full`, `decescape`, `shell_maybe_quote`, `quote_command_line`.
- **Dependencies:** `hexdecoct.h` (hex/octal codecs), `utf8.h` (validation/encoding), `strv.h`, `string-util.h`, allocation helpers.
- **Integration role:** Common formatting/parsing substrate for config parsing, logs, command-line rendering, and shell-safe argument construction.
- **Risks:** Behavior depends on flags (`UNESCAPE_RELAX`, `SHELL_ESCAPE_POSIX`, `XESCAPE_FORCE_ELLIPSIS`); callers must avoid assuming strict reversibility across all escape modes.
- **Study notes:** `xescape_full` tracks two previous write positions to fit `...` without splitting an escape atom; `shell_maybe_quote` chooses no-quote fast-path when safe.

### `sources/base-system/systemd/src/basic/escape.h`
- **Purpose:** Public interface and policy constants for escaping/unescaping and shell quoting.
- **Important symbols/configuration:** `SHELL_NEED_ESCAPE`, `SHELL_NEED_QUOTES`, `SHELL_NEED_ESCAPE_POSIX`; enums `UnescapeFlags`, `ShellEscapeFlags`, `XEscapeFlags`.
- **Dependencies:** `basic-forward.h` for basic types/macros.
- **Integration role:** Shared contract between parsers/formatters and callers choosing strict vs relaxed escaping semantics.
- **Risks:** Flag combinations materially change parse tolerance and output compatibility (POSIX `$''` vs regular quotes).
- **Study notes:** Inline wrappers (`cescape`, `cunescape`, `xescape`, `octescape`) set default “whole string” behavior (`SIZE_MAX` length).

### `sources/base-system/systemd/src/basic/ether-addr-util.c`
- **Purpose:** Parse, format, validate, compare, and hash hardware/MAC-like addresses.
- **Important symbols/configuration:** `hw_addr_to_string_full`, `parse_hw_addr_full`, `parse_ether_addr`, `hw_addr_is_valid`, `hw_addr_ensure_broadcast`, hash ops definitions.
- **Dependencies:** Linux net headers (`ethernet.h`, `if_arp.h`), `in-addr-util.h` for IPv4/IPv6 parsing fallback, `siphash24.h`, memory/string helpers.
- **Integration role:** Normalizes handling of Ethernet, Infiniband, and tunnel-address-like formats for networking components.
- **Risks:** `expected_len` semantics are nuanced (`0`, `SIZE_MAX`, explicit lengths); accepts IPv4/IPv6 text in some modes, which can surprise callers expecting only hex-separated hardware syntax.
- **Study notes:** Parser infers format by first separator (`.`, `:`, `-`) and field width; dotted form uses 2-byte fields.

### `sources/base-system/systemd/src/basic/ether-addr-util.h`
- **Purpose:** Type definitions and API surface for generic hardware address operations.
- **Important symbols/configuration:** `struct hw_addr_data` union, `HW_ADDR_TO_STRING_MAX`, `HW_ADDR_TO_STR*`/`ETHER_ADDR_TO_STR` stack-buffer macros, `HardwareAddressToStringFlags`.
- **Dependencies:** Linux infiniband + standard inet/ethernet headers; `basic-forward.h`.
- **Integration role:** Canonical data model for passing variable-length hardware addresses across modules.
- **Risks:** Compound-literal conversion macros are only safe as immediate function arguments; union view requires `length` correctness.
- **Study notes:** Provides both generic (`hw_addr_*`) and Ethernet-specific (`ether_addr_*`) APIs plus hash ops for hashmaps/sets.

### `sources/base-system/systemd/src/basic/extract-word.c`
- **Purpose:** Tokenize strings into words with configurable separator, quoting, and backslash-unescape behavior.
- **Important symbols/configuration:** `extract_first_word`, `extract_first_word_and_warn`, `extract_many_words_internal`; many `ExtractFlags` branches.
- **Dependencies:** `escape.h` (`cunescape_one`), UTF-8 helpers, logging API for syntax diagnostics.
- **Integration role:** Core parser primitive for unit/config value parsing where shell-like quoting/escaping is needed.
- **Risks:** Complex state machine (quote/backslash/separator modes); subtle differences between `EXTRACT_RELAX` and `EXTRACT_UNESCAPE_RELAX`.
- **Study notes:** On invalid escapes, `_and_warn` retries in relaxed mode to preserve literal text and emit warning instead of hard failure.

### `sources/base-system/systemd/src/basic/extract-word.h`
- **Purpose:** Declare extract-word APIs and define parsing behavior flags.
- **Important symbols/configuration:** `ExtractFlags` bitmask (`EXTRACT_UNQUOTE`, `EXTRACT_KEEP_QUOTE`, `EXTRACT_DONT_COALESCE_SEPARATORS`, etc.), `extract_many_words` variadic macro.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** Shared parser configuration vocabulary used by multiple config readers.
- **Risks:** Some flags are mutually meaningful only in specific combinations; callers can accidentally request contradictory semantics.
- **Study notes:** Header notes default gotcha: without flags, escaped backslashes may be stripped silently.

### `sources/base-system/systemd/src/basic/fd-util.c`
- **Purpose:** Provide robust fd lifecycle, flag manipulation, reopening, stdio rearrangement, fd comparison, and close-all logic.
- **Important symbols/configuration:** `safe_close`, `close_all_fds*`, `pack_fds`, `same_fd`, `fd_reopen*`, `rearrange_stdio`, `fd_verify_safe_flags_full`, `path_is_root_at`, `proc_fd_enoent_errno`.
- **Dependencies:** Heavy use of kernel/syscall interfaces (`close_range`, `kcmp`, `dup3`, `statx`, ioctl), plus many internal utilities (`errno-util`, `fs-util`, `path-util`, `process-util`, logging).
- **Integration role:** Foundation for daemon process setup, fd-store hygiene, sandbox-safe fd validation, and /proc-based fd path workflows.
- **Risks:** Kernel-feature fallbacks are complex; semantics of `same_fd` differ by available kernel APIs; `rearrange_stdio` may leave partial state on failure (documented).
- **Study notes:** `close_all_fds` optimizes for small exception sets via sorted interval closing and `close_range`; frugal fallback avoids malloc for signal-safe contexts.

### `sources/base-system/systemd/src/basic/fd-util.h`
- **Purpose:** Export fd utility APIs, constants, cleanup helpers, and portability macros.
- **Important symbols/configuration:** `RAW_O_LARGEFILE`, `O_ACCMODE_STRICT`, `XAT_FDROOT`, `TAKE_FD`, `close_and_replace`, path-formatting macros for `/proc/*/fd`.
- **Dependencies:** libc fd types plus `basic-forward.h`.
- **Integration role:** Standard fd contract used across basic/systemd layers, especially cleanup attributes and consistent sentinel (`-EBADF`) patterns.
- **Risks:** Misusing pointer/fd conversion macros or cleanup helpers can hide invalid fd propagation bugs.
- **Study notes:** Header documents glibc vs musl flag behavior and encodes architecture-specific `RAW_O_LARGEFILE` values.

### `sources/base-system/systemd/src/basic/fiber-ops.c`
- **Purpose:** Runtime dispatch layer that routes blocking primitives to fiber-aware implementations when installed.
- **Important symbols/configuration:** thread-local `fiber_ops`, wrappers `fiber_ops_ppoll/read/write`, future helpers `fiber_ops_timeout`, `fiber_ops_cancel_wait_unref`.
- **Dependencies:** `errno-util.h` for negative errno normalization; libc `ppoll/read/write`.
- **Integration role:** Lets code in `src/basic` remain fiber-transparent without linking directly against higher-level libsystemd internals.
- **Risks:** `fiber_ops_timeout`/`cancel_wait_unref` assert `fiber_ops` is set; misuse outside fiber context will abort.
- **Study notes:** Read wrapper manually maps `-errno`; others use `RET_NERRNO`.

### `sources/base-system/systemd/src/basic/fiber-ops.h`
- **Purpose:** Define `FiberOps` callback interface and helper macros for fiber integration.
- **Important symbols/configuration:** `FiberOps` struct, `FIBER_OPS_TIMEOUT` cleanup macro, `DEFINE_TRIVIAL_CLEANUP_FUNC` for `sd_future*`.
- **Dependencies:** `basic-forward.h`; forward-declares `sd_future`.
- **Integration role:** ABI-like bridge from basic helpers to suspendable operations installed by `sd_fiber_new()`.
- **Risks:** Interface assumes callback set completeness; partial initialization would crash at call sites.
- **Study notes:** Timeout macro mirrors `SD_FIBER_TIMEOUT` behavior for code that cannot include `sd-future.h`.

### `sources/base-system/systemd/src/basic/fileio.c`
- **Purpose:** High-level file I/O helpers for safe/atomic writes, bounded reads, virtual-file reads, mode parsing, and stream utilities.
- **Important symbols/configuration:** `write_string_file_full`, `read_full_stream_full`, `read_virtual_file_at`, `xfopenat_full`, `openat_report_new`, `read_line_full`, `write_data_file_atomic_at`.
- **Dependencies:** Very broad: fd/fs/path/socket/label/chase/parse/encoding/time/tmpfile helpers and libc stdio/syscalls.
- **Integration role:** Central abstraction for config/state file handling across systemd components, including policy flags for security and correctness.
- **Risks:** Many flag combinations (`WRITE_*`, `READ_*`, `XFOPEN_*`) alter behavior significantly; misuse can cause truncation surprises, newline mismatches, or unintended socket reads.
- **Study notes:** Distinguishes virtual kernfs-style files (`read_virtual_file_at`, one-read strategy) from regular files (`read_full_stream_full`, growth loop); includes secure-buffer zeroization mode.

### `sources/base-system/systemd/src/basic/fileio.h`
- **Purpose:** Declare file I/O APIs and behavioral flags.
- **Important symbols/configuration:** `WriteStringFileFlags`, `ReadFullFileFlags`, `XfopenFlags`, `ReadLineFlags`, `WriteDataFileFlags`, `LONG_LINE_MAX`.
- **Dependencies:** `basic-forward.h`.
- **Integration role:** Shared user-facing contract for writing/reading files in a policy-driven way.
- **Risks:** Some flags imply assumptions not enforced by type system (e.g., `READ_FULL_FILE_FAIL_WHEN_LARGER` with fixed size expectations).
- **Study notes:** Provides many convenience inline wrappers (`*_at`, default cwd, full-length reads) that collapse common call patterns.

### `sources/base-system/systemd/src/basic/filesystem-sets.py`
- **Purpose:** Codegen/consistency script for filesystem magic lookups, set definitions, and membership logic.
- **Important symbols/configuration:** `NAME_TO_MAGIC`, `OBSOLETE_NAMES`, `FILESYSTEM_SETS`; generators `generate_gperf`, `generate_fs_type_to_string`, `generate_fs_in_group`, `generate_filesystem_sets`, `check`.
- **Dependencies:** Python stdlib plus external preprocessor via `CPP` env and `linux/magic.h`.
- **Integration role:** Single source of truth for filesystem-name↔magic mappings feeding generated C sources/tables.
- **Risks:** Drift risk if kernel introduces new `_MAGIC` values and `check` is not run in CI/build workflow.
- **Study notes:** Obsolete aliases are intentionally retained in mapping for parse compatibility but filtered for canonical reverse mapping.

### `sources/base-system/systemd/src/basic/filesystems.c`
- **Purpose:** Runtime helpers for filesystem type lookup and filesystem-set lookup.
- **Important symbols/configuration:** `fs_type_from_string`, `filesystem_set_find`.
- **Dependencies:** Generated `filesystems-gperf.h`, `filesystem_sets` extern table, string helpers.
- **Integration role:** Thin adapter over generated data for config parsing and policy checks.
- **Risks:** `fs_type_from_string` returns pointer to magic array; callers must respect expected max length/termination semantics from generated data.
- **Study notes:** `filesystem_set_find` only handles names prefixed with `@`.

### `sources/base-system/systemd/src/basic/filesystems.h`
- **Purpose:** Public declarations for filesystem groups, mapping APIs, and generated lookup prototype.
- **Important symbols/configuration:** `FilesystemGroups` enum, `FilesystemSet` struct, `FILESYSTEM_MAGIC_MAX`.
- **Dependencies:** `stat-util.h` for `statfs_f_type_t`.
- **Integration role:** Shared interface for filesystem filtering features (e.g., allow/deny set policies).
- **Risks:** Enum ordering comment indicates ABI/logic assumptions (BASIC_API first, KNOWN last).
- **Study notes:** `fs_in_group` and `fs_type_to_string` are generated elsewhere, declared here.

### `sources/base-system/systemd/src/basic/format-ifname.c`
- **Purpose:** Format interface indices as names, with fallback to numeric representation.
- **Important symbols/configuration:** `format_ifname_full`, `format_ifname_full_alloc`; flags for numeric fallback and `%`-prefixed form.
- **Dependencies:** `if_indextoname`, string/stdio utility wrappers.
- **Integration role:** Human-facing/log/config formatting where kernel ifindex may need stable textual output.
- **Risks:** Without `FORMAT_IFNAME_IFINDEX`, failures from `if_indextoname` propagate directly.
- **Study notes:** Compile-time assertion ensures `%<int>` always fits `IF_NAMESIZE`.

### `sources/base-system/systemd/src/basic/format-ifname.h`
- **Purpose:** API and convenience macros for interface-name formatting.
- **Important symbols/configuration:** `FormatIfnameFlag`, inline wrappers, compound-literal macros `FORMAT_IFNAME*`.
- **Dependencies:** `<net/if.h>`.
- **Integration role:** Lightweight include for any module needing ifindex formatting without manual buffer management.
- **Risks:** Macro-returned buffer has block-lifetime constraints (temporary compound literal).
- **Study notes:** `FORMAT_IFNAME_IFINDEX_WITH_PERCENT` implies numeric fallback enabled.

### `sources/base-system/systemd/src/basic/format-util.c`
- **Purpose:** Convert byte counts into compact human-readable strings (IEC/SI, optional decimal point/B suffix).
- **Important symbols/configuration:** `format_bytes_full`; suffix tables for IEC and SI units.
- **Dependencies:** `format-util.h` + stdio formatting.
- **Integration role:** Common presentation helper for status output, logs, and diagnostics.
- **Risks:** Returns `NULL` for `UINT64_MAX` sentinel; callers must treat that as invalid/unset.
- **Study notes:** Remainder computation is designed for one fractional digit and differs for smallest suffix tier to avoid overflow/precision artifacts.

### `sources/base-system/systemd/src/basic/format-util.h`
- **Purpose:** Formatting macros/constants for common scalar types and byte-size formatting flags.
- **Important symbols/configuration:** `PID_FMT`, `UID_FMT`, `GID_FMT`, `RLIM_FMT`, `DEV_FMT`, `INO_FMT`, `FormatBytesFlag`, `FORMAT_BYTES*` macros.
- **Dependencies:** compile-time size macros, `cgroup-util.h`, `stdio-util.h`.
- **Integration role:** Cross-platform(ish) formatting consistency layer for system-visible IDs and limits.
- **Risks:** Type-size assumptions are compile-time enforced; porting to unusual libc/ABI may require updates.
- **Study notes:** `FORMAT_BYTES_CGROUP_PROTECTION` maps `CGROUP_LIMIT_MAX` to `"infinity"`.

### `sources/base-system/systemd/src/basic/fs-util.c`
- **Purpose:** Broad filesystem utility layer for path-safe operations, robust create/open/link/rename patterns, metadata updates, temp paths, and cleanup helpers.
- **Important symbols/configuration:** `rename_noreplace`, `fchmod_and_chown_with_fallback`, `touch_file`, `symlinkat_atomic_full`, `openat_report_new`, `xopenat_full`, `linkat_replace`, `unlinkat_deallocate`.
- **Dependencies:** Many internal subsystems: btrfs/chattr/label/lock/path/tmpfile/random/stat/process/time, plus core syscalls.
- **Integration role:** Security- and race-aware wrappers used by higher-level managers to avoid common TOCTOU and policy mistakes.
- **Risks:** Multiple fallback paths trade atomicity for compatibility (`rename_noreplace`, chmod/chown via `/proc/self/fd`, etc.); behavior depends on kernel/filesystem capabilities and sandbox restrictions.
- **Study notes:** `xopenat_full` is a key primitive: combines type enforcement (`XO_REGULAR`/`XO_SOCKET`), creation labeling, optional automount triggering, and adaptive RW→RO fallback (`XO_AUTO_RW_RO`).

