# Research: sources/base-system/libarchive/libarchive/archive_string_composition.h

Source group: `group-003634-09b86c40e87f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/libarchive/libarchive/archive_string.c`
- **Purpose:** Core mutable string + charset conversion engine for libarchive; implements `archive_string`, `archive_wstring`, conversion objects, UTF-8/UTF-16 handling, normalization (NFC/NFD), and multistring (`archive_mstring`) lazy conversions.
- **Important symbols/config:** `struct archive_string_conv` (flags + converter pipeline), `SCONV_*` flags, `setup_converter()`, `archive_strncat_l()/archive_strncpy_l()`, UTF helpers (`utf8_to_unicode`, `unicode_to_utf8`, `utf16_to_unicode`), normalization functions (`archive_string_normalize_C/D`), `archive_mstring_*` API.
- **Dependencies:** `iconv` (if available), locale APIs (`nl_langinfo`, `locale_charset`), wide-char C runtime, Windows APIs (`MultiByteToWideChar`, `WideCharToMultiByte`, codepages), generated Unicode tables via `archive_string_composition.h`.
- **Integration role:** Used by error formatting, path/name handling, metadata text conversion, and cross-platform filename interoperability; conversion objects are cached per `struct archive`.
- **Risks:** Very high complexity and many platform-specific branches; replacement-character fallback may hide data loss; some APIs abort process on OOM via `__archive_errx`; normalization/codepage edge cases can regress silently across OSes/locales.
- **Study notes:** Trace `get_sconv_object() -> create_sconv_object() -> setup_converter() -> archive_strncat_l()`; separately study Windows path and iconv path; then review `archive_mstring_get_*` lazy-conversion semantics.

### `sources/base-system/libarchive/libarchive/archive_string.h`
- **Purpose:** Internal interface for dynamic strings, locale-aware copy/append, conversion-object lifecycle, and multistring abstraction.
- **Important symbols/config:** `struct archive_string`, `struct archive_wstring`, `struct archive_mstring`, `AES_SET_*`, conversion option macros `SCONV_SET_OPT_*`, convenience macros (`archive_strcpy`, `archive_strncpy`, `archive_string_empty`, etc.).
- **Dependencies:** `archive.h`, stdarg/wchar/string headers, internal-only build guard `__LIBARCHIVE_BUILD`.
- **Integration role:** Shared contract used by `archive_string.c`, `archive_string_sprintf.c`, and utility/error paths.
- **Risks:** Macro-heavy API can hide side effects (e.g., zeroing length before copy); internal-only header means ABI expectations are private and can change.
- **Study notes:** Map macro wrappers to real functions in `archive_string.c` to avoid misunderstanding behavior (especially allocation/error paths).

### `sources/base-system/libarchive/libarchive/archive_string_composition.h`
- **Purpose:** Generated Unicode normalization data tables used for NFC/NFD composition/decomposition and canonical combining class lookups.
- **Important symbols/config:** `u_composition_table`, `u_decomposition_table`, `CCC(uc)` macro, `IS_DECOMPOSABLE_BLOCK(uc)`, `u_decomposable_blocks`, packed index/value tables.
- **Dependencies:** Generated from Unicode 6.0.0 data by `gen_archive_string_composition_h.sh`; consumed by normalization routines in `archive_string.c`.
- **Integration role:** Enables libarchive-internal normalization without relying on external ICU-style libraries.
- **Risks:** Unicode version is fixed (6.0.0), so newer canonical data changes are not reflected; generated-file drift risk if regeneration process is forgotten.
- **Study notes:** Treat as data, not logic; focus on how `get_nfc/get_nfd` and `CCC` are used in normalization algorithms.

### `sources/base-system/libarchive/libarchive/archive_string_sprintf.c`
- **Purpose:** Minimal `printf`-like formatter for `archive_string`, optimized for portability and low dependency footprint.
- **Important symbols/config:** `archive_string_vsprintf`, `archive_string_sprintf`, helpers `append_uint`/`append_int`; supported format subset (%c/%d/%s/%S/%o/%u/%x/%% with limited length modifiers).
- **Dependencies:** `archive_string` append/conversion routines; `archive_private.h` for fatal OOM handler.
- **Integration role:** Backend for `archive_set_error` and other internal text formatting paths.
- **Risks:** Intentional format limitations (no width/precision/floats) can surprise callers; on OOM often hard-fails via `__archive_errx`.
- **Study notes:** Cross-check supported specifiers with `archive_util.3` docs; verify wide-string `%S`/`%ls` conversion path uses locale conversion.

### `sources/base-system/libarchive/libarchive/archive_time.c`
- **Purpose:** Time format conversion helpers between DOS, NTFS, Unix, and (Windows-only) FILETIME.
- **Important symbols/config:** `dos_to_unix`, `unix_to_dos`, `ntfs_to_unix`, `unix_to_ntfs`, constants `NTFS_EPOC_TIME`, `NTFS_TICKS`, DOS min/max packed timestamps.
- **Dependencies:** `archive_time_private.h`, libc time APIs (`mktime`, `localtime[_r|_s]`), Windows `FILETIME`/`ULARGE_INTEGER` when enabled.
- **Integration role:** Shared low-level conversion logic for archive formats storing DOS/NTFS timestamps.
- **Risks:** Local-time dependence for DOS conversions can be timezone/DST sensitive; `dos_to_unix` uses `INT32_MAX` fallback on `mktime` failure (ambiguous sentinel).
- **Study notes:** Validate round-trip expectations per format constraints (DOS 2-second granularity, NTFS 100ns ticks, epoch offset handling).

### `sources/base-system/libarchive/libarchive/archive_time_private.h`
- **Purpose:** Internal declarations for time conversion routines.
- **Important symbols/config:** Function prototypes for DOS/NTFS/Unix converters and conditional `FILETIME_to_ntfs`.
- **Dependencies:** `<stdint.h>`, Windows headers guarded by platform macros, internal-only build guard.
- **Integration role:** Private API boundary between time conversion implementation and format handlers.
- **Risks:** Private header; external consumers must not rely on it.
- **Study notes:** Keep synchronized with `archive_time.c` signatures and platform guards.

### `sources/base-system/libarchive/libarchive/archive_util.3`
- **Purpose:** Manpage documenting archive utility APIs (errors, format/filter info, positions, counters).
- **Important symbols/config:** Documents `archive_clear_error`, `archive_errno`, `archive_error_string`, `archive_filter_*`, `archive_position`, `archive_set_error`; explicitly limits supported `printf` specifiers for `archive_set_error`.
- **Dependencies:** Corresponding C APIs in `archive_util.c` and `archive_virtual.c`.
- **Integration role:** User-facing contract that explains filter numbering and position semantics.
- **Risks:** Docs date (2012) may lag implementation details; compatibility aliases (`archive_compression*`) are legacy naming.
- **Study notes:** Compare documented `archive_set_error` format support directly against `archive_string_vsprintf` implementation.

### `sources/base-system/libarchive/libarchive/archive_util.c`
- **Purpose:** Core utility/runtime support: version queries, error state, fatal handler, temp-file creation, cloexec enforcement, and optional string sorting.
- **Important symbols/config:** `archive_set_error`, `archive_clear_error`, `archive_copy_error`, `__archive_errx`, `__archive_mktemp`/`__archive_mkstemp`, `__archive_ensure_cloexec_flag`, Windows/non-Windows temp path branches.
- **Dependencies:** `archive_string` APIs, platform syscalls (`open`, `mkstemp`, `fcntl`), Windows BCrypt + file APIs, optional compression headers for version capability consistency.
- **Integration role:** Shared infrastructure used across read/write/filter modules.
- **Risks:** Temp-file code is security-sensitive; platform divergence is large; `__archive_errx` is process-terminating and bypasses recoverable error paths.
- **Study notes:** Audit temp-file race/permissions paths first; then verify all fd creation paths call cloexec enforcement.

### `sources/base-system/libarchive/libarchive/archive_version_details.c`
- **Purpose:** Builds version/capability detail string and exposes per-library version probes (zlib/lzma/bz2/lz4/zstd/xml/regex/crypto/etc.).
- **Important symbols/config:** `archive_version_details`, `archive_*_version()` probes, helper appenders (`archive_xml_version`, `archive_regex_version`, `archive_crypto_version`, `archive_libb2_version`).
- **Dependencies:** Many optional third-party headers and compile-time feature macros; `archive_string` builder utilities.
- **Integration role:** Runtime introspection for diagnostics/support reporting.
- **Risks:** `init` is never set to `1`, so initialization block reruns each call (likely leak/rebuild bug); `libattr` local variable incorrectly uses `archive_libacl_version()` instead of `archive_libattr_version()`.
- **Study notes:** High-priority review target: fix one-time init and libattr source; then verify each feature macro pair (`HAVE_*_H` + `HAVE_LIB*`) aligns with build system.

### `sources/base-system/libarchive/libarchive/archive_virtual.c`
- **Purpose:** Virtual dispatch layer from public API calls to archive instance vtable methods.
- **Important symbols/config:** `archive_filter_*`, `archive_free`, read/write close/free wrappers, `archive_write_header` (increments `file_count`), block I/O wrappers, compatibility aliases (`archive_write_finish`, `archive_read_finish` for <4.0).
- **Dependencies:** `struct archive` vtable in `archive_private.h`, `archive_entry`.
- **Integration role:** Central polymorphic bridge enabling shared API across read/write/filter implementations.
- **Risks:** Null/missing vtable hooks can cause fatal paths (e.g., unsupported `archive_write_data_block` sets fatal state); correctness depends on each backend implementing required hooks.
- **Study notes:** When debugging behavior differences, inspect backend vtable assignments first, then these thin wrappers.

