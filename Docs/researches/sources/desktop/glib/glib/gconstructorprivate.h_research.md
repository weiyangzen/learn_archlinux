# Research: sources/desktop/glib/glib/gconstructorprivate.h

Source group: `group-009831-abb1920f444e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/glib/gcharset.c`
- **Purpose:** Implements locale/charset discovery, alias resolution, and locale variant/language fallback list generation.
- **Important symbols/config:**
  - `g_get_charset()`, `_g_get_time_charset()`, `_g_get_ctype_charset()`, `g_get_console_charset()`
  - `g_get_language_names_with_category()`, `g_get_locale_variants()`
  - Thread-local caches via `GPrivate`; alias table guarded by `G_LOCK (aliases)`.
  - Environment precedence includes `LANGUAGE`, `LC_ALL`, category variable, `LANG`; plus GLib-specific `CHARSET` override.
- **Dependencies:** `libcharset` helpers (`_g_locale_charset_raw()`, `_g_locale_charset_unalias()`, `_g_locale_get_charset_aliases()`), `nl_langinfo()`, Windows codepage APIs (`GetConsoleOutputCP`), GLib hash/array/thread utilities.
- **Integration role:** Core encoding source for `gconvert.c` and any locale-sensitive text/file conversion logic; also drives i18n fallback search order.
- **Risks:** Non-standard `CHARSET` env var can force surprising behavior; alias-loop handling only warns once; cache is per-thread so cross-thread assumptions can break; platform-specific codepage/locale mismatches remain possible.
- **Study notes:** The file combines two concerns (encoding detection + locale fallback derivation). Pay attention to lock vs thread-local cache boundaries.

## `sources/desktop/glib/glib/gcharset.h`
- **Purpose:** Public API declarations for charset and locale-variant discovery.
- **Important symbols/config:** `g_get_charset()`, `g_get_codeset()`, `g_get_console_charset()`, `g_get_language_names*()`, `g_get_locale_variants()`, with GLib availability macros.
- **Dependencies:** `glib/gtypes.h`; exposed through `<glib.h>` only.
- **Integration role:** Stable public contract used by conversion and i18n-facing code.
- **Risks:** Consumers may assume returned pointers are owned; docs state most are internal/non-owned.
- **Study notes:** Version gates (`GLIB_AVAILABLE_IN_*`) are part of ABI/API compatibility guarantees.

## `sources/desktop/glib/glib/gcharsetprivate.h`
- **Purpose:** Private/internal charset APIs not meant for external users.
- **Important symbols/config:** `_g_charset_get_aliases()`, `_g_get_time_charset()`, `_g_get_ctype_charset()`.
- **Dependencies:** Includes public `gcharset.h`.
- **Integration role:** Internal bridge used by `gconvert.c` and other GLib internals.
- **Risks:** Private header surface can change without public ABI promises.
- **Study notes:** Splits public API from internals that expose locale-category-specific behavior.

## `sources/desktop/glib/glib/gchecksum.c`
- **Purpose:** Full checksum engine implementation (MD5, SHA-1, SHA-256, SHA-384, SHA-512) plus `GChecksum` lifecycle and convenience helpers.
- **Important symbols/config:**
  - Core API: `g_checksum_new/reset/update/get_string/get_digest/free/copy`
  - Utility APIs: `g_compute_checksum_for_data/string/bytes`, `g_checksum_type_get_length()`
  - Internal state structs `Md5sum`, `Sha1sum`, `Sha256sum`, `Sha512sum` in union within `GChecksum`.
  - “Closed” state represented by `checksum->digest_str != NULL`.
- **Dependencies:** GLib memory/slice/types/assert/test utilities; endian macros; C stdlib/string.
- **Integration role:** General-purpose digest service used across GLib and consumers for integrity/fingerprinting tasks.
- **Risks:** MD5/SHA-1 are cryptographically weak (still exposed for compatibility); API warns that update after close is invalid (runtime warning only); correctness heavily depends on endian/padding math.
- **Study notes:** Enum ordering is non-intuitive (`SHA512` before `SHA384` in header), so logic consistently uses symbolic constants instead of numeric assumptions.

## `sources/desktop/glib/glib/gchecksum.h`
- **Purpose:** Public checksum API/types.
- **Important symbols/config:** `GChecksumType`, opaque `GChecksum`, all `g_checksum_*` and `g_compute_checksum_*` declarations.
- **Dependencies:** `gtypes.h`, `gbytes.h`.
- **Integration role:** Consumer-facing digest interface with stable ABI.
- **Risks:** Callers may misuse `length=-1` on binary data; must pass explicit lengths for non-text blobs.
- **Study notes:** Docs explicitly allow future enum extension; do not hardcode max enum value in external code.

## `sources/desktop/glib/glib/gconstructor.h`
- **Purpose:** Cross-compiler macros for static constructors/destructors.
- **Important symbols/config:** `G_HAS_CONSTRUCTORS`, `G_DEFINE_CONSTRUCTOR`, `G_DEFINE_DESTRUCTOR`, SunPro pragma variants, MSVC linker-section wrappers.
- **Dependencies:** Compiler feature macros (`__GNUC__`, `_MSC_VER`, `__SUNPRO_C`), on MSVC also `gslist.h` and `atexit()`.
- **Integration role:** Lets GLib/components run init/fini hooks at load/unload without per-platform callsites.
- **Risks:** Toolchain/linker behavior is fragile (WPO/LTO dead-stripping concerns handled by pragma hacks); unsupported compilers silently get no constructor support.
- **Study notes:** MSVC path intentionally uses symbol-forcing tricks to keep constructor wrappers linked.

## `sources/desktop/glib/glib/gconstructorprivate.h`
- **Purpose:** Windows-only TLS callback macro support, private to internals.
- **Important symbols/config:** `G_HAS_TLS_CALLBACKS`, `G_DEFINE_TLS_CALLBACK(func)`, `G_EXTERN_CONST`.
- **Dependencies:** `gconstructor.h`, `windows.h`, compiler-specific attributes/pragmas.
- **Integration role:** Enables early process/thread attach callbacks via PE TLS callback section.
- **Risks:** Highly platform/linker-specific; symbol naming/prefix differences (`x86` vs others) must stay correct.
- **Study notes:** Distinguishes C vs C++ const linkage to avoid visibility/mangling pitfalls.

## `sources/desktop/glib/glib/gconvert.c`
- **Purpose:** Charset conversion wrappers around `iconv`, locale/file-name UTF-8 conversion, file URI encode/decode helpers, and filename display sanitization.
- **Important symbols/config:**
  - Core conversion: `g_convert()`, `g_convert_with_iconv()`, `g_convert_with_fallback()`
  - Locale/file conversion: `g_locale_to_utf8()`, `g_locale_from_utf8()`, `g_filename_to_utf8()`, `g_filename_from_utf8()`
  - URI helpers: `g_filename_to_uri()`, `g_filename_from_uri()`, `g_uri_list_extract_uris()`
  - Error domain: `G_CONVERT_ERROR` (`g_convert_error_quark`)
  - Uses `NUL_TERMINATOR_LENGTH=4` and explicit embedded-NUL checks via `convert_checked()`.
- **Dependencies:** Native/libiconv APIs, `gcharsetprivate` for charset detection, UTF-8 utilities, environment/path helpers, Windows-specific `win_iconv.c`.
- **Integration role:** Central text/filename boundary layer between OS/runtime encodings and GLib’s UTF-8-oriented APIs.
- **Risks:** `iconv` behavior differs by platform (especially unrepresentable chars); partial-input and embedded-NUL semantics are subtle; URI parsing intentionally partial (not full WHATWG/RFC implementation).
- **Study notes:** Significant policy logic sits above raw `iconv` (error normalization, fallback insertion, locale-category special paths).

## `sources/desktop/glib/glib/gconvert.h`
- **Purpose:** Public declarations for conversion APIs and related errors/types.
- **Important symbols/config:** `GConvertError`, `GIConv`, `g_iconv_*`, `g_convert*`, locale/filename/URI conversion functions.
- **Dependencies:** `gerror.h`.
- **Integration role:** Public boundary for charset/URI conversion used widely by apps/libraries.
- **Risks:** API supports both text and raw bytes; misuse of length/null-termination assumptions is a common caller bug source.
- **Study notes:** Error taxonomy distinguishes unsupported conversion vs illegal sequences vs bad URI/path issues.

## `sources/desktop/glib/glib/gconvertprivate.h`
- **Purpose:** Private declarations for locale-category-specific UTF-8 conversion helpers.
- **Important symbols/config:** `_g_time_locale_to_utf8()`, `_g_ctype_locale_to_utf8()`.
- **Dependencies:** `glib.h`.
- **Integration role:** Internal hooks for code needing LC_TIME/LC_CTYPE-specific behavior rather than generic locale charset.
- **Risks:** Private API, not stable for external consumers.
- **Study notes:** Mirrors logic in `g_locale_to_utf8()` but swaps charset source function.

## `sources/desktop/glib/glib/gdataset.c`
- **Purpose:** Thread-aware keyed data-list and dataset implementation (`GData`/`GDataset`) with optional destroy notifiers and per-location global registry.
- **Important symbols/config:**
  - Public behavior implemented by `g_datalist_*` / `g_dataset_*`.
  - Locking uses pointer bit-lock (`_G_DATALIST_LOCK_BIT`) and global mutex `g_dataset_global`.
  - Dynamic storage: `GData` flexible array with growth/shrink and optional hash index when `alloc >= 64` (`ALLOC_THRESHOLD_INDEX`).
  - Atomic update helper: `g_datalist_id_update_atomic()`.
- **Dependencies:** `gbitlock`, atomics, quarks, hash tables, slice allocator, thread primitives.
- **Integration role:** Low-level metadata attachment mechanism used across GLib/GObject-style patterns.
- **Risks:** Complex lock discipline (bit-lock + global lock) is easy to misuse; foreach APIs explicitly not thread-safe; destroy callbacks run outside some locks and can re-enter user code.
- **Study notes:** Performance design toggles linear scan vs hash index based on list size; removal uses swap-with-last semantics (order not preserved).

## `sources/desktop/glib/glib/gdataset.h`
- **Purpose:** Public API/macro surface for datalist/dataset operations.
- **Important symbols/config:** `GData`, `GDataForeachFunc`, `GDuplicateFunc`, core set/get/remove/replace/foreach functions, `G_DATALIST_FLAGS_MASK`, convenience macros for string keys.
- **Dependencies:** `gquark.h`.
- **Integration role:** Exposes generic keyed attachment APIs to external users.
- **Risks:** Macro wrappers may hide quark conversion cost/behavior; string-key removal uses `g_quark_try_string()` and can silently no-op for unseen keys.
- **Study notes:** API mixes quark-keyed fast path and string-keyed convenience path.

## `sources/desktop/glib/glib/gdatasetprivate.h`
- **Purpose:** Private internals for datalist flags/locking/update-atomic operations.
- **Important symbols/config:** `G_DATALIST_GET_FLAGS`, `_G_DATALIST_LOCK_BIT`, `g_datalist_lock/unlock` macros, `GDataListUpdateAtomicFunc`, `g_datalist_id_update_atomic()`.
- **Dependencies:** `gatomic.h`.
- **Integration role:** Encapsulates atomic pointer-bit protocol shared by internals.
- **Risks:** Bit-level pointer tagging/locking is architecture-sensitive and easy to break if assumptions change.
- **Study notes:** Memory-ordering is enforced through atomic pointer ops instead of coarse global locking for all reads.

