# Folder Research: sources/base-system/bash/lib/intl

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 76
- Recursive files: 76
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bash/lib/intl/ChangeLog`

- Status: `OK`
- - Purpose: Minimal historical marker for this intl subtree; records the 0.12.1 release event.
- - Important symbols/config: No code symbols. Contains date stamp `2003-05-22` and release note text.

### `sources/base-system/bash/lib/intl/Makefile.in`

- Status: `OK`
- - Purpose: Build recipe for the bundled GNU gettext/libintl implementation used by Bash.
- - Important symbols/config: `DEFS` sets `LOCALEDIR`, `LOCALE_ALIAS_PATH`, `IN_LIBINTL`; `HEADERS`, `SOURCES`, `OBJECTS`; generated files `libintl.h`, `libgnuintl.h`, `plural.c/h`; archive targets `libintl.a` and `libg...

### `sources/base-system/bash/lib/intl/VERSION`

- Status: `OK`
- - Purpose: Declares upstream gettext snapshot identity (`gettext-0.21.1`) for this vendored subtree.
- - Important symbols/config: Plain text version string; no compile-time macros.

### `sources/base-system/bash/lib/intl/arg-nonnull.h`

- Status: `OK`
- - Purpose: Portable macro for annotating non-null function arguments.
- - Important symbols/config: `_GL_ARG_NONNULL(params)` expands to GCC/Clang `__attribute__((__nonnull__))` when supported.

### `sources/base-system/bash/lib/intl/attribute.h`

- Status: `OK`
- - Purpose: Public macro layer mapping gnulib private attribute macros to stable names.
- - Important symbols/config: Defines many wrappers (`DEPRECATED`, `ATTRIBUTE_FORMAT`, `ATTRIBUTE_NONNULL`, `NODISCARD`, `ATTRIBUTE_COLD`, `ATTRIBUTE_PACKED`, etc.) onto `_GL_ATTRIBUTE_*`.

### `sources/base-system/bash/lib/intl/bindtextdom.c`

- Status: `OK`
- - Purpose: Implements `bindtextdomain`, `bind_textdomain_codeset`, and (Win32) `wbindtextdomain` domain binding state updates.
- - Important symbols/config: `set_binding_values()` (core mutator), global list `_nl_domain_bindings`, default dir `_nl_default_dirname`, cache-bump counter `_nl_msg_cat_cntr`, lock `_nl_state_lock`.

### `sources/base-system/bash/lib/intl/config.charset`

- Status: `OK`
- - Purpose: Shell generator for OS-specific charset alias tables used by locale/encoding canonicalization workflows.
- - Important symbols/config: `case "$os"` dispatch emits `ALIAS CANONICAL` pairs; handles many historical targets (aix, hpux, solaris, freebsd, djgpp, etc.).

### `sources/base-system/bash/lib/intl/dcgettext.c`

- Status: `OK`
- - Purpose: Thin API wrapper implementing `dcgettext` atop internal `dcigettext` core.
- - Important symbols/config: `DCGETTEXT` macro name indirection, call `DCIGETTEXT(domain,msgid,NULL,0,0,category)`.

### `sources/base-system/bash/lib/intl/dcigettext.c`

- Status: `OK`
- - Purpose: Core gettext engine: locale resolution, domain binding lookup, catalog selection, message lookup, plural selection, and charset conversion cache.
- - Important symbols/config: `DCIGETTEXT`/`gl_dcigettext`, `_nl_find_msg`, `plural_lookup`, `guess_category_value`, `get_output_charset`; translation cache tree (`known_translation_t`, `root`, `tree_lock`); global bind...

### `sources/base-system/bash/lib/intl/dcngettext.c`

- Status: `OK`
- - Purpose: Wrapper implementing `dcngettext` (domain+category plural lookup).
- - Important symbols/config: Delegates to `DCIGETTEXT(domain,msgid1,msgid2,1,n,category)`.

### `sources/base-system/bash/lib/intl/dgettext.c`

- Status: `OK`
- - Purpose: Implements `dgettext` by delegating to `dcgettext` with `LC_MESSAGES`.
- - Important symbols/config: `DGETTEXT`, `DCGETTEXT`, fixed category `LC_MESSAGES`.

### `sources/base-system/bash/lib/intl/dngettext.c`

- Status: `OK`
- - Purpose: Implements `dngettext` by delegating to `dcngettext` with `LC_MESSAGES`.
- - Important symbols/config: `DNGETTEXT`, `DCNGETTEXT`, plural passthrough args.

### `sources/base-system/bash/lib/intl/eval-plural.h`

- Status: `OK`
- - Purpose: Evaluates parsed plural-expression ASTs at runtime.
- - Important symbols/config: `plural_eval(const struct expression*, unsigned long int)` handles ops (`lor`, `land`, arithmetic, comparisons, ternary, variable `n`).

### `sources/base-system/bash/lib/intl/explodename.c`

- Status: `OK`
- - Purpose: Parses locale names into language/territory/codeset/modifier components.
- - Important symbols/config: `_nl_explode_name`; bitmask outputs `XPG_TERRITORY`, `XPG_CODESET`, `XPG_NORM_CODESET`, `XPG_MODIFIER`; AIX script-code special handling.

### `sources/base-system/bash/lib/intl/export.h`

- Status: `OK`
- - Purpose: Defines shared-library export visibility macro for libintl symbols.
- - Important symbols/config: `LIBINTL_DLL_EXPORTED` uses GCC visibility, MSVC `__declspec(dllexport)`, or empty fallback.

### `sources/base-system/bash/lib/intl/filename.h`

- Status: `OK`
- - Purpose: Cross-platform filename/path classification macro set.
- - Important symbols/config: `ISSLASH`, `HAS_DEVICE`, `FILE_SYSTEM_PREFIX_LEN`, `IS_ABSOLUTE_FILE_NAME`, `IS_FILE_NAME_WITH_DIR`; Windows drive-letter logic.

### `sources/base-system/bash/lib/intl/finddomain.c`

- Status: `OK`
- - Purpose: Finds/creates locale-domain lookup nodes and triggers domain loading with fallback chains.
- - Important symbols/config: `_nl_find_domain`, static cache list `_nl_loaded_domains`, read/write lock `lock`, alias expansion `_nl_expand_alias`, locale splitting `_nl_explode_name`.

### `sources/base-system/bash/lib/intl/flexmember.h`

- Status: `OK`
- - Purpose: Safe size/alignment macros for structs with flexible array members.
- - Important symbols/config: `FLEXALIGNOF(type)`, `FLEXSIZEOF(type, member, n)`.

### `sources/base-system/bash/lib/intl/gettext.c`

- Status: `OK`
- - Purpose: Implements plain `gettext` lookup in current default domain and `LC_MESSAGES`.
- - Important symbols/config: `GETTEXT` wrapper invokes `DCGETTEXT(NULL,msgid,LC_MESSAGES)`.

### `sources/base-system/bash/lib/intl/gettextP.h`

- Status: `OK`
- - Purpose: Internal master header for libintl runtime structures, globals, and cross-module function contracts.
- - Important symbols/config: structs `loaded_domain`, `binding`, `converted_domain`; globals `_nl_msg_cat_cntr`, `_nl_domain_bindings`, default domain/dir names; internal APIs `_nl_find_domain`, `_nl_load_domain`, `_nl...

### `sources/base-system/bash/lib/intl/gmo.h`

- Status: `OK`
- - Purpose: Defines GNU `.mo` binary catalog file format constants and on-disk structs.
- - Important symbols/config: `_MAGIC`, `_MAGIC_SWAPPED`, `MO_REVISION_NUMBER*`; typedef `nls_uint32`; structs `mo_file_header`, `string_desc`, `sysdep_segment`, `sysdep_string`.

### `sources/base-system/bash/lib/intl/hash-string.c`

- Status: `OK`
- - Purpose: Implements `__hash_string` (PJW/hashpjw) for catalog hash-table lookups.
- - Important symbols/config: `HASHWORDBITS` usage and nibble-shift/xor mixing loop.

### `sources/base-system/bash/lib/intl/hash-string.h`

- Status: `OK`
- - Purpose: Declares hash function interface and symbol-renaming policy outside libc builds.
- - Important symbols/config: `HASHWORDBITS 32`; macro remap to `libintl_hash_string`/`hash_string`; prototype `unsigned long int __hash_string(const char*)`.

### `sources/base-system/bash/lib/intl/intl-compat.c`

- Status: `OK`
- - Purpose: Compatibility stubs exporting unprefixed gettext APIs that forward to `libintl_*` implementations.
- - Important symbols/config: Re-defines/undefines standard names, `DLL_EXPORTED` visibility branch, wrappers for all key APIs (`gettext`, `dgettext`, `textdomain`, etc.).

### `sources/base-system/bash/lib/intl/intl-exports.c`

- Status: `OK`
- - Purpose: Forces export of selected libintl symbols on Cygwin, especially data symbol plumbing.
- - Important symbols/config: `IMP(x)` naming variation by ABI width, `VARIABLE(x)` asm-based export directive, `VARIABLE(libintl_version)`.

### `sources/base-system/bash/lib/intl/l10nflist.c`

- Status: `OK`
- - Purpose: Builds and caches locale-dependent catalog filename candidates and inheritance chains.
- - Important symbols/config: `_nl_make_l10nflist`, `_nl_normalize_codeset`, `pop()` bit-count helper, successor graph in `struct loaded_l10nfile`.

### `sources/base-system/bash/lib/intl/langprefs.c`

- Status: `OK`
- - Purpose: Determines OS-level default language preference list when environment variables are insufficient.
- - Important symbols/config: `_nl_language_preferences_default`; platform helpers for macOS CoreFoundation and multiple Win32 API eras (MUI, ME, 95, system fallback).

### `sources/base-system/bash/lib/intl/libgnuintl.h.in`

- Status: `OK`
- - Purpose: Older/generated-template public header redirecting gettext-family APIs to `libintl_*` symbols.
- - Important symbols/config: `_INTL_REDIRECT_*` strategy selection (asm/inline/macros), declarations for gettext/domain/plural APIs, `libintl_set_relocation_prefix`.

### `sources/base-system/bash/lib/intl/libgnuintl.in.h`

- Status: `OK`
- - Purpose: Modern, feature-rich public header template for GNU libintl API plus optional stdio/locale function interposition.
- - Important symbols/config: `LIBINTL_VERSION`, redirected gettext API declarations, optional overrides for `printf` family (`!HAVE_POSIX_PRINTF`), locale function enhancements (`newlocale`, `setlocale`) and Win32 `wbi...

### `sources/base-system/bash/lib/intl/loadinfo.h`

- Status: `OK`
- - Purpose: Declares locale/candidate-file lookup APIs and shared constants for catalog discovery pipeline.
- - Important symbols/config: `PATH_SEPARATOR`, XPG mask bits (`XPG_*`), `struct loaded_l10nfile`, prototypes `_nl_make_l10nflist`, `_nl_expand_alias`, `_nl_explode_name`, `_nl_normalize_codeset`.

### `sources/base-system/bash/lib/intl/loadmsgcat.c`

- Status: `OK`
- - Purpose: Loads, validates, and materializes `.mo` catalogs into `loaded_domain` runtime structures, including optional sysdep-string expansion and conversion-cache lifecycle.
- - Important symbols/config: `_nl_load_domain`, `_nl_unload_domain` (glibc), `get_sysdep_segment_value`, global `_nl_msg_cat_cntr`; mmap/read fallback, magic/revision checks, hash table setup, plural header parsing via...

### `sources/base-system/bash/lib/intl/localcharset.c`

- Status: `OK`
- Implements `locale_charset()`, which returns a canonicalized character encoding name for the active locale across many OS families.
- - `locale_charset()`: main API.

### `sources/base-system/bash/lib/intl/localcharset.h`

- Status: `OK`
- Public declaration and contract for locale encoding canonicalization (`locale_charset`).
- - `extern const char * locale_charset (void);`

### `sources/base-system/bash/lib/intl/locale.alias`

- Status: `OK`
- Static locale alias database mapping colloquial/legacy locale names to concrete locale identifiers.
- - File format: two-column alias mapping (case-insensitive interpretation).

### `sources/base-system/bash/lib/intl/localealias.c`

- Status: `OK`
- Resolves locale name aliases to canonical locale names by loading and querying `locale.alias` files.
- - `_nl_expand_alias(const char *name)`: public resolver.

### `sources/base-system/bash/lib/intl/localename-table.c`

- Status: `OK`
- Defines shared hash-table storage/lock used to associate `locale_t` objects with per-category locale names.
- - `locale_hash_function(locale_t x)`: pointer-based hash.

### `sources/base-system/bash/lib/intl/localename-table.in.h`

- Status: `OK`
- Template header defining ABI/layout for shared `locale_t`-to-category-name mapping table.
- - `struct locale_categories_names { const char *category_name[6]; }`.

### `sources/base-system/bash/lib/intl/localename.c`

- Status: `OK`
- Primary locale-name resolver: determines current locale, canonicalizes syntax, and handles thread/global/default locale fallbacks across Unix, macOS, Windows, Cygwin, and Solaris/AIX variants.
- - Public flow: `gl_locale_name()` -> `gl_locale_name_thread()` -> `gl_locale_name_posix()` -> `gl_locale_name_default()`.

### `sources/base-system/bash/lib/intl/lock.c`

- Status: `OK`
- Implements portable lock primitives declared in `lock.h` for C11 threads and POSIX threads, including rwlocks, recursive locks, and once-execution helpers.
- - C11 paths: `glthread_lock_*`, `glthread_rwlock_*`, `glthread_recursive_lock_*` using `mtx_t`/`cnd_t`.

### `sources/base-system/bash/lib/intl/lock.h`

- Status: `OK`
- Cross-platform synchronization abstraction header for libintl/gnulib: normal locks, rwlocks, recursive locks, and once primitives.
- - Type families and macros: `gl_lock_t`, `gl_rwlock_t`, `gl_recursive_lock_t`, `gl_once_t`.

### `sources/base-system/bash/lib/intl/log.c`

- Status: `OK`
- Appends untranslated message occurrences to a log file for diagnostics/localization workflows.
- - `_nl_log_untranslated(...)`: exported logger.

### `sources/base-system/bash/lib/intl/ngettext.c`

- Status: `OK`
- Implements plural-aware `ngettext` entry point as a thin wrapper over `dcngettext` with `LC_MESSAGES` category.
- - Macros select symbol names by build context:

### `sources/base-system/bash/lib/intl/os2compat.c`

- Status: `OK`
- OS/2-specific compatibility layer for environment access and runtime path initialization used by libintl.
- - `_nl_getenv(const char *name)`: environment lookup via `DosScanEnv` (DLL-safe).

### `sources/base-system/bash/lib/intl/os2compat.h`

- Status: `OK`
- Header-level OS/2 compatibility remaps for libintl configuration and libc quirks.
- - Rebinds `LIBDIR`, `LOCALEDIR`, `LOCALE_ALIAS_PATH` to runtime globals unless `OS2_AWARE`.

### `sources/base-system/bash/lib/intl/osdep.c`

- Status: `OK`
- Tiny OS-dispatch compilation unit selecting platform-specific intl support source.
- - `#if __CYGWIN__ || __MINGW32__` -> includes `intl-exports.c`.

### `sources/base-system/bash/lib/intl/plural-exp.c`

- Status: `OK`
- Handles extraction/parsing of plural form metadata and provides default Germanic plural rule when metadata is missing/invalid.
- - `GERMANIC_PLURAL`: AST representing `n != 1`.

### `sources/base-system/bash/lib/intl/plural-exp.h`

- Status: `OK`
- Declares AST model and parser/evaluator interfaces for gettext plural expressions.
- - `enum expression_operator`: unary/binary/ternary plural expression ops.

### `sources/base-system/bash/lib/intl/plural.c`

- Status: `OK`
- Generated Bison parser implementation for gettext plural-form expressions. It parses formulas like `n != 1` into an expression tree used later to pick plural message variants.
- - Parser entry: `yyparse` (macro-mapped to `__gettextparse` / `PLURAL_PARSE`).

### `sources/base-system/bash/lib/intl/plural.h`

- Status: `OK`
- Generated Bison parser interface header for plural-expression parsing.
- - Token enum (`YYTOKENTYPE`): includes grouped operator tokens and `NUMBER`.

### `sources/base-system/bash/lib/intl/plural.y`

- Status: `OK`
- Canonical grammar for gettext plural-form expressions. Generates parser code that turns plural formulas into expression trees.
- - Parse/lex parameters: `struct parse_args *arg`.

### `sources/base-system/bash/lib/intl/printf-args.c`

- Status: `OK`
- Fetches variadic arguments into a typed argument array used by gettext's positional-printf replacement path.
- - Main routine: `PRINTF_FETCHARGS(va_list, arguments*)` (macro-parameterized name/staticness).

### `sources/base-system/bash/lib/intl/printf-args.h`

- Status: `OK`
- Defines the decomposed variadic-argument model for portable positional `printf` implementation.
- - `arg_type` enum covers integer/float/string/pointer/count-pointer types plus optional unistdio extensions.

### `sources/base-system/bash/lib/intl/printf-parse.c`

- Status: `OK`
- Parses `printf` format strings into directive metadata and required argument types, including positional arguments.
- - Entry: `PRINTF_PARSE(const CHAR_T *format, DIRECTIVES *d, arguments *a)` (macro-parameterized for narrow/wide use).

### `sources/base-system/bash/lib/intl/printf-parse.h`

- Status: `OK`
- Declares directive/format parse structures and parse API for libintl's portable `printf` implementation.
- - Flag bits: `FLAG_GROUP`, `FLAG_LEFT`, `FLAG_SHOWSIGN`, `FLAG_SPACE`, `FLAG_ALT`, `FLAG_ZERO`, optional `FLAG_LOCALIZED`.

### `sources/base-system/bash/lib/intl/printf.c`

- Status: `OK`
- Implements libintl replacement `printf` family with positional-format support and cross-platform consistency.
- - Exported wrappers: `libintl_vfprintf/fprintf/vprintf/printf`, `vsprintf/sprintf`, `vsnprintf/snprintf`, `vasprintf/asprintf`, and wide-char variants when enabled.

### `sources/base-system/bash/lib/intl/ref-add.sin`

- Status: `OK`
- Sed script template that adds `@PACKAGE@` into a "Packages using this file" reference line.
- - Matches line prefix: `# Packages using this file:`.

### `sources/base-system/bash/lib/intl/ref-del.sin`

- Status: `OK`
- Sed script template that removes `@PACKAGE@` from a "Packages using this file" reference line.
- - Matches line prefix: `# Packages using this file:`.

### `sources/base-system/bash/lib/intl/relocatable.c`

- Status: `OK`
- Implements runtime path relocation for relocatable installations, rewriting paths from original install prefix to current prefix.
- - Prefix state: `orig_prefix/orig_prefix_len`, `curr_prefix/curr_prefix_len`.

### `sources/base-system/bash/lib/intl/relocatable.h`

- Status: `OK`
- Declares relocatable-installation APIs and compile-time behavior toggles.
- - Feature gate: `ENABLE_RELOCATABLE`.

### `sources/base-system/bash/lib/intl/setlocale-lock.c`

- Status: `OK`
- Provides a process-global lock accessor used by `setlocale_null` helpers to make locale queries thread-safe on platforms where needed.
- - Exported function: `gl_get_setlocale_null_lock()`.

### `sources/base-system/bash/lib/intl/setlocale.c`

- Status: `OK`
- Overrides locale-setting behavior so `""` (default locale request) respects user-preferred locale more reliably across macOS/Windows/Cygwin/Android.
- - Exported APIs: `libintl_setlocale`, and `libintl_newlocale` when `HAVE_NEWLOCALE`.

### `sources/base-system/bash/lib/intl/setlocale_null.c`

- Status: `OK`
- Implements thread-safe locale-name queries (`setlocale(category, NULL)` equivalent) with explicit caller buffers and optional locking.
- - Public APIs: `setlocale_null_r`, `setlocale_null`.

### `sources/base-system/bash/lib/intl/setlocale_null.h`

- Status: `OK`
- Declares thread-safe locale query APIs and recommended buffer sizes.
- - Size constants: `SETLOCALE_NULL_MAX`, `SETLOCALE_NULL_ALL_MAX`.

### `sources/base-system/bash/lib/intl/textdomain.c`

- Status: `OK`
- Implements `textdomain(3)` behavior for selecting/querying current default message domain.
- - Function symbol mapped as `TEXTDOMAIN` (`__textdomain` in glibc, `libintl_textdomain` otherwise).

### `sources/base-system/bash/lib/intl/thread-optim.h`

- Status: `OK`
- Defines a lightweight multithreading check macro used to skip lock overhead in known single-threaded execution.
- - Macro API: `gl_multithreaded()`.

### `sources/base-system/bash/lib/intl/threadlib.c`

- Status: `OK`
- Provides runtime detection helpers for whether POSIX threading is actually active/usable on some platforms.
- - Main helper (conditional): `glthread_in_use()`.

### `sources/base-system/bash/lib/intl/tsearch.c`

- Status: `OK`
- Fallback implementation of `tsearch`/`tfind`/`tdelete`/`twalk` using red-black trees for systems lacking reliable native support.
- - Node model: `struct node_t { key, left, right, red }`.

### `sources/base-system/bash/lib/intl/tsearch.h`

- Status: `OK`
- Compatibility header that either imports native `<search.h>` APIs or declares fallback tree-search interfaces.
- - Feature gate: `HAVE_TSEARCH`.

### `sources/base-system/bash/lib/intl/vasnprintf.c`

- Status: `OK`
- `vasnprintf.c` is the core dynamic-formatting engine used by GNU `libintl`/gnulib to implement `vasnprintf` (and, through macro parametrization, `vasnwprintf`). It parses printf-style format strings, fetches typed arg...
- - Primary API implementation: `VASNPRINTF(DCHAR_T *resultbuf, size_t *lengthp, const FCHAR_T *format, va_list args)`.

### `sources/base-system/bash/lib/intl/vasnprintf.h`

- Status: `OK`
- Declares narrow-character dynamic formatting APIs `asnprintf` and `vasnprintf`, including contract semantics for caller-provided buffers vs heap-allocated output.
- - Public functions:

### `sources/base-system/bash/lib/intl/vasnwprintf.h`

- Status: `OK`
- Declares wide-character counterparts to `vasnprintf`: `asnwprintf` and `vasnwprintf` for dynamically allocated `wchar_t` output.
- - Public functions:

### `sources/base-system/bash/lib/intl/verify.h`

- Status: `OK`
- Provides portable compile-time and assumption macros (`verify`, `verify_expr`, `assume`) across C/C++ compilers with varying support for `_Static_assert`, `static_assert`, and builtins.
- - Core compile-time machinery:

### `sources/base-system/bash/lib/intl/version.c`

- Status: `OK`
- Defines exported `libintl` runtime version integer.
- - Global symbol: `int libintl_version = LIBINTL_VERSION;`

### `sources/base-system/bash/lib/intl/wprintf-parse.h`

- Status: `OK`
- Declares wide-format parse structures and parser entry point used to analyze `wchar_t` printf format strings before argument fetching/rendering.
- - Flag bitmasks:

### `sources/base-system/bash/lib/intl/xsize.c`

- Status: `OK`
- Forces out-of-line emission of inline checked-size helpers from `xsize.h` under gnulib inline policy.
- - Sets `XSIZE_INLINE` to `_GL_EXTERN_INLINE` before including `xsize.h`.

### `sources/base-system/bash/lib/intl/xsize.h`

- Status: `OK`
- Defines overflow-aware `size_t` arithmetic helpers for safe allocation-size computations.
- - Conversion/check macros:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
