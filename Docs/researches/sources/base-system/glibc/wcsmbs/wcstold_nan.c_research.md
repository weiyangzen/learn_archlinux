# Research: sources/base-system/glibc/wcsmbs/wcstold_nan.c

Source group: `group-003280-ce169fa6de72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `wcsmbsload.c`
- **Purpose:** Builds and manages LC_CTYPE conversion pipelines between locale multibyte encoding and glibc `INTERNAL` wide representation.
- **Important symbols/config:** `to_wc`/`to_mb` default ASCII fallback steps; `__wcsmbs_gconv_fcts_c`; `__wcsmbs_getfct`; `__wcsmbs_load_conv`; `__wcsmbs_clone_conv`; `__wcsmbs_named_conv`; `_nl_cleanup_ctype`; `__libc_setlocale_lock`.
- **Dependencies/integration:** Uses gconv internals (`__gconv_find_transform`, `__gconv_close_transform`), locale data (`_NL_*`, `CODESET`), and lock primitives to lazily initialize per-locale converters.
- **Risks/study notes:** Hard-rejects multi-step transforms (`nsteps > 1`), so behavior depends on availability of direct `INTERNAL` converters; fallback to C locale converters if load fails; counter overflow is fatal.

### `wcsmbsload.h`
- **Purpose:** Internal interface for wide/multibyte converter lifecycle and lookup.
- **Important symbols/config:** `struct gconv_fcts` (`towc`/`tomb` + step counts), declarations for load/clone/named-conv/cleanup, inline `get_gconv_fcts`.
- **Dependencies/integration:** Pulls `localeinfo` and `iconv/gconv_int.h`; `get_gconv_fcts` triggers lazy `__wcsmbs_load_conv`.
- **Risks/study notes:** Callers assume valid `data->private` and that lazy init is safe under locale locking discipline.

### `wcsncase.c`
- **Purpose:** Implements case-insensitive compare of two wide strings up to `n` chars.
- **Important symbols/config:** `__wcsncasecmp`; `TOLOWER` macro switches between `towlower` and `__towlower_l` under `USE_IN_EXTENDED_LOCALE_MODEL`; `weak_alias` to `wcsncasecmp`.
- **Dependencies/integration:** Depends on `<wctype.h>` case mapping; shared source reused for locale-specific variant.
- **Risks/study notes:** Returns arithmetic difference of lowered `wint_t`; locale behavior is delegated to mapping function, not custom collation.

### `wcsncase_l.c`
- **Purpose:** Locale-explicit variant `wcsncasecmp_l`.
- **Important symbols/config:** Sets `USE_IN_EXTENDED_LOCALE_MODEL=1`, includes `wcsncase.c`, exports `__wcsncasecmp_l`/`wcsncasecmp_l`.
- **Dependencies/integration:** Build-time source reuse pattern via macro inclusion.
- **Risks/study notes:** Tight coupling to macro contracts in `wcsncase.c`; changes there affect both APIs.

### `wcsncat.c`
- **Purpose:** Appends up to `n` wide chars from `src` to end of `dest` and null-terminates.
- **Important symbols/config:** `WCSNCAT` macro override hook; uses `__wcslen`, `__wcsnlen`, `__wmemcpy`.
- **Dependencies/integration:** Core wide-string primitive used by libc/public `wcsncat`.
- **Risks/study notes:** No bounds checking on destination capacity (standard C behavior).

### `wcsncmp.c`
- **Purpose:** Lexicographic compare of wide strings up to `n`.
- **Important symbols/config:** `WCSNCMP` override; manual 4-way unrolling for throughput.
- **Dependencies/integration:** Standalone primitive for `wcsncmp`-style APIs.
- **Risks/study notes:** Returns normalized `-1/0/1` rather than raw subtraction; assumes valid readable buffers for `n` chars.

### `wcsncpy.c`
- **Purpose:** Copies up to `n` wide chars and zero-fills remainder if source shorter.
- **Important symbols/config:** `__wcsncpy`, optional `WCSNCPY` rename, `weak_alias` to `wcsncpy`.
- **Dependencies/integration:** Uses `__wcsnlen`, `__wmemset`, `__wmemcpy`.
- **Risks/study notes:** Standard `wcsncpy` semantics (possible non-termination when source length `>= n`).

### `wcsnlen.c`
- **Purpose:** Computes bounded wide-string length.
- **Important symbols/config:** `__wcsnlen` with `weak_alias` to `wcsnlen`; optional `WCSNLEN` rename.
- **Dependencies/integration:** Uses `__wmemchr` to locate `L'\0'` within `maxlen`.
- **Risks/study notes:** Relies on correctness/performance of `wmemchr` implementation.

### `wcsnrtombs.c`
- **Purpose:** Converts at most `nwc` wide chars to multibyte, preserving conversion state.
- **Important symbols/config:** `__wcsnrtombs`; static fallback `mbstate_t state`; gconv call path via `get_gconv_fcts()->tomb`; `EILSEQ` error mapping.
- **Dependencies/integration:** Critical for stdio/non-null-terminated buffer handling; uses internal gconv ABI and pointer demangling.
- **Risks/study notes:** Conversion assumes gconv contracts and NUL-handling conventions; returns `(size_t)-1` with `errno=EILSEQ` for illegal/incomplete sequences.

### `wcspbrk.c`
- **Purpose:** Finds first char in `wcs` belonging to `accept`.
- **Important symbols/config:** Linear scan with `wcschr`; `libc_hidden_def`.
- **Dependencies/integration:** Used by tokenization and parsing helpers.
- **Risks/study notes:** O(|wcs|*|accept|) worst-case.

### `wcsrchr.c`
- **Purpose:** Finds last occurrence of `wc` in `wcs`.
- **Important symbols/config:** Macro-based iteration/unrolling via `loop_unroll.h`, `UNROLL_REPEAT`.
- **Dependencies/integration:** Low-level wide-string search primitive.
- **Risks/study notes:** Macro-heavy control flow can obscure readability; relies on unroll macro correctness.

### `wcsrtombs.c`
- **Purpose:** Converts NUL-terminated wide string to multibyte with restartable state.
- **Important symbols/config:** `__wcsrtombs`; static internal `mbstate_t`; gconv `tomb` step invocation; `weak_alias`.
- **Dependencies/integration:** Main LC_CTYPE-aware bridge for wide-to-multibyte conversion in libc.
- **Risks/study notes:** Same error model as `wcsnrtombs`; `dst==NULL` path computes required byte length via repeated fixed-size buffer conversions.

### `wcsspn.c`
- **Purpose:** Length of initial `wcs` segment containing only chars from `accept`.
- **Important symbols/config:** Nested linear loops; `libc_hidden_def`.
- **Dependencies/integration:** Used by `wcstok` and user-facing parsing patterns.
- **Risks/study notes:** O(|prefix|*|accept|); no precomputed lookup table.

### `wcsstr.c`
- **Purpose:** Substring search for wide strings.
- **Important symbols/config:** Uses `wcs-two-way.h` algorithm; `AVAILABLE` macro for bounded lazy haystack extension; weak alias `wcswcs`.
- **Dependencies/integration:** Reuses generic two-way matcher tuned for wide chars.
- **Risks/study notes:** Performance-sensitive; correctness depends on macro protocol expected by included algorithm header.

### `wcstod.c`
- **Purpose:** Wide-char `double` parser entrypoint.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes shared `stdlib/strtod.c`.
- **Dependencies/integration:** Thin wrapper around generic numeric parser.
- **Risks/study notes:** Behavior entirely inherited from shared parser implementation.

### `wcstod_l.c`
- **Purpose:** Locale-explicit wide-char `double` parser.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `stdlib/strtod_l.c`.
- **Dependencies/integration:** Shared parser template specialization.
- **Risks/study notes:** Locale semantics controlled by included core parser.

### `wcstod_nan.c`
- **Purpose:** Parses NaN payload for wide-char `double` conversions.
- **Important symbols/config:** `STRTOD_NAN __wcstod_nan`; includes `strtod_nan_main.c` with `math-type-macros-double.h`.
- **Dependencies/integration:** Plugged into wide `strtod` family for `nan(...)` forms.
- **Risks/study notes:** Macro-template driven; precision/encoding details come from shared NaN parser.

### `wcstof.c`
- **Purpose:** Wide-char `float` parser entrypoint.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `stdlib/strtof.c`.
- **Dependencies/integration:** Shared `strtof` logic specialization.
- **Risks/study notes:** Wrapper-only file.

### `wcstof_l.c`
- **Purpose:** Locale-explicit wide-char `float` parser.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `stdlib/strtof_l.c`.
- **Dependencies/integration:** Shared locale-aware parser core.
- **Risks/study notes:** Macro/include coupling with common parser sources.

### `wcstof_nan.c`
- **Purpose:** Parses NaN payload for wide-char `float`.
- **Important symbols/config:** `STRTOD_NAN __wcstof_nan`; `math-type-macros-float.h`.
- **Dependencies/integration:** Completes `wcstof` handling of NaN payload syntax.
- **Risks/study notes:** Template file; behavior tied to shared `strtod_nan_main.c`.

### `wcstok.c`
- **Purpose:** Reentrant wide-string tokenizer using caller-provided `save_ptr`.
- **Important symbols/config:** `wcstok`; uses `wcsspn` and `wcspbrk`; sets `EINVAL` when called with `wcs==NULL` and invalid state.
- **Dependencies/integration:** Standard libc tokenization API for wide strings.
- **Risks/study notes:** Destructively writes NUL terminators into input buffer.

### `wcstol.c`
- **Purpose:** Wide-char signed long parser wrapper.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `stdlib/strtol.c`.
- **Dependencies/integration:** Base for multiple derived wrappers (`wcstoll`, `wcstoul`, etc.).
- **Risks/study notes:** Semantics inherited from generic integer parser template.

### `wcstol_l.c`
- **Purpose:** Locale-explicit wide-char signed long parser.
- **Important symbols/config:** Forces `__GLIBC_USE_C23_STRTOL 0`; `USE_WIDE_CHAR=1`; includes `stdlib/strtol_l.c`.
- **Dependencies/integration:** Controls C23 parsing feature toggles for this build path.
- **Risks/study notes:** Macro feature gating is subtle; impacts accepted syntax/edge behavior.

### `wcstold.c`
- **Purpose:** Wide-char `long double` parser entrypoint.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `stdlib/strtold.c`.
- **Dependencies/integration:** Shared parser specialization.
- **Risks/study notes:** Wrapper-only.

### `wcstold_l.c`
- **Purpose:** Locale-explicit wide-char `long double` parser.
- **Important symbols/config:** `USE_WIDE_CHAR=1`; includes `strtold_l.c`.
- **Dependencies/integration:** Locale-aware wide parser instantiation.
- **Risks/study notes:** Uses local include form; build/include path assumptions matter.

### `wcstold_nan.c`
- **Purpose:** Wide-char NaN payload parser for `long double`.
- **Important symbols/config:** Guarded by `#ifndef __NO_LONG_DOUBLE_MATH`; `STRTOD_NAN __wcstold_nan`.
- **Dependencies/integration:** Only compiled when `long double` math differs/exists.
- **Risks/study notes:** Conditional compilation means platform-dependent symbol presence.

### `wcstoll.c`
- **Purpose:** Wide-char signed `long long` parser wrapper.
- **Important symbols/config:** `QUAD=1`; includes `wcstol.c`; aliases to `wcstoq`, `wcstoimax`, and C23 variants.
- **Dependencies/integration:** Reuses `wcstol` template path for 64-bit type.
- **Risks/study notes:** Alias set affects ABI/API compatibility for legacy and intmax names.

### `wcstoll_l.c`
- **Purpose:** Locale-explicit wide-char signed `long long` parser.
- **Important symbols/config:** `QUAD=1`; C23 feature macro forced off; includes `wcstol_l.c`.
- **Dependencies/integration:** Layered template reuse (`wcstol_l` core).
- **Risks/study notes:** Macro stacking can be fragile if upstream template expectations change.

### `wcstoul.c`
- **Purpose:** Wide-char unsigned long parser wrapper.
- **Important symbols/config:** `UNSIGNED=1`; includes `wcstol.c`.
- **Dependencies/integration:** Shares signed parser template with unsigned mode.
- **Risks/study notes:** Behavior differences encoded by macros, not separate logic file.

### `wcstoul_l.c`
- **Purpose:** Locale-explicit wide-char unsigned long parser.
- **Important symbols/config:** `UNSIGNED=1`; C23 toggle forced off; includes `wcstol_l.c`.
- **Dependencies/integration:** Unsigned variant over locale-aware parser template.
- **Risks/study notes:** Same macro-feature coupling risks as other `_l` integer wrappers.

### `wcstoull.c`
- **Purpose:** Wide-char unsigned `long long` parser wrapper.
- **Important symbols/config:** `QUAD=1`; includes `wcstoul.c`; aliases to `wcstouq`, `wcstoumax`, C23 intmax variant.
- **Dependencies/integration:** Completes unsigned 64-bit and intmax wide parsing API family.
- **Risks/study notes:** ABI alias web must stay consistent with libc symbol/version policy.

### `wcstoull_l.c`
- **Purpose:** Locale-explicit wide-char unsigned `long long` parser.
- **Important symbols/config:** `UNSIGNED=1`; includes `wcstoll_l.c`; C23 toggle off.
- **Dependencies/integration:** Composes unsigned mode over QUAD locale parser path.
- **Risks/study notes:** Indirect include chain increases maintenance complexity.

### `wcswidth.c`
- **Purpose:** Computes display column width of first `n` wide chars in a string.
- **Important symbols/config:** Iterative sum using `internal_wcwidth`; returns `-1` if any char non-printable.
- **Dependencies/integration:** Depends on width tables via `wcwidth.h`.
- **Risks/study notes:** Width semantics are locale/table dependent; no grapheme-cluster logic.

### `wcsxfrm.c`
- **Purpose:** Wide-string collation transform for current locale.
- **Important symbols/config:** Macro specialization (`STRING_TYPE`, `STRXFRM`, `STRXFRM_L`) then includes generic `strxfrm.c`.
- **Dependencies/integration:** Bridges wide strings into locale collation machinery (`coll-lookup.h`).
- **Risks/study notes:** Template inclusion means behavior mostly external to this file.

### `wcsxfrm_l.c`
- **Purpose:** Locale-explicit wide collation transform.
- **Important symbols/config:** Defines wide-specific macros (`USTRING_TYPE`, `WEIGHT_H`, `SUFFIX WC`, `WIDE_CHAR_VERSION`) and includes `strxfrm_l.c`; alias `wcsxfrm_l`.
- **Dependencies/integration:** Parameterizes generic collation transform with wide-char weight tables.
- **Risks/study notes:** Many compile-time knobs; easy to break if generic template contract changes.

### `wctob.c`
- **Purpose:** Converts a single wide char to single-byte char in current locale when representable.
- **Important symbols/config:** Fast-path ASCII (`0x00..0x7f`), otherwise one-char gconv via `fcts->tomb`; returns `EOF` on failure.
- **Dependencies/integration:** Uses locale conversion pipeline from `wcsmbsload`; internal gconv + pointer guard.
- **Risks/study notes:** Assumes ASCII-compatible encodings and ISO 10646 internal wide representation (called out in comment).

### `wcwidth.c`
- **Purpose:** Returns terminal column width of one wide character.
- **Important symbols/config:** Thin wrapper around `internal_wcwidth`.
- **Dependencies/integration:** Shares width table logic with `wcswidth`.
- **Risks/study notes:** Width output depends on locale width tables, not Unicode grapheme behavior alone.

### `wcwidth.h`
- **Purpose:** Internal width lookup helper for `wcwidth`/`wcswidth`.
- **Important symbols/config:** `internal_wcwidth`; table lookup via `wcwidth_table_lookup(_NL_CURRENT(..._NL_CTYPE_WIDTH), wc)`; maps `0xff` sentinel to `-1`.
- **Dependencies/integration:** Depends on locale data and wchar lookup internals.
- **Risks/study notes:** Correctness tied to generated width tables and locale selection state.

### `wmemchr.c`
- **Purpose:** Finds first occurrence of wide char in first `n` elements of memory block.
- **Important symbols/config:** `__wmemchr`; loop unrolled by 4; hidden/weak aliases.
- **Dependencies/integration:** Used by bounded string helpers like `__wcsnlen`.
- **Risks/study notes:** Straightforward, no overlap/alias concerns beyond caller validity.

### `wmemcmp.c`
- **Purpose:** Compares two wide-memory blocks lexicographically for `n` elements.
- **Important symbols/config:** `__wmemcmp`; unrolled comparisons; returns `-1/0/1`.
- **Dependencies/integration:** Used by string search/compare routines (`wcsstr` fast path etc.).
- **Risks/study notes:** Signed ordering based on `wchar_t` comparisons; intentionally normalized return.

### `wmemcpy.c`
- **Purpose:** Copies `n` wide elements (no overlap handling).
- **Important symbols/config:** `__wmemcpy` delegates to `memcpy` with `n * sizeof(wchar_t)` bytes; weak alias `wmemcpy`.
- **Dependencies/integration:** Core primitive reused by many wide APIs.
- **Risks/study notes:** Undefined behavior on overlap, by design.

### `wmemmove.c`
- **Purpose:** Overlap-safe copy of `n` wide elements.
- **Important symbols/config:** `__wmemmove` delegates to byte `memmove`.
- **Dependencies/integration:** Wide equivalent of `memmove`.
- **Risks/study notes:** Minimal wrapper; correctness inherited from `memmove`.

### `wmempcpy.c`
- **Purpose:** Copies `n` wide elements and returns pointer to end of destination copy.
- **Important symbols/config:** `__wmempcpy` delegates to `__mempcpy` with wide-byte scaling.
- **Dependencies/integration:** Utility primitive for builder-style copy chains.
- **Risks/study notes:** Like `wmemcpy`, overlap is not safe.

### `wmemset.c`
- **Purpose:** Fills `n` wide elements with value `c`.
- **Important symbols/config:** `__wmemset`; manual unrolled writes; hidden/weak aliases.
- **Dependencies/integration:** Used by wide copy/string functions (`wcsncpy` padding).
- **Risks/study notes:** Simple scalar implementation; performance portability may rely on compiler/vectorization.

