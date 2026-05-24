# Research: sources/base-system/glibc/intl/tst-gettext-c-utf8.c

Source group: `group-002349-ffbb3e769c7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/intl/Depend`
Purpose: Declares build-order dependencies for `intl` on `iconvdata` and `localedata`.  
Important symbols/config: Plain directory list consumed by glibc build system.  
Dependencies/integration: Ensures charset conversion tables and locale data are available before intl tests/build steps.  
Risks/study notes: If ordering breaks, intl tests can fail nondeterministically due to missing locale/iconv assets.

### `sources/base-system/glibc/intl/Makefile`
Purpose: Build/test orchestration for glibc intl/gettext implementation.  
Important symbols/config: `routines`, `aux`, `test-srcs`, `tests-special`, `LOCALES`, `CPPFLAGS` (`LOCALEDIR`, `LOCALE_ALIAS_PATH`), `BISONFLAGS`, generated `plural.c` and `msgs.h`.  
Dependencies/integration: Pulls in `../Makeconfig`, `../Rules`, `../gen-locales.mk`; generates `.mo` fixtures via `msgfmt`; gates some tests on shared libs, thread support, perl.  
Risks/study notes: Heavy conditional test matrix; race prevention around shared `.mo` (`codeset_mo`) is explicit; locale/test-env correctness is central to reliability.

### `sources/base-system/glibc/intl/Versions`
Purpose: Symbol version script for intl symbols exported via libc.  
Important symbols/config: `GLIBC_2.0` exports core gettext APIs and globals; `GLIBC_2.2` adds plural/codeset APIs.  
Dependencies/integration: Controls ABI surface and versioned linkage compatibility.  
Risks/study notes: Any symbol move/removal is ABI-breaking; globals like `_nl_msg_cat_cntr` are externally visible and constrain refactoring.

### `sources/base-system/glibc/intl/bindtextdom.c`
Purpose: Implements `bindtextdomain` and `bind_textdomain_codeset` domain binding state updates.  
Important symbols/config: `set_binding_values`, global `_nl_domain_bindings`, `_nl_state_lock`, cache invalidation via `_nl_msg_cat_cntr++`.  
Dependencies/integration: Uses `gettextP.h` binding struct; consumed by lookup path in `dcigettext.c`.  
Risks/study notes: Memory ownership is subtle (default-dir pointer vs malloc); linked-list ordering by `strcmp` is assumed; thread safety relies on write lock discipline.

### `sources/base-system/glibc/intl/dcgettext.c`
Purpose: Thin wrapper for category-aware singular lookup.  
Important symbols/config: `DCGETTEXT` forwarding to `DCIGETTEXT(... plural=0 ...)`.  
Dependencies/integration: Front-door API into `dcigettext` engine.  
Risks/study notes: Minimal logic; correctness depends entirely on `dcigettext`.

### `sources/base-system/glibc/intl/dcigettext.c`
Purpose: Core gettext engine (domain resolution, locale selection, lookup cache, charset conversion, plural path dispatch).  
Important symbols/config: `_nl_default_dirname`, `_nl_current_default_domain`, `_nl_domain_bindings`, `known_translation_t` tree cache, locks (`_nl_state_lock`, `tree_lock`), security checks (`ENABLE_SECURE`), `guess_category_value`, `_nl_find_domain`, `_nl_find_msg`, `plural_lookup`, `get_output_charset`, `__intl_freemem`.  
Dependencies/integration: Central integrator of `finddomain`, `loadmsgcat`, `plural-exp`, hash lookup, iconv/gconv, locale APIs.  
Risks/study notes: High complexity and many concurrent/shared-state paths; correctness sensitive to lock ordering and cache counter coherence; conversion cache memory management is nontrivial.

### `sources/base-system/glibc/intl/dcngettext.c`
Purpose: Wrapper for category-aware plural lookup.  
Important symbols/config: Calls `DCIGETTEXT(... plural=1, n ...)`.  
Dependencies/integration: API layer atop `dcigettext`.  
Risks/study notes: Very low local risk; plural behavior delegated.

### `sources/base-system/glibc/intl/dgettext.c`
Purpose: Wrapper for domain-scoped lookup in `LC_MESSAGES`.  
Important symbols/config: `DGETTEXT -> DCGETTEXT(..., LC_MESSAGES)`.  
Dependencies/integration: Standard gettext API facade.  
Risks/study notes: Minimal.

### `sources/base-system/glibc/intl/dngettext.c`
Purpose: Wrapper for domain-scoped plural lookup in `LC_MESSAGES`.  
Important symbols/config: `DNGETTEXT -> DCNGETTEXT(..., LC_MESSAGES)`.  
Dependencies/integration: Standard plural API facade.  
Risks/study notes: Minimal.

### `sources/base-system/glibc/intl/eval-plural.h`
Purpose: Runtime evaluator for parsed plural expressions with hardening.  
Important symbols/config: `EVAL_MAXDEPTH` (default 100), `plural_eval_recurse`, status returns (`PE_STACKOVF`, `PE_INTDIV`, etc.).  
Dependencies/integration: Included by `dcigettext.c` for plural form index calculation.  
Risks/study notes: Depth cap intentionally trades completeness for safety; overflow handling partially modeled (`PE_INTOVF` enum exists but arithmetic mostly unchecked).

### `sources/base-system/glibc/intl/explodename.c`
Purpose: Splits locale name into language/territory/codeset/modifier and normalized codeset.  
Important symbols/config: `_nl_explode_name`, `_nl_find_language`, mask bits `XPG_*`.  
Dependencies/integration: Used by `finddomain` locale fallback generation.  
Risks/study notes: Destructive parsing of input buffer requires caller-owned mutable string.

### `sources/base-system/glibc/intl/finddomain.c`
Purpose: Resolves locale/domain to `loaded_l10nfile` candidates and loads catalogs as needed.  
Important symbols/config: `_nl_loaded_domains`, `_nl_find_domain`, alias expansion `_nl_expand_alias`, `_nl_make_l10nflist`, `_nl_load_domain`.  
Dependencies/integration: Bridge between locale parsing/list building and actual `.mo` loading.  
Risks/study notes: Cache list mutation under rwlock; fallback successor traversal is critical for partial locale matches.

### `sources/base-system/glibc/intl/gettext.c`
Purpose: Implements `gettext(msgid)` via default domain and `LC_MESSAGES`.  
Important symbols/config: `GETTEXT -> DCGETTEXT(NULL, msgid, LC_MESSAGES)`.  
Dependencies/integration: Public API entrypoint.  
Risks/study notes: Minimal.

### `sources/base-system/glibc/intl/gettextP.h`
Purpose: Internal header defining gettext internals, structs, prototypes, symbol remapping.  
Important symbols/config: `loaded_domain`, `converted_domain`, `binding`, `_nl_msg_cat_cntr`, `_nl_*` globals/prototypes, byte-swap helpers, libc vs standalone remaps.  
Dependencies/integration: Shared contract across almost all intl sources.  
Risks/study notes: ABI-sensitive internal/public boundary; macro indirection complexity can hide symbol collisions.

### `sources/base-system/glibc/intl/gmo.h`
Purpose: Defines GNU `.mo` binary format structures and 32-bit type selection.  
Important symbols/config: `_MAGIC`, revisions, `mo_file_header`, `string_desc`, sysdep structures, `SEGMENTS_END`.  
Dependencies/integration: Parsed by `loadmsgcat.c`, searched by `dcigettext.c`.  
Risks/study notes: Parsing code must validate offsets/lengths rigorously to avoid malformed-file hazards.

### `sources/base-system/glibc/intl/hash-string.c`
Purpose: Implements PJW-style string hash for message-id lookup.  
Important symbols/config: `__hash_string`.  
Dependencies/integration: Used in `.mo` hash-table probing and sysdep augmentation.  
Risks/study notes: Assumes `HASHWORDBITS` model from header; deterministic behavior is key for lookup correctness.

### `sources/base-system/glibc/intl/hash-string.h`
Purpose: Declares hash function and naming remaps for libc/libintl contexts.  
Important symbols/config: `HASHWORDBITS=32`, `__hash_string` remapping rules.  
Dependencies/integration: Included by lookup/load code.  
Risks/study notes: Width assumptions should stay aligned with implementation.

### `sources/base-system/glibc/intl/l10nflist.c`
Purpose: Builds fallback graph of locale/domain candidate filenames and normalizes codesets.  
Important symbols/config: `_nl_make_l10nflist`, `_nl_normalize_codeset`, argz helper fallbacks, mask popcount logic.  
Dependencies/integration: Called by `finddomain.c`; drives inheritance via `successor[]`.  
Risks/study notes: Recursive combinatorial expansion can grow quickly with multi-dir lists and many locale facets.

### `sources/base-system/glibc/intl/libintl.h`
Purpose: Public gettext API declarations/macros for glibc users.  
Important symbols/config: APIs `gettext/dgettext/dcgettext/ngettext/...`, `bind*`, `textdomain`, `__GNU_GETTEXT_SUPPORTED_REVISION`, optimize-time macro shortcuts.  
Dependencies/integration: Installed header consumed by applications.  
Risks/study notes: Macro optimization path changes call graph; ABI/API stability is strict.

### `sources/base-system/glibc/intl/loadinfo.h`
Purpose: Shared declarations for locale aliasing/exploding/l10n-file lookup layer.  
Important symbols/config: `loaded_l10nfile`, `XPG_*` bits, `PATH_SEPARATOR`, prototypes for `_nl_*` helpers.  
Dependencies/integration: Used by `explodename`, `l10nflist`, `finddomain`, `localealias`.  
Risks/study notes: `loaded_l10nfile` layout underpins caching/inheritance semantics.

### `sources/base-system/glibc/intl/loadmsgcat.c`
Purpose: Loads/parses `.mo` catalogs, including mmap/read fallback, sysdep-string expansion, plural header extraction.  
Important symbols/config: `_nl_msg_cat_cntr` definition, `_nl_load_domain`, `_nl_unload_domain`, `get_sysdep_segment_value`, revision handling, conversion-lock initialization.  
Dependencies/integration: Feeds parsed `loaded_domain` data to lookup in `dcigettext`.  
Risks/study notes: Largest parser/loader attack surface; many validation branches; mixed mmap/malloc ownership and sysdep augmentation are error-prone areas.

### `sources/base-system/glibc/intl/locale.alias`
Purpose: Static locale alias database used for backward compatibility.  
Important symbols/config: alias→canonical locale mappings (mostly ISO-8859-* era).  
Dependencies/integration: Read by `localealias.c` via LOCALE_ALIAS_PATH.  
Risks/study notes: Marked obsolete; legacy aliases may not reflect modern UTF-8 expectations.

### `sources/base-system/glibc/intl/localealias.c`
Purpose: Runtime alias expansion with on-demand alias-file loading and caching.  
Important symbols/config: `_nl_expand_alias`, alias map/string pools, `read_alias_file`, `alias_compare`, lock-protected global tables.  
Dependencies/integration: Called by `finddomain` before locale decomposition.  
Risks/study notes: Dynamic pool reallocation and pointer rebasing are delicate; input parsing intentionally permissive.

### `sources/base-system/glibc/intl/ngettext.c`
Purpose: Implements default-domain plural lookup wrapper.  
Important symbols/config: `NGETTEXT -> DCNGETTEXT(NULL,...,LC_MESSAGES)`.  
Dependencies/integration: Public API facade.  
Risks/study notes: Minimal local logic.

### `sources/base-system/glibc/intl/plural-depth.awk`
Purpose: Generates stress `.po` with deeply nested plural expression for stack-depth hardening tests.  
Important symbols/config: `DEPTH` variable, expression pattern `!(1-(...))`.  
Dependencies/integration: Used by `tst-plural-eval.sh`.  
Risks/study notes: Produces parser-valid but evaluator-hostile expression by design.

### `sources/base-system/glibc/intl/plural-exp.c`
Purpose: Extracts and parses plural-form metadata from catalog header; provides Germanic default AST.  
Important symbols/config: `GERMANIC_PLURAL`, `EXTRACT_PLURAL_EXPRESSION`, `PLURAL_PARSE`.  
Dependencies/integration: Used by loader (`loadmsgcat`) to attach plural evaluator inputs to domain.  
Risks/study notes: Header parsing is heuristic (`strstr`); falls back safely on malformed/absent metadata.

### `sources/base-system/glibc/intl/plural-exp.h`
Purpose: Declares plural AST/eval interfaces and symbol-renaming rules across glibc/libintl/gettext-tools.  
Important symbols/config: `expression_operator`, `expression`, `parse_args`, `eval_status`.  
Dependencies/integration: Used by parser (`plural.y`), loader, evaluator.  
Risks/study notes: Struct binary compatibility is intentionally isolated by symbol namespace variants.

### `sources/base-system/glibc/intl/plural.y`
Purpose: Bison grammar + lexer for plural expression language and expression tree allocation/free.  
Important symbols/config: precedence setup matching C-like operators, `new_exp_*`, `FREE_EXPRESSION`, parser purity with `parse_args`.  
Dependencies/integration: Generated into `plural.c` by Makefile; consumed by plural metadata extraction.  
Risks/study notes: No diagnostic output by design (`yyerror` no-op); malformed expressions silently fallback upstream.

### `sources/base-system/glibc/intl/po2test.awk`
Purpose: Converts `.po` entries into C macro invocations used by gettext test fixture generation.  
Important symbols/config: emits `INPUT(...)`/`OUTPUT(...)`; skips `<PRI.*>` format-marker messages.  
Dependencies/integration: Generates `msgs.h` in Makefile for `tst-gettext.c`.  
Risks/study notes: Parser is simple and assumes canonical `.po` structure.

### `sources/base-system/glibc/intl/textdomain.c`
Purpose: Implements setting/querying default text domain.  
Important symbols/config: `_nl_current_default_domain`, `_nl_default_default_domain`, `_nl_state_lock`, `_nl_msg_cat_cntr` increment on change.  
Dependencies/integration: Used by all default-domain gettext paths.  
Risks/study notes: Ownership transfer/free rules around previous domain strings are important; cache counter side effect invalidates translation cache.

### `sources/base-system/glibc/intl/translit.po`
Purpose: Test catalog with non-ASCII translations to exercise transliteration paths.  
Important symbols/config: `charset=ISO-8859-1`; entries for `test`, `onemore`.  
Dependencies/integration: Compiled and used by `tst-translit`.  
Risks/study notes: Encoded bytes appear intentionally non-UTF-8 in source view.

### `sources/base-system/glibc/intl/tst-codeset.c`
Purpose: Verifies `bind_textdomain_codeset` conversion/transliteration behavior.  
Important symbols/config: checks ISO-8859-1, UTF-8, `ASCII//TRANSLIT`, and plain `ASCII` expectations.  
Dependencies/integration: Uses generated `codeset.mo` and test support macros.  
Risks/study notes: Depends on locale/install data availability and iconv transliteration behavior.

### `sources/base-system/glibc/intl/tst-gettext-c-utf8.c`
Purpose: Regression test for bug 16621 (`C.UTF-8` should behave like C locale for translations).  
Important symbols/config: sets `LANGUAGE=de_DE.UTF-8`, `LC_ALL=C.UTF-8`, asserts untranslated `strerror(ENOENT)`.  
Dependencies/integration: Uses support framework (`xsetlocale`, checks).  
Risks/study notes: Validates special-case in `guess_category_value`.

### `sources/base-system/glibc/intl/tst-gettext.c`
Purpose: End-to-end gettext/dgettext/dcgettext behavior tests under varying env/locale/category/domain settings.  
Important symbols/config: generated `msgs[]` from `msgs.h`, extensive environment mutation, positive/negative expectation helpers.  
Dependencies/integration: Driven by `tst-gettext.sh` fixture setup; exercises core engine heavily.  
Risks/study notes: Stateful env + locale interactions are fragile; ordering of tests matters.

### `sources/base-system/glibc/intl/tst-gettext.sh`
Purpose: Prepares locale/domain fixture trees and runs `tst-gettext` with malloc tracing support.  
Important symbols/config: builds fake `existing-locale`, compiles `.mo` files, sets `LOCPATH`, `LD_PRELOAD` malloc debug.  
Dependencies/integration: Supports leak/race diagnostics (`mtrace`) for main gettext test.  
Risks/study notes: Relies on `msgfmt`, localedata artifacts, and debug malloc shared object availability.

### `sources/base-system/glibc/intl/tst-gettext2.c`
Purpose: Functional test for domain lookup across multiple locales with fallback to untranslated strings.  
Important symbols/config: string table with `N_` marker, loop over `lang1/lang2/lang3`.  
Dependencies/integration: Output compared by `tst-gettext2.sh`.  
Risks/study notes: Locale availability for synthetic names depends on script-generated locale dirs.

### `sources/base-system/glibc/intl/tst-gettext2.sh`
Purpose: Builds language-specific domain/localedata fixtures and verifies deterministic output.  
Important symbols/config: creates lang1/lang2 locale dirs, compiles `tstlang*.po`, `cmp` exact stdout.  
Dependencies/integration: Validates lookup + fallback pipeline for `tst-gettext2`.  
Risks/study notes: Strict textual comparison can fail on minor formatting differences.

### `sources/base-system/glibc/intl/tst-gettext3.c`
Purpose: Tests encoding-sensitive gettext result correctness when locale changes between ISO-8859-1 and UTF-8.  
Important symbols/config: expects `Käse` in each respective encoding.  
Dependencies/integration: Uses `codeset` domain built in test harness.  
Risks/study notes: Exercises conversion cache invalidation behavior across `setlocale` changes.

### `sources/base-system/glibc/intl/tst-gettext4-de.po`
Purpose: German catalog fixture for multithread locale-isolation test.  
Important symbols/config: ISO-8859-1 encoding, translation of `"beauty"`.  
Dependencies/integration: Compiled by `tst-gettext4.sh` into `multithread.mo`.  
Risks/study notes: Encoding-specific bytes are intentional.

### `sources/base-system/glibc/intl/tst-gettext4-fr.po`
Purpose: French catalog fixture for multithread locale-isolation test.  
Important symbols/config: ISO-8859-1 translation of `"beauty"`.  
Dependencies/integration: Companion to German fixture in `tst-gettext4`.  
Risks/study notes: Same encoding caveat as above.

### `sources/base-system/glibc/intl/tst-gettext4.c`
Purpose: Multithread test: different threads with different locales, same encoding, same domain.  
Important symbols/config: pthread synchronization via `flipflop`, `waitfor/setto`, per-thread `uselocale/newlocale`.  
Dependencies/integration: Exercises per-thread locale handling and translation cache partitioning.  
Risks/study notes: Deterministic lockstep reduces nondeterminism; checks for cross-thread locale bleed.

### `sources/base-system/glibc/intl/tst-gettext4.sh`
Purpose: Builds de/fr domain files and runs multithread test binary.  
Important symbols/config: domain layout under `domaindir/<locale>/LC_MESSAGES`.  
Dependencies/integration: Fixture runner for `tst-gettext4.c`.  
Risks/study notes: Depends on `msgfmt` and locale-specific output bytes.

### `sources/base-system/glibc/intl/tst-gettext5.c`
Purpose: Multithread test: same catalog file but different thread locales requiring different output encodings.  
Important symbols/config: thread1 ISO-8859-1 vs thread2 UTF-8 expectations for same msgid.  
Dependencies/integration: Stresses conversion cache keyed by output charset/thread locale context.  
Risks/study notes: Detects wrong cache sharing across encodings.

### `sources/base-system/glibc/intl/tst-gettext6.c`
Purpose: Stability stress test for gettext under repeated fork + multithread usage.  
Important symbols/config: 300 fork iterations, 4-thread barrier per child, Japanese locale/domain.  
Dependencies/integration: Probes concurrency/fork safety of internal gettext state.  
Risks/study notes: Good at surfacing rare races/crashes; expensive runtime.

### `sources/base-system/glibc/intl/tst-gettext6.sh`
Purpose: Prepares Japanese domain and runs stress test binary.  
Important symbols/config: compiles from `../po/ja.po`.  
Dependencies/integration: Harness for `tst-gettext6.c`.  
Risks/study notes: Failures may be intermittent due to race nature.

### `sources/base-system/glibc/intl/tst-ngettext.c`
Purpose: Verifies plural API pointer semantics and fallback behavior in C locale context.  
Important symbols/config: tests `ngettext`, `dngettext`, `dcngettext` over 0..29; expects exact original pointer identity.  
Dependencies/integration: Exercises plural branch without translation.  
Risks/study notes: Pointer-identity check is strict and catches unnecessary allocations/copies.

### `sources/base-system/glibc/intl/tst-plural-eval.c`
Purpose: Hardening regression tests for plural evaluation stack overflow and divide-by-zero cases.  
Important symbols/config: expects no crash, accepts fallback variants; uses `plural-depth` and `plural-divzero` domains.  
Dependencies/integration: Validates `eval-plural.h` safety behavior through full gettext path.  
Risks/study notes: Accepts multiple outputs intentionally; focus is crash resistance.

### `sources/base-system/glibc/intl/tst-plural-eval.sh`
Purpose: Generates malicious plural `.po` fixtures and runs hardening test.  
Important symbols/config: AWK-generated deep expression; handcrafted divide-by-zero expression at `n=1729`.  
Dependencies/integration: Feeds `tst-plural-eval.c` with stress catalogs.  
Risks/study notes: Depends on `msgfmt` permissiveness (`-c` range behavior) and correct fixture generation.

### `sources/base-system/glibc/intl/tst-translit.c`
Purpose: Validates transliteration behavior through gettext in ASCII locale output.  
Important symbols/config: expects deterministic transliterated strings for repeated calls.  
Dependencies/integration: Uses `translit` domain and translit fixture catalog.  
Risks/study notes: Conversion backends can differ; repeated-call checks also touch caching consistency.

### `sources/base-system/glibc/intl/tst-translit.sh`
Purpose: Builds translit test catalog and runs transliteration test binary.  
Important symbols/config: compiles `translit.po` to domain path and executes test.  
Dependencies/integration: Harness for `tst-translit.c`.  
Risks/study notes: Directory prep is minimal; assumes domain dir exists/created externally in broader harness.

### `sources/base-system/glibc/intl/tstcodeset.po`
Purpose: Fixture catalog for codeset conversion tests.  
Important symbols/config: header `charset=ISO-8859-1`; msgid `"cheese"`.  
Dependencies/integration: Compiled to `codeset.mo` for `tst-codeset` / related tests.  
Risks/study notes: Byte representation appears escaped/non-UTF-8 in source.

### `sources/base-system/glibc/intl/tstlang1.po`
Purpose: Language-1 translation fixture for `tst-gettext2`.  
Important symbols/config: ASCII charset; two translated msgids.  
Dependencies/integration: compiled by `tst-gettext2.sh`.  
Risks/study notes: Includes source references only for traceability.

### `sources/base-system/glibc/intl/tstlang2.po`
Purpose: Language-2 translation fixture for `tst-gettext2`.  
Important symbols/config: ASCII charset; parallel translations to `tstlang1.po`.  
Dependencies/integration: provides contrast output to validate locale/domain switching.  
Risks/study notes: Same structural assumptions as `tstlang1.po`.

