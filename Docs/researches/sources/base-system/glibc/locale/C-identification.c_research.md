# Research: sources/base-system/glibc/locale/C-identification.c

Source group: `group-002362-87017274f105`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/locale/C-address.c`
- **Purpose:** Defines built-in `LC_ADDRESS` data for the `C` locale.
- **Important symbols/config:** `_nl_C_LC_ADDRESS` (`__locale_data`) with 13 fields; postal format is `%a%N%f%N%d%N%b%N%s %h %e %r%N%C-%z %T%N%c%N`.
- **Dependencies:** `localeinfo.h`, `_nl_C_name`, `_nl_C_codeset`, `UNDELETABLE`.
- **Integration role:** Used when locale resolution selects `C`/`POSIX`; no external locale file needed.
- **Risks:** Field order must match `_NL_ADDRESS_*` indexes in locale metadata; empty placeholders may surprise consumers expecting country/language strings.
- **Study notes:** This is mostly a constant table aligned to ISO 14652 section 4.10.

### `sources/base-system/glibc/locale/C-collate-seq.c`
- **Purpose:** Provides default byte and wide-char collation sequence tables for `C` locale.
- **Important symbols/config:** `collseqmb[256]` identity map (`0x00..0xFF`), `_Static_assert(sizeof(collseqmb)==256)`, `collseqwc[]` trie-like table for wide chars.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Included by `C-collate.c` and exported through `_NL_COLLATE_COLLSEQMB/_WC`.
- **Risks:** Binary table layout is positional; any structural change must stay compatible with `__collseq_table_lookup`.
- **Study notes:** `C` collation is effectively code-point order for these ranges.

### `sources/base-system/glibc/locale/C-collate.c`
- **Purpose:** Defines built-in `LC_COLLATE` data for the `C` locale.
- **Important symbols/config:** `_nl_C_LC_COLLATE` with 19 values; most rule/weight tables are `NULL`; `collseqmb`/`collseqwc` are populated.
- **Dependencies:** `localeinfo.h`, `C-collate-seq.c`, `_nl_C_codeset`.
- **Integration role:** Fast-path collation behavior for `C` locale without loading external locale files.
- **Risks:** Consumers depend on `_NL_COLLATE_*` index positions; null rule tables imply simple collation only.
- **Study notes:** This is the minimal collation model: no tailoring rules, only sequence lookup.

### `sources/base-system/glibc/locale/C-ctype.c`
- **Purpose:** Implements full built-in `LC_CTYPE` tables for classification, case mapping, width, and transliteration defaults.
- **Important symbols/config:** Large static tables (`_nl_C_LC_CTYPE_class`, `class32`, `toupper`, `tolower`), class/map trie structures, `NR_FIXED/NR_CLASSES/NR_MAPS`, compile-time assertion against `_NL_CTYPE_EXTRA_MAP_1`, translit tables via `C-translit.h`.
- **Dependencies:** `localeinfo.h`, `<wcsmbs/wcsmbsload.h>`, `C-translit.h`, `_nl_C_name`, `_nl_C_codeset`.
- **Integration role:** Central for `is*`, `to*`, `wctype`, transliteration, and digit handling in `C` locale; also seeds global locale ctype pointers.
- **Risks:** Extremely ABI/index-sensitive; offsets and header layouts must match runtime lookup logic; wrong table sizing breaks classification/case conversion.
- **Study notes:** Key file for understanding glibc locale internals: fixed-index value arrays + compact trie/mask encodings.

### `sources/base-system/glibc/locale/C-identification.c`
- **Purpose:** Defines built-in `LC_IDENTIFICATION` metadata for `C` locale.
- **Important symbols/config:** `_nl_C_LC_IDENTIFICATION` with title/source/contact/revision/date/category descriptors.
- **Dependencies:** `localeinfo.h`, `_nl_C_name`, `_nl_C_codeset`.
- **Integration role:** Supplies informational locale metadata queried by tools/APIs.
- **Risks:** Statically embedded historical metadata may be outdated by modern standards but is intentional for canonical `C`.
- **Study notes:** Pure data table, aligned to ISO 14652 section 4.12.

### `sources/base-system/glibc/locale/C-measurement.c`
- **Purpose:** Defines built-in `LC_MEASUREMENT` for `C` locale.
- **Important symbols/config:** `_nl_C_LC_MEASUREMENT` has measurement byte `"\1"` plus codeset.
- **Dependencies:** `localeinfo.h`, `_nl_C_codeset`.
- **Integration role:** Default measurement system metadata in `C` locale.
- **Risks:** Byte semantics are index/standard-defined; misuse as string could confuse readers.
- **Study notes:** Very small category; mostly a standards placeholder.

### `sources/base-system/glibc/locale/C-messages.c`
- **Purpose:** Defines built-in `LC_MESSAGES` behavior for yes/no expression matching.
- **Important symbols/config:** `YESEXPR="^[yY]"`, `NOEXPR="^[nN]"`, GNU extension yesstr/nostr empty, codeset field.
- **Dependencies:** `localeinfo.h`.
- **Integration role:** Affects utilities and APIs that parse localized yes/no responses.
- **Risks:** Regex assumptions are ASCII-centric; correct for `C` locale but not universal.
- **Study notes:** Minimal POSIX defaults + glibc extensions.

### `sources/base-system/glibc/locale/C-monetary.c`
- **Purpose:** Defines built-in `LC_MONETARY` values for `C` locale.
- **Important symbols/config:** `_nl_C_LC_MONETARY` with 46 entries; many fields use `not_available = "\377"`; conversion rate `{1,1}`; validity dates `10101..99991231`.
- **Dependencies:** `localeinfo.h`, `uint32_t`.
- **Integration role:** Supplies localeconv monetary fields when using `C` locale.
- **Risks:** Sentinel `\377` and positional fields are fragile if interpreted incorrectly; date and dual-currency fields rely on strict index mapping.
- **Study notes:** This category demonstrates how glibc encodes “unspecified” monetary properties.

### `sources/base-system/glibc/locale/C-name.c`
- **Purpose:** Defines built-in `LC_NAME` formatting defaults.
- **Important symbols/config:** Name format `%p%t%g%t%m%t%f`; other honorific fields empty; codeset set.
- **Dependencies:** `localeinfo.h`, `_nl_C_codeset`.
- **Integration role:** Used by APIs/tools referencing locale name-person formatting metadata.
- **Risks:** Mostly low; index mismatch is primary technical risk.
- **Study notes:** ISO 14652-based metadata, largely blank in `C`.

### `sources/base-system/glibc/locale/C-numeric.c`
- **Purpose:** Defines built-in `LC_NUMERIC` values.
- **Important symbols/config:** Decimal point `"."`, thousands/grouping empty, wide-char decimal point `L'.'`, codeset.
- **Dependencies:** `localeinfo.h`.
- **Integration role:** Controls numeric formatting/parsing defaults in `C` locale.
- **Risks:** Minimal; strict item ordering still required.
- **Study notes:** Core assumption behind classic C numeric parsing is encoded here.

### `sources/base-system/glibc/locale/C-paper.c`
- **Purpose:** Defines built-in `LC_PAPER` dimensions.
- **Important symbols/config:** Height `297`, width `210`, plus codeset.
- **Dependencies:** `localeinfo.h`.
- **Integration role:** Provides default paper metadata for `C` locale.
- **Risks:** Semantic mismatch for regions using Letter size; this is a standards-based default, not region-specific behavior.
- **Study notes:** Another small fixed-field locale category.

### `sources/base-system/glibc/locale/C-telephone.c`
- **Purpose:** Defines built-in `LC_TELEPHONE` metadata.
- **Important symbols/config:** International format `"+%c %a %l"`; other strings empty; codeset.
- **Dependencies:** `localeinfo.h`.
- **Integration role:** Exposes phone-format metadata where queried.
- **Risks:** Mostly placeholder defaults; limited practical formatting detail.
- **Study notes:** ISO 14652 section 4.11 mapping.

### `sources/base-system/glibc/locale/C-time.c`
- **Purpose:** Defines full built-in `LC_TIME` data for `C` locale.
- **Important symbols/config:** Day/month names (narrow and wide), AM/PM, default formats (`%a %b %e %H:%M:%S %Y`, `%m/%d/%y`, etc.), week settings, date format with timezone, codeset, alt month arrays.
- **Dependencies:** `localeinfo.h`, `<stdint.h>`.
- **Integration role:** Drives `strftime`/time locale behavior for default locale paths.
- **Risks:** Very index-dense (159 entries); any reordering breaks `_NL_TIME_*` lookups.
- **Study notes:** Good reference for how glibc duplicates narrow/wide strings in locale value tables.

### `sources/base-system/glibc/locale/C-translit.h.in`
- **Purpose:** Source transliteration rule list used to generate C tables for `LC_CTYPE`.
- **Important symbols/config:** Sorted `"codepoint sequence" -> "replacement"` mappings; includes punctuation, scripts (Greek/Cyrillic/etc.), fullwidth forms, math alphanumerics, variation selectors.
- **Dependencies:** Processed by `gen-translit.py` into `C-translit.h`.
- **Integration role:** Enables default transliteration (`use_translit = 1` in `C` ctype data) for non-ASCII input fallback behavior.
- **Risks:** Must stay lexicographically sorted by input codepoint sequence; malformed escapes/order break generator.
- **Study notes:** Massive data file; review with tooling, not manual diffing.

### `sources/base-system/glibc/locale/C_name.c`
- **Purpose:** Centralizes constant names for standard locales and codeset.
- **Important symbols/config:** `_nl_C_name="C"`, `_nl_POSIX_name="POSIX"`, `_nl_C_codeset="ANSI_X3.4-1968"`.
- **Dependencies:** `localeinfo.h`.
- **Integration role:** Shared across many locale object definitions to avoid duplicated literals.
- **Risks:** Changing these affects identity checks and numerous fast paths.
- **Study notes:** Small but foundational constants.

### `sources/base-system/glibc/locale/Makefile`
- **Purpose:** Build orchestration for locale runtime, programs (`locale`, `localedef`), tests, and generated artifacts.
- **Important symbols/config:** `categories` list, `aux` objects (`C-*`, `lc-*`), `generated += C-translit.h`, gperf rule for keyword headers, compile flags and paths (`COMPLOCALEDIR`, `LOCALE_ALIAS_PATH`), `libBrokenLocale`.
- **Dependencies:** `../Makeconfig`, `../Rules`, Python (`gen-translit.py`), gperf, shell/perl for specific tests.
- **Integration role:** Connects locale data sources, helper programs, tests, and install targets.
- **Risks:** Path/CPP macro mismatches can break runtime locale discovery; generated file dependencies are critical for reproducible builds.
- **Study notes:** Map this file first when tracing how locale sources become runtime artifacts.

### `sources/base-system/glibc/locale/SYS_libc.c`
- **Purpose:** Defines shared gettext domain constant for internal libc messages.
- **Important symbols/config:** `_libc_intl_domainname = "libc"` with `libc_hidden_data_def`.
- **Dependencies:** `<libintl.h>`.
- **Integration role:** Avoids duplicate string literals and exports hidden internal data symbol.
- **Risks:** Symbol visibility/versioning must stay consistent with `Versions`.
- **Study notes:** Tiny file with ABI significance.

### `sources/base-system/glibc/locale/Versions`
- **Purpose:** Symbol version script for locale-related exports in `libc` and `libBrokenLocale`.
- **Important symbols/config:** Version blocks `GLIBC_2.0`, `2.1`, `2.2`, `2.3`, `2.38`, and `GLIBC_PRIVATE`; includes locale APIs and internal collate globals.
- **Dependencies:** Linker versioning infrastructure.
- **Integration role:** Preserves ABI compatibility across glibc releases.
- **Risks:** Wrong symbol placement/version tag causes ABI regressions.
- **Study notes:** Essential when adding/changing exported locale symbols.

### `sources/base-system/glibc/locale/broken_cur_max.c`
- **Purpose:** Compatibility hack for broken applications misusing `MB_CUR_MAX` semantics.
- **Important symbols/config:** Replacement `__ctype_get_mb_cur_max()` maps `_NL_CTYPE_MB_CUR_MAX` encoded level to max bytes via fixed table `{1,1,1,2,2,3,4}`.
- **Dependencies:** `nl_langinfo`, locale internals (`union locale_data_value`), `libBrokenLocale`.
- **Integration role:** Built into `libBrokenLocale` and optionally preloaded/linked to override normal behavior.
- **Risks:** Intentionally non-standard behavior; can mask app bugs and diverge from strict interpretation.
- **Study notes:** Historical compatibility layer, not core locale logic.

### `sources/base-system/glibc/locale/categories.def`
- **Purpose:** Master schema for locale categories/items used by libc and locale tools.
- **Important symbols/config:** `DEFINE_CATEGORY`/`DEFINE_ELEMENT` macro inventory for `LC_*`; type metadata (`string`, `word`, arrays), optional/standard flags, postload hook for `LC_CTYPE`.
- **Dependencies:** Consumed by multiple compilation units via macro redefinition.
- **Integration role:** Single source of truth for category item ordering and identifiers.
- **Risks:** Any item reorder/addition has widespread ABI/runtime impact; must stay synchronized with hardcoded tables (especially `C-ctype.c`).
- **Study notes:** Read this before interpreting `values[]` indices in any `C-*.c` locale table.

### `sources/base-system/glibc/locale/coll-lookup.c`
- **Purpose:** Implements generic 3-level table lookup helpers for collation index/sequence tables.
- **Important symbols/config:** `__collidx_table_lookup` (default `0`), `__collseq_table_lookup` (default `0xffffffff`), header fields `[shift1,bound,shift2,mask2,mask3]` + offset tables.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Runtime decoder for compact collation table encodings produced/embedded elsewhere.
- **Risks:** Assumes exact binary layout and alignment of table blobs; malformed inputs can yield invalid reads.
- **Study notes:** Key to understanding `collseqwc` and related trie-like encodings.

### `sources/base-system/glibc/locale/coll-lookup.h`
- **Purpose:** Internal declarations for collation lookup helpers.
- **Important symbols/config:** Hidden prototypes for `__collidx_table_lookup` and `__collseq_table_lookup`.
- **Dependencies:** `<stdint.h>`.
- **Integration role:** Shared internal API between collation components.
- **Risks:** Signature mismatch with implementation would be subtle and dangerous.
- **Study notes:** Straightforward interface header.

### `sources/base-system/glibc/locale/duplocale.c`
- **Purpose:** Implements `__duplocale`/`duplocale`.
- **Important symbols/config:** Special handling for `_nl_C_locobj_ptr` and `LC_GLOBAL_LOCALE`; global lock `__libc_setlocale_lock`; increments per-category `usage_count`; duplicates names into one allocated block.
- **Dependencies:** locale internals, locking (`libc-lock.h`), allocation/string routines.
- **Integration role:** Core API for cloning locale objects safely across threads.
- **Risks:** Concurrency and refcount correctness are critical; assumes name pointers equal to `_nl_C_name` for canonical C shortcut.
- **Study notes:** Pairs with `freelocale.c`; study both for lifecycle semantics.

### `sources/base-system/glibc/locale/elem-hash.h`
- **Purpose:** Provides hash helper for collation element symbol tables.
- **Important symbols/config:** `elem_hash(const char *str, int32_t n)` left-shift/additive hash, `pure` and `unused`.
- **Dependencies:** none beyond integer types in includers.
- **Integration role:** Internal hashing in collation-related lookup structures.
- **Risks:** Simple hash may collide; callers must handle collision resolution.
- **Study notes:** Header-inline style utility, tuned for internal datasets.

### `sources/base-system/glibc/locale/findlocale.c`
- **Purpose:** Core locale resolution and loading path (`_nl_find_locale`) plus unload helper (`_nl_remove_locale`).
- **Important symbols/config:** Environment fallback (`LC_ALL`, category var, `LANG`), `valid_locale_name` sanitization (length/traversal/slash rules), archive-first loading, alias expansion, XPG name decomposition/fallback mask, codeset compatibility validation via gconv aliases, translit modifier handling, usage count increment.
- **Dependencies:** locale loader internals, archive/cache structures, iconv alias comparators, `categories.def`, mmap/path infrastructure.
- **Integration role:** Central runtime path used by `setlocale`/`newlocale` style operations.
- **Risks:** Security-sensitive parsing/path logic; cache and refcount lifetime errors can leak or misload locales; codeset mismatch handling influences user-visible failures.
- **Study notes:** One of the most important locale runtime files; traces most failure modes (`EINVAL`, `ENOENT`).

### `sources/base-system/glibc/locale/freelocale.c`
- **Purpose:** Implements `__freelocale`/`freelocale`.
- **Important symbols/config:** Ignores static C locale object; acquires global locale lock; decrements usage via `_nl_remove_locale` for deletable categories; frees locale struct.
- **Dependencies:** locale internals + locking.
- **Integration role:** Locale object lifecycle teardown counterpart to `newlocale`/`duplocale`.
- **Risks:** Must never free `UNDELETABLE` or static C locale; lock discipline required to avoid races.
- **Study notes:** Short but correctness-critical memory/refcount path.

### `sources/base-system/glibc/locale/gen-translit.py`
- **Purpose:** Generates `C-translit.h` from `C-translit.h.in`.
- **Important symbols/config:** `StringLiteral` parser for `\x`/escaped literals, ordering validation of translit keys, output of `NTRANSLIT`, `translit_from_idx/tbl`, `translit_to_idx/tbl`.
- **Dependencies:** Python 3 `re`, `sys`; Makefile generation rule.
- **Integration role:** Build-time transformer feeding `C-ctype.c` transliteration tables.
- **Risks:** Strict input format and sort requirement; malformed lines raise exceptions and stop build.
- **Study notes:** Deterministic codegen script; easier to inspect generated structure here than in giant generated header.

### `sources/base-system/glibc/locale/global-locale.c`
- **Purpose:** Defines process-global locale object and thread-local current locale pointer initialization.
- **Important symbols/config:** `_nl_global_locale` with per-category pointers to `_nl_C_*`, names set to `_nl_C_name`, ctype fast pointers offset by `+128`, TLS variable `__libc_tsd_LOCALE`.
- **Dependencies:** `categories.def`, weak refs to `_nl_C_*` data, `tls.h`.
- **Integration role:** Baseline locale state used by `setlocale` and thread locale APIs.
- **Risks:** Weak references and pointer offsets are layout-sensitive; wrong initialization breaks all locale-dependent ctype paths.
- **Study notes:** Connects static C locale tables to runtime default behavior.

### `sources/base-system/glibc/locale/hashval.h`
- **Purpose:** Generic string-key hash function utility.
- **Important symbols/config:** `compute_hashval(key,keylen)` rotates left by 9 then adds byte; returns `~0` instead of zero hash.
- **Dependencies:** `limits.h` and optional caller-defined `hashval_t`.
- **Integration role:** Shared hash primitive in locale tooling/data structures.
- **Risks:** Non-cryptographic; collision behavior depends on caller table strategy.
- **Study notes:** Based on Aho/Sethi/Ullman variant with modifications for short-string collision behavior.

### `sources/base-system/glibc/locale/indigits.h`
- **Purpose:** Inline helper to decode locale-specific multibyte input digits to numeric values.
- **Important symbols/config:** `indigit_value(const char **s, size_t *len, int *decided)`; supports script-level locking via `decided`; uses `_NL_CTYPE_INDIGITS*_MB`.
- **Dependencies:** `langinfo.h`, locale current-item macros, `assert`, `memcmp`.
- **Integration role:** Used in numeric parsing paths that accept localized digit sets.
- **Risks:** Relies on correctly packed digit string tables; `decided` state misuse can misparse mixed-script inputs.
- **Study notes:** Two-phase scan: first current/default level, then additional levels.

### `sources/base-system/glibc/locale/indigitswc.h`
- **Purpose:** Wide-char analogue of `indigits.h`.
- **Important symbols/config:** `indigitwc_value(wchar_t wc, int *decided)` using `_NL_CTYPE_INDIGITS*_WC` tables and level iteration.
- **Dependencies:** `langinfo.h`, locale macros, `assert`.
- **Integration role:** Supports wide-char numeric parsing for localized digits.
- **Risks:** Same statefulness concerns as multibyte variant; depends on table integrity.
- **Study notes:** Simpler than multibyte variant since each candidate is a wchar value.

### `sources/base-system/glibc/locale/iso-3166.def`
- **Purpose:** Macro data list of ISO 3166 country names and numeric/alpha codes.
- **Important symbols/config:** `DEFINE_COUNTRY_CODE(name, alpha2, alpha3, numeric)` entries.
- **Dependencies:** Included by locale compiler components (not shown here), specifically noted for `ld-address.c`.
- **Integration role:** Validation/normalization source for address-related locale definitions.
- **Risks:** Data can age as standards evolve; compile-time macro expansion depends on exact formatting.
- **Study notes:** Treated as authoritative static dataset within glibc locale build logic.

### `sources/base-system/glibc/locale/iso-4217.def`
- **Purpose:** Macro data list of ISO 4217 currency codes for monetary validation.
- **Important symbols/config:** Sorted `DEFINE_INT_CURR("XXX")` entries with comments.
- **Dependencies:** Used by monetary locale tooling (`monetary.c` in localedef side, per comment).
- **Integration role:** Validation whitelist for `int_curr_symbol` and related monetary locale fields.
- **Risks:** Must remain sorted and updated with standard changes; stale codes may affect locale definition acceptance.
- **Study notes:** Data-only file, but order requirement is explicitly important.

