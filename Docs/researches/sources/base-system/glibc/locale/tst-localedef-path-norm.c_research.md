# Research: sources/base-system/glibc/locale/tst-localedef-path-norm.c

Source group: `group-002363-2def2d592fea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/locale/iso-639.def`
- **Purpose:** X-macro style language code registry (ISO 639-1/2/3) used to map human language names to locale/address metadata.
- **Important symbols/config:** `DEFINE_LANGUAGE_CODE`, `DEFINE_LANGUAGE_CODE2`, `DEFINE_LANGUAGE_CODE3`; entries include bibliographic vs terminology codes (`639-2/B` vs `639-2/T`).
- **Dependencies/integration:** Consumed by locale build/runtime code (comment points to `ld-address.c` `address_finish`).
- **Risks/study notes:** Data correctness is critical; duplicates/aliases and mixed modern/historic names can cause subtle mapping ambiguity.

### `sources/base-system/glibc/locale/langinfo.h`
- **Purpose:** Public `nl_langinfo`/`nl_langinfo_l` interface and complete `nl_item` namespace.
- **Important symbols/config:** `_NL_ITEM` encoding, `_NL_ITEM_CATEGORY`, `_NL_ITEM_INDEX`; huge enum partitioned by LC_* categories; GNU extensions gated by `__USE_GNU`.
- **Dependencies/integration:** Relies on `bits/locale.h` category IDs and `nl_types.h`; drives both ABI constants and runtime lookups in `nl_langinfo_l.c`.
- **Risks/study notes:** Enum ordering/index stability is ABI-sensitive; category/index monotonicity assumptions are explicitly documented.

### `sources/base-system/glibc/locale/lc-address.c`
- **Purpose:** Instantiates current-locale pointer plumbing for `LC_ADDRESS`.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_ADDRESS)`.
- **Dependencies/integration:** Pulls `localeinfo.h`; contributes per-category TLS indirection in static-linking mode.
- **Risks/study notes:** Minimal code, but symbol presence affects link-time dead-code behavior.

### `sources/base-system/glibc/locale/lc-collate.c`
- **Purpose:** Instantiates current-locale pointer plumbing for `LC_COLLATE`.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_COLLATE)`.
- **Dependencies/integration:** `localeinfo.h`, `<endian.h>`; enables collation category accessors.
- **Risks/study notes:** Same linker/TLS coupling pattern as other `lc-*.c` stubs.

### `sources/base-system/glibc/locale/lc-ctype.c`
- **Purpose:** Instantiates `LC_CTYPE` binding and performs post-load wiring of ctype lookup tables.
- **Important symbols/config:** `_nl_postload_ctype`, `_nl_global_locale.__ctype_*`, TLS caches `__libc_tsd_CTYPE_*`; compatibility symbol references for old GLIBC versions.
- **Dependencies/integration:** Ties locale file data to `<ctype.h>` behavior (`is*`, `to*`); uses `shlib-compat.h` for versioned symbol behavior.
- **Risks/study notes:** ABI/backward-compat complexity is high; wrong table offsets or TLS update timing breaks classification/conversion globally.

### `sources/base-system/glibc/locale/lc-identification.c`
- **Purpose:** Instantiates `LC_IDENTIFICATION` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_IDENTIFICATION)`.
- **Dependencies/integration:** `localeinfo.h` macro expansion.
- **Risks/study notes:** Same weak-symbol/linker participation pattern.

### `sources/base-system/glibc/locale/lc-measurement.c`
- **Purpose:** Instantiates `LC_MEASUREMENT` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_MEASUREMENT)`.
- **Dependencies/integration:** `localeinfo.h`.
- **Risks/study notes:** No local logic; behavior depends entirely on macro mode (`NL_CURRENT_INDIRECT`).

### `sources/base-system/glibc/locale/lc-messages.c`
- **Purpose:** Instantiates `LC_MESSAGES` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_MESSAGES)`.
- **Dependencies/integration:** Enables message regex/string lookups via locale core.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-monetary.c`
- **Purpose:** Instantiates `LC_MONETARY` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_MONETARY)`.
- **Dependencies/integration:** Used by `localeconv`/`nl_langinfo` monetary fields.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-name.c`
- **Purpose:** Instantiates `LC_NAME` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_NAME)`.
- **Dependencies/integration:** Name-format locale category exposure.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-numeric.c`
- **Purpose:** Instantiates `LC_NUMERIC` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_NUMERIC)`.
- **Dependencies/integration:** Numeric formatting consumed by `localeconv`, printf family, etc.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-paper.c`
- **Purpose:** Instantiates `LC_PAPER` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_PAPER)`.
- **Dependencies/integration:** Paper size/category data path.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-telephone.c`
- **Purpose:** Instantiates `LC_TELEPHONE` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_TELEPHONE)`.
- **Dependencies/integration:** Telephone format/category access.
- **Risks/study notes:** Stub-only.

### `sources/base-system/glibc/locale/lc-time.c`
- **Purpose:** Instantiates `LC_TIME` current-locale hook.
- **Important symbols/config:** `_NL_CURRENT_DEFINE (LC_TIME)`.
- **Dependencies/integration:** Date/time strings and era tables.
- **Risks/study notes:** Stub-only here; real complexity is in time-specific consumers.

### `sources/base-system/glibc/locale/loadarchive.c`
- **Purpose:** Loads locale category blobs from `locale-archive` via mmap windows and caches interned locale objects.
- **Important symbols/config:** `archfname`, `ARCHIVE_MAPPING_WINDOW`, `struct archmapped`, `struct locale_in_archive`, `_nl_load_locale_from_archive`, `_nl_archive_subfreeres`.
- **Dependencies/integration:** Uses `locarchive.h` layout (`locarhead`, `namehashent`, `locrecent`), hash from `hashval.h`, data parsing through `_nl_intern_locale_data`.
- **Risks/study notes:** Corruption checks are defensive but partial; relies on archive file stability checks and static process-global caches; complex mmap range management is a key maintenance hotspot.

### `sources/base-system/glibc/locale/loadlocale.c`
- **Purpose:** Loads locale data from individual locale files, validates binary format, internalizes values, and unloads resources.
- **Important symbols/config:** `_nl_category_num_items`, `_nl_value_type_*` tables from `categories.def`, `_nl_intern_locale_data`, `_nl_load_locale`, `_nl_unload_locale`.
- **Dependencies/integration:** File IO + mmap fallback, format magic via `LIMAGIC`, per-category cleanup hooks (`_nl_cleanup_ctype`, `_nl_cleanup_time`).
- **Risks/study notes:** Strict bounds/alignment validation prevents malformed locale file misuse; category type-table mismatches are fatal (`EINVAL`).

### `sources/base-system/glibc/locale/locale.h`
- **Purpose:** Public locale API contract (`setlocale`, `localeconv`, `newlocale` family, `struct lconv`).
- **Important symbols/config:** LC_* constants, LC_*_MASK bitmasks, `LC_GLOBAL_LOCALE`, extended locale APIs under `__USE_XOPEN2K8`.
- **Dependencies/integration:** Bridges libc internals to standardized API and GNU extensions.
- **Risks/study notes:** ABI-locked definitions; `struct lconv` layout and semantics must remain stable.

### `sources/base-system/glibc/locale/localeconv.c`
- **Purpose:** Implements `localeconv` by projecting current `LC_NUMERIC`/`LC_MONETARY` values into static `struct lconv`.
- **Important symbols/config:** `__localeconv`, `INT_ELEM` macro converting `\377` sentinel to `CHAR_MAX`, symbol versioning (`GLIBC_2_2`, compat alias for `GLIBC_2_0`).
- **Dependencies/integration:** Reads via `_NL_CURRENT`; exported as versioned `localeconv`.
- **Risks/study notes:** Returns pointer to static storage (not thread-specific object); correctness depends on locale data sentinel interpretation.

### `sources/base-system/glibc/locale/localeinfo.h`
- **Purpose:** Core internal locale runtime header: data structures, access macros, loading APIs, and category metadata.
- **Important symbols/config:** `struct __locale_data`, allocation modes (`ld_malloced`, `ld_mapped`, `ld_archive`), `_NL_CURRENT*` macros, `LIMAGIC`, `UNDELETABLE`, `struct lc_ctype_data`, `struct lc_time_data`.
- **Dependencies/integration:** Central contract for `setlocale/newlocale/nl_langinfo/loadlocale/loadarchive`.
- **Risks/study notes:** Most sensitive internal header; macro behavior diverges by build mode (`NL_CURRENT_INDIRECT`), making static/shared behavior analysis important.

### `sources/base-system/glibc/locale/localename.c`
- **Purpose:** Returns current locale name string for a category.
- **Important symbols/config:** `__current_locale_name`.
- **Dependencies/integration:** Directly reads `_NL_CURRENT_LOCALE->__names[category]`.
- **Risks/study notes:** Thin accessor; assumes valid category from caller.

### `sources/base-system/glibc/locale/locarchive.h`
- **Purpose:** Binary format definitions for locale archive file and in-memory handling structs.
- **Important symbols/config:** `AR_MAGIC`, `struct locarhead`, `namehashent`, `sumhashent`, `locrecent`, `locarhandle`, `locale_data_t`.
- **Dependencies/integration:** Consumed by archive producer/consumer tools and `loadarchive.c`.
- **Risks/study notes:** On-disk layout compatibility critical; field-size/offset assumptions are hard constraints.

### `sources/base-system/glibc/locale/mb_cur_max.c`
- **Purpose:** Implements `__ctype_get_mb_cur_max`.
- **Important symbols/config:** Reads `_NL_CTYPE_MB_CUR_MAX` through `_NL_CURRENT_WORD`.
- **Dependencies/integration:** Connects locale CTYPE settings to multibyte conversion limits.
- **Risks/study notes:** Very small, but relied on broadly by multibyte APIs.

### `sources/base-system/glibc/locale/newlocale.c`
- **Purpose:** Builds/updates locale objects (`locale_t`) for explicit per-thread/per-call locale usage.
- **Important symbols/config:** `__newlocale_1`, `__newlocale`, `ERROR_RETURN`, `__libc_setlocale_lock`, category-mask/composite-name handling.
- **Dependencies/integration:** Uses `_nl_find_locale`, `_nl_remove_locale`, `_nl_default_locale_path`, and updates ctype fast-path pointers in locale object.
- **Risks/study notes:** Error-path cleanup and base-object replacement are subtle; lock coverage is key for shared global locale data safety.

### `sources/base-system/glibc/locale/nl_langinfo.c`
- **Purpose:** Public `nl_langinfo` wrapper using current thread locale.
- **Important symbols/config:** `nl_langinfo` delegates to `__nl_langinfo_l(item, _NL_CURRENT_LOCALE)`.
- **Dependencies/integration:** Front door for `langinfo.h` constants.
- **Risks/study notes:** Logic is in `_l` variant.

### `sources/base-system/glibc/locale/nl_langinfo_l.c`
- **Purpose:** Locale-object-aware resolver for `nl_item` strings.
- **Important symbols/config:** Category/index extraction macros, `NL_LOCALE_NAME` special-case, bounds checks, weak alias `nl_langinfo_l`.
- **Dependencies/integration:** Reads category tables from locale object; in indirect mode references category TLS symbols to force linkage.
- **Risks/study notes:** Invalid category/index returns empty string (not errno-based failure), which callers must interpret correctly.

### `sources/base-system/glibc/locale/outdigits.h`
- **Purpose:** Inline helper to encode localized multibyte output digit string for numeric formatting paths.
- **Important symbols/config:** `outdigit_value`, `_NL_CTYPE_OUTDIGIT0_MB + n`.
- **Dependencies/integration:** Used by formatting code that emits alternative numeral systems.
- **Risks/study notes:** Writes backwards into buffer (`s -= dlen`); callers must pre-reserve enough space.

### `sources/base-system/glibc/locale/outdigitswc.h`
- **Purpose:** Wide-char variant for localized output digits.
- **Important symbols/config:** `outdigitwc_value`, `_NL_CTYPE_OUTDIGIT0_WC + n`.
- **Dependencies/integration:** Wide-character formatting code paths.
- **Risks/study notes:** Assumes locale provides valid wide-digit entries.

### `sources/base-system/glibc/locale/setlocale.c`
- **Purpose:** Implements global locale mutation/query (`setlocale`) plus locale subsystem free-resource cleanup.
- **Important symbols/config:** `_nl_category_names*` tables, `CATEGORY_USED`, `_nl_category_postload`, `new_composite_name`, `setname`, `setdata`, `_nl_locale_subfreeres`.
- **Dependencies/integration:** Central orchestrator calling `_nl_find_locale`, postload hooks (notably ctype), and message catalog counter `_nl_msg_cat_cntr`.
- **Risks/study notes:** Complex composite-locale parsing and rollback paths; global lock correctness and memory ownership of copied names are primary fragility points.

### `sources/base-system/glibc/locale/strlen-hash.h`
- **Purpose:** Inline string hash (`hashpjw`-style) for known-length strings.
- **Important symbols/config:** `HASHWORDBITS`, `hash_string`.
- **Dependencies/integration:** Used in locale/name hash table lookups.
- **Risks/study notes:** Assumes `size_t` >= 32 bits; deterministic but non-cryptographic.

### `sources/base-system/glibc/locale/tst-C-locale.c`
- **Purpose:** Regression test validating `C`/`POSIX` locale semantics across `localeconv`, `nl_langinfo(_l)`, ctype/wctype parity.
- **Important symbols/config:** `run_test`, exhaustive STR/WSTR tests, `newlocale`/`freelocale` checks.
- **Dependencies/integration:** Exercises both global and locale_t APIs plus character classification/mapping functions.
- **Risks/study notes:** Broad baseline test; failures indicate ABI/semantic regression in core locale tables.

### `sources/base-system/glibc/locale/tst-duplocale.c`
- **Purpose:** Minimal smoke test for `duplocale (LC_GLOBAL_LOCALE)` and `freelocale`.
- **Important symbols/config:** `do_test`.
- **Dependencies/integration:** Validates API tolerance for global locale sentinel duplication path.
- **Risks/study notes:** Very shallow coverage.

### `sources/base-system/glibc/locale/tst-locale-locpath.sh`
- **Purpose:** Shell test ensuring `locale` command reports LOCPATH warning and expected outputs on invalid locale.
- **Important symbols/config:** Controlled env (`LANG=`, `LC_ALL=invalid-locale`, `LOCPATH=does-not-exist`), compares stdout/stderr with golden files.
- **Dependencies/integration:** Runs dynamic loader + `locale` binary in test harness env.
- **Risks/study notes:** Output-string-sensitive; fragile to message wording changes.

### `sources/base-system/glibc/locale/tst-localedef-path-norm.c`
- **Purpose:** Tests localedef output-path normalization rules for codesets/modifiers and absolute paths.
- **Important symbols/config:** `struct test_closure`, parallelized `run_test`, nine scenario matrix.
- **Dependencies/integration:** Uses support test framework and subprocess execution of `localedef`.
- **Risks/study notes:** Concurrency speeds runtime but can hide ordering assumptions; validates normalization boundaries (`@` and absolute-path bypass).

### `sources/base-system/glibc/locale/tst-locname.c`
- **Purpose:** Verifies `_NL_LOCALE_NAME(LC_CTYPE)` via `nl_langinfo` returns `"C"` in default state.
- **Important symbols/config:** Single assertion around `nl_langinfo`.
- **Dependencies/integration:** Directly tests `NL_LOCALE_NAME` special-case in `nl_langinfo_l`.
- **Risks/study notes:** Narrow, targeted sanity check.

### `sources/base-system/glibc/locale/tst-newlocale.c`
- **Purpose:** Regression test for historical `newlocale` leak (BZ #25770), especially with `LOCPATH` set.
- **Important symbols/config:** `mtrace`, `newlocale (1 << LC_CTYPE, "POSIX", NULL)`, `freelocale`.
- **Dependencies/integration:** Memory tracing + support checks.
- **Risks/study notes:** Leak detection behavior depends on test environment tooling.

### `sources/base-system/glibc/locale/uselocale.c`
- **Purpose:** Implements per-thread locale switch/query.
- **Important symbols/config:** `__uselocale`, `LC_GLOBAL_LOCALE` mapping to `_nl_global_locale`, updates per-category TLS pointers in indirect mode.
- **Dependencies/integration:** Synchronizes locale object switch with ctype TSD caches.
- **Risks/study notes:** TLS pointer updates are performance-critical and correctness-critical for thread-local locale semantics.

### `sources/base-system/glibc/locale/weight.h`
- **Purpose:** Inline multibyte collation weight index resolver for `strcoll/strxfrm` internals.
- **Important symbols/config:** `findidx` over `table`, `indirect`, `extra`; handles direct hits, explicit sequences, and ranges; alignment handling with `LOCFILE_ALIGNED_P`.
- **Dependencies/integration:** Consumes locale collation tables parsed from locale data.
- **Risks/study notes:** Dense pointer arithmetic and variable-length table walking; high bug risk if table format assumptions drift.

### `sources/base-system/glibc/locale/weightwc.h`
- **Purpose:** Wide-character analogue of collation weight resolution.
- **Important symbols/config:** `findidx`, `__collidx_table_lookup`, range logic for `wint_t` sequences.
- **Dependencies/integration:** Used in wide-character collation paths.
- **Risks/study notes:** Similar complexity/risk profile as `weight.h`, with additional wide-char table assumptions.

### `sources/base-system/glibc/locale/xlocale.c`
- **Purpose:** Defines immutable canonical `C` locale object (`_nl_C_locobj`).
- **Important symbols/config:** Category table initialization via `categories.def`, `__names` all set to `_nl_C_name`, prewired ctype tables.
- **Dependencies/integration:** Baseline locale object used by `setlocale/newlocale/uselocale` fast paths.
- **Risks/study notes:** Foundational singleton; any mismatch with `_nl_C_*` data definitions impacts all default locale behavior.

