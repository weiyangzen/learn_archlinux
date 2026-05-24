# Research: sources/desktop/glib/glib/gstdio-private.c

Source group: `group-009845-15e17499d2ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/glib/glib/gspawn.c`
- **Purpose:** Public process-spawning entrypoints (`g_spawn_*`) and convenience wrappers; validates arguments/flag combinations, then dispatches to platform-specific internal implementations (`*_impl`).
- **Important symbols/config:** `INHERITS_OR_NULL_*` masks enforce mutually-exclusive stdio behaviors; key APIs include `g_spawn_async_with_pipes_and_fds()`, command-line helpers, wait-status helpers, and `g_spawn_close_pid()`.
- **Dependencies:** `gspawn.h`, `gspawn-private.h`, `gshell.h`, `gmessages.h`; actual spawn mechanics are in private impl functions not shown here.
- **Integration role:** Front-door process API used across GLib/GIO consumers; standardizes error reporting (`GError`, `G_SPAWN_ERROR`) and cross-platform behavior (Unix PID vs Windows process handle).
- **Risks:** Misused flags can silently change I/O routing or path resolution security (`G_SPAWN_SEARCH_PATH`); FD remap precedence over stdio can surprise callers; API requires explicit `g_spawn_close_pid()` lifecycle.
- **Study notes:** This file is mostly policy/validation + docs; deep behavior requires reading `g_spawn_*_impl` in platform backends.

### `sources/desktop/glib/glib/gspawn.h`
- **Purpose:** Public spawn API contract (types, enums, flags, function declarations).
- **Important symbols/config:** `GSpawnError`, `GSpawnFlags`, `GSpawnChildSetupFunc`, `G_SPAWN_ERROR`, `G_SPAWN_EXIT_ERROR`; availability/deprecation annotations track API evolution.
- **Dependencies:** `glib/gerror.h` and GLib macro system (`GLIB_AVAILABLE_*`, `G_GNUC_FLAG_ENUM`).
- **Integration role:** Stable ABI boundary for process launch and exit-status interpretation.
- **Risks:** Semantics-heavy flags are easy to misuse (`DO_NOT_REAP_CHILD`, search-path flags, stdio inheritance/null flags); deprecated aliases (`G_SPAWN_ERROR_2BIG`) remain for compatibility.
- **Study notes:** Read alongside `gspawn.c` docs to understand behavioral constraints and platform differences.

### `sources/desktop/glib/glib/gstdio-private.c`
- **Purpose:** Windows-only helper routines for UTF-16 path/reparse-point handling and safe buffer termination logic.
- **Important symbols/config:** `_g_win32_strip_extended_ntobjm_prefix()`, `_g_win32_copy_and_maybe_terminate()`.
- **Dependencies:** Win32 wide-char/path conventions; memory ops (`memmove`, `memcmp`) and GLib allocators.
- **Integration role:** Included into `gstdio.c` for low-level path normalization and link-target extraction correctness.
- **Risks:** Prefix stripping is intentionally conservative (drive-letter checks); termination logic may truncate when buffer is too small; byte/UTF-16 unit conversions are error-prone.
- **Study notes:** Treat as utility layer for reparse/symlink codepaths, not standalone API.

### `sources/desktop/glib/glib/gstdio.c`
- **Purpose:** Cross-platform wrappers around libc/OS file APIs with GLib filename conventions (UTF-8 on Windows) and selected robustness fixes.
- **Important symbols/config:** Wrapper APIs (`g_open`, `g_stat`, `g_fopen`, `g_close`, etc.); Windows support machinery (`w32_error_to_errno`, reparse parsing, `_g_win32_fix_mode`, private stat synthesis).
- **Dependencies:** Unix syscalls/libc (`open/stat/fsync/...`), Win32 APIs (`CreateFileW`, `DeviceIoControl`, `GetFileInformationByHandleEx`), `gstdioprivate.h`.
- **Integration role:** Compatibility shim ensuring GLib callers use one API surface across Unix/Windows, including UTF-8↔UTF-16 conversion and errno mapping.
- **Risks:** Windows permission/stat semantics are approximate vs POSIX; file descriptors/`FILE*` are CRT-specific on Windows; reparse-point handling is complex and easy to regress; `g_close()` deliberately treats `EINTR` as success semantics.
- **Study notes:** Distinguish “simple wrappers” from heavy Windows emulation paths (`g_win32_*stat*`, `readlink`); those are the high-complexity areas.

### `sources/desktop/glib/glib/gstdio.h`
- **Purpose:** Public declarations/macros for GLib stdio/path wrappers and FD lifecycle helpers.
- **Important symbols/config:** `GStatBuf` typedef selection per toolchain/arch; Unix macro passthrough mode vs wrapper declarations; inline `g_clear_fd()` and `g_autofd`.
- **Dependencies:** `gprintf.h`, libc headers, GLib availability macros.
- **Integration role:** Compile-time portability layer that avoids ABI/data-structure mismatches and provides safer FD cleanup idioms.
- **Risks:** Unix macro remapping can alter call binding expectations; struct-stat ABI differences on Windows toolchains remain a trap if callers assume native `struct stat`.
- **Study notes:** `G_STDIO_WRAP_ON_UNIX` behavior is intentionally internal; `g_clear_fd`/`g_autofd` are key modern usage patterns.

### `sources/desktop/glib/glib/gstdioprivate.h`
- **Purpose:** Private declarations backing `gstdio.c` internals, mainly Windows private stat/readlink interfaces plus macOS close behavior override.
- **Important symbols/config:** `GWin32PrivateStat`, `g_win32_*` private prototypes; Apple `close$NOCANCEL*` remapping comments/defines.
- **Dependencies:** GLib base types; platform conditionals (`G_OS_WIN32`, `__APPLE__`).
- **Integration role:** Internal contract between platform-specific stdio implementation pieces.
- **Risks:** Private ABI is not stable for external users; close remapping is platform-fragile and tied to Darwin internals.
- **Study notes:** Essential for understanding why `g_close()` semantics differ across POSIX variants.

### `sources/desktop/glib/glib/gstrfuncs.c`
- **Purpose:** Core string utility implementation set (duplication, case operations, searching/splitting, escaping, numeric parsing/formatting, error-string helpers).
- **Important symbols/config:** ASCII classification table (`g_ascii_table`), locale-stable numeric conversion (`g_ascii_strtod/strtoull/strtoll`, `g_ascii_formatd`), tokenization/folding for search (`g_str_tokenize_and_fold`, `g_str_match_string`), parser error quark.
- **Dependencies:** libc string/locale APIs, optional xlocale (`newlocale/uselocale/strtod_l`), GLib containers/memory/error systems.
- **Integration role:** Foundational utility layer reused across GLib and downstream projects; balances portability, locale behavior, and safety checks.
- **Risks:** Locale interactions are subtle; deprecated APIs (`g_strdown`, `g_memdup`) remain for compatibility; UTF-8 vs byte-oriented functions can be misapplied.
- **Study notes:** Numeric parsing paths and locale fallbacks are the most correctness-sensitive logic; token-folding code underpins user-facing search matching behavior.

### `sources/desktop/glib/glib/gstrfuncs.h`
- **Purpose:** Public API declarations/macros for GLib string and ASCII utility functions.
- **Important symbols/config:** `GAsciiType`, `g_ascii_is*` macros via `g_ascii_table`, `G_ASCII_DTOSTR_BUF_SIZE`, string/vector APIs, number parser API/errors, inline convenience setters (`g_set_str*`, `g_set_strv*`), compile-time optimized `g_strdup`/prefix/suffix macros.
- **Dependencies:** GLib core headers (`gmacros`, `gtypes`, `gerror`, `gmem`) and libc basics.
- **Integration role:** Main consumer-facing contract for string handling in GLib, with portability and performance-oriented macros.
- **Risks:** Macro-heavy APIs can surprise debugging/ABI expectations; ASCII-only helpers are unsafe for non-ASCII semantic comparisons if misused.
- **Study notes:** Pair with `gstrfuncs.c` to map which functions are locale-sensitive vs locale-invariant, and which are deprecated vs preferred replacements.

