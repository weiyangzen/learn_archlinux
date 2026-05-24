# Research: sources/base-system/glibc/wctype/wchar-lookup.h

Source group: `group-003283-d2f62b57cf7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/wctype/Makefile`
- **Purpose:** Subdir build recipe for glibc `wctype` component (wide-char classification/mapping APIs).
- **Important symbols/config:** `subdir := wctype`; `headers := wctype.h bits/wctype-wchar.h`; `routines := ...` includes base and `_l` locale variants; `tests := test_wctype test_wcfuncs bug-wctypeh`.
- **Dependencies:** Includes top-level build logic via `../Makeconfig` and `../Rules`.
- **Integration role:** Registers what gets compiled/exported/tested for this sublibrary within libc build.
- **Risks/study notes:** Missing a routine/test name here silently drops it from build/test coverage.

### `sources/base-system/glibc/wctype/Versions`
- **Purpose:** ELF symbol version script entries for this area of libc ABI.
- **Important symbols/config:** `GLIBC_2.0` exports core `isw*`, `wctype`, `wctrans`, `tow*`, `wcwidth`, internal `__iswctype`; `GLIBC_2.1` adds `__towctrans`, `iswblank`.
- **Dependencies:** glibc linker versioning machinery.
- **Integration role:** Locks ABI compatibility and symbol availability by glibc release version.
- **Risks/study notes:** Version node mistakes are ABI breaks; internal helper exports (`__*`) show inline/macro linkage constraints.

### `sources/base-system/glibc/wctype/bug-wctypeh.c`
- **Purpose:** Regression compile test for `<wctype.h>` coexistence with `<wchar.h>`/`<stddef.h>`.
- **Important symbols/config:** Global `ptrdiff_t i;` plus trivial `main`.
- **Dependencies:** Header declarations/types only.
- **Integration role:** Catches header/type namespace or include-order breakage.
- **Risks/study notes:** No runtime assertions; only guards compilation/link sanity.

### `sources/base-system/glibc/wctype/iswctype.c`
- **Purpose:** Implements `__iswctype` / public `iswctype`.
- **Important symbols/config:** Null descriptor guard (`desc == 0 -> 0`); core lookup `wctype_table_lookup((const char*)desc, wc)`; `libc_hidden_def`, `weak_alias`.
- **Dependencies:** `<ctype.h>`, `<wctype.h>`, `wchar-lookup.h`.
- **Integration role:** Generic property test path for descriptors returned by `wctype`.
- **Risks/study notes:** Descriptor is treated as table pointer; correctness depends on locale data integrity.

### `sources/base-system/glibc/wctype/iswctype_l.c`
- **Purpose:** Locale-parameterized `__iswctype_l` / `iswctype_l`.
- **Important symbols/config:** `USE_IN_EXTENDED_LOCALE_MODEL`; same null-descriptor behavior as non-`_l`.
- **Dependencies:** same lookup header plus locale model build path.
- **Integration role:** POSIX locale-explicit API surface.
- **Risks/study notes:** `locale` arg is unused in body here; descriptor already encodes needed table.

### `sources/base-system/glibc/wctype/test_wcfuncs.c`
- **Purpose:** Runtime test for `iswlower/iswupper` and `towlower/towupper` consistency.
- **Important symbols/config:** Iterates ASCII `0..127`; checks involution-like expectations; explicit `L'A'`/`L'a'` cases.
- **Dependencies:** `<wctype.h>`, stdio/stdlib for reporting.
- **Integration role:** Validates basic case mapping behavior of core wcfunc implementations.
- **Risks/study notes:** Mostly ASCII-focused; not deep Unicode/locale edge coverage.

### `sources/base-system/glibc/wctype/test_wctype.c`
- **Purpose:** Compares narrow `ctype` predicates with wide `wctype` mechanisms for byte-range chars.
- **Important symbols/config:** Obtains descriptors via `wctype("alnum")...`; macro `TEST(test)` cross-checks `is*`, `isw*`, `iswctype`.
- **Dependencies:** `<ctype.h>`, `<wctype.h>`.
- **Integration role:** Ensures descriptor-based and direct predicate APIs agree for `0..255`.
- **Risks/study notes:** Behavior outside 8-bit range/locales not exercised.

### `sources/base-system/glibc/wctype/towctrans.c`
- **Purpose:** Implements `__towctrans` / `towctrans` mapping by descriptor.
- **Important symbols/config:** Invalid descriptor returns input unchanged; `wctrans_table_lookup`.
- **Dependencies:** `<wctype.h>`, `wchar-lookup.h`.
- **Integration role:** Generic transform backend used with `wctrans` descriptors.
- **Risks/study notes:** Pointer-like descriptor contract is critical; bad descriptor would be unsafe.

### `sources/base-system/glibc/wctype/towctrans_l.c`
- **Purpose:** Locale-parameterized transform `__towctrans_l` / `towctrans_l`.
- **Important symbols/config:** `USE_IN_EXTENDED_LOCALE_MODEL`; same invalid-descriptor pass-through.
- **Dependencies:** same as non-`_l`.
- **Integration role:** POSIX `_l` transform entrypoint.
- **Risks/study notes:** Locale arg also unused in function body; descriptor carries table location.

### `sources/base-system/glibc/wctype/wcfuncs.c`
- **Purpose:** Real function implementations for `isw*`, `towlower`, `towupper` (not only macros/inlines).
- **Important symbols/config:** `func(name,type)` macro generates classifiers; ASCII fast path via `isascii` + narrow `is*`; locale table offsets `_NL_CTYPE_CLASS_OFFSET` / `_NL_CTYPE_MAP_OFFSET`; `__TOW_tolower`, `__TOW_toupper`; hidden/weak alias annotations.
- **Dependencies:** locale internals `<locale/localeinfo.h>` and `wchar-lookup.h`.
- **Integration role:** Primary runtime implementation path for wide classification/case mapping in current locale.
- **Risks/study notes:** Relies on glibc internal locale table layout; direct use of locale internals is tightly coupled.

### `sources/base-system/glibc/wctype/wcfuncs_l.c`
- **Purpose:** Explicit-locale variants `isw*_l`, `towlower_l`, `towupper_l`.
- **Important symbols/config:** Macro-generated `__isw..._l`; ASCII path delegates to locale-aware narrow `is*`; table fetch through `locale->__locales[LC_CTYPE]->values[...]`; `libc_hidden_def` + `weak_alias`.
- **Dependencies:** `<locale.h>`, `<locale/localeinfo.h>`, `wchar-lookup.h`.
- **Integration role:** Implements POSIX 2008 `_l` APIs without global locale dependence.
- **Risks/study notes:** Uses internal `locale_t` representation directly; ABI-internal, fragile outside glibc.

### `sources/base-system/glibc/wctype/wchar-lookup.h`
- **Purpose:** Shared inline lookup engine for compressed Unicode property/mapping tables.
- **Important symbols/config:** `wctype_table_lookup` (bitset -> bool), `wcwidth_table_lookup` (byte -> width), `wctrans_table_lookup` (delta map -> mapped codepoint); 3-level indirection table format with shifts/masks/bounds.
- **Dependencies:** `<stdint.h>`, callers provide table blobs.
- **Integration role:** Core performance-critical primitive reused across `wctype`, `wctrans`, `wcwidth`-related code.
- **Risks/study notes:** Table format must match generator exactly; malformed offsets can misindex memory.

### `sources/base-system/glibc/wctype/wctrans.c`
- **Purpose:** Implements `__wctrans` / `wctrans` descriptor lookup by mapping name.
- **Important symbols/config:** Scans NUL-separated `_NL_CTYPE_MAP_NAMES`; computes index from `_NL_CTYPE_MAP_OFFSET + cnt`; returns descriptor pointer or `NULL`.
- **Dependencies:** locale internals (`../locale/localeinfo.h`), string ops.
- **Integration role:** Name-to-transform descriptor resolver for later `towctrans`.
- **Risks/study notes:** Linear search over names; acceptable due to tiny mapping set.

### `sources/base-system/glibc/wctype/wctrans_l.c`
- **Purpose:** Locale-explicit `__wctrans_l` / `wctrans_l`.
- **Important symbols/config:** Same algorithm as non-`_l`, but pulls names/offsets from provided `locale`.
- **Dependencies:** `<locale.h>`, locale internals.
- **Integration role:** Enables mapping descriptor resolution against arbitrary locale object.
- **Risks/study notes:** Depends on internal locale value indexing macros and structure fields.

### `sources/base-system/glibc/wctype/wctype.c`
- **Purpose:** Implements `__wctype` / `wctype` class descriptor lookup by property name.
- **Important symbols/config:** Scans NUL-separated `_NL_CTYPE_CLASS_NAMES`; exact-length + `memcmp` match; offset base `_NL_CTYPE_CLASS_OFFSET`; returns `0` if unknown.
- **Dependencies:** locale internals, string funcs.
- **Integration role:** Name-to-class descriptor resolver used by `iswctype`.
- **Risks/study notes:** `#include <endian.h>` appears unused in this snippet; search is linear.

### `sources/base-system/glibc/wctype/wctype.h`
- **Purpose:** Public API declarations for wide-char classification and transform facilities.
- **Important symbols/config:** Defines `WEOF`; imports `<bits/wctype-wchar.h>`; typedef `wctrans_t`; declares `wctrans/towctrans`; under `__USE_XOPEN2K8` declares `_l` variants and `locale_t`-based interfaces.
- **Dependencies:** glibc feature gating (`<features.h>`), internal bits headers/types.
- **Integration role:** Contract boundary for libc users; ties standards (C99/POSIX) to glibc symbols.
- **Risks/study notes:** API visibility depends on feature-test macros; comments include minor typos but not semantic impact.

### `sources/base-system/glibc/wctype/wctype_l.c`
- **Purpose:** Locale-explicit `__wctype_l` / `wctype_l`.
- **Important symbols/config:** Same matching loop as `wctype.c`; reads class names/offset from `locale->__locales[LC_CTYPE]`.
- **Dependencies:** `<locale.h>`, `<locale/localeinfo.h>`, string funcs.
- **Integration role:** Resolves class descriptors for explicit locale objects.
- **Risks/study notes:** Same linear lookup and internal-structure coupling as other `_l` implementations.

