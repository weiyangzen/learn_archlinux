# Research: sources/base-system/glibc/ctype/tst-ctype-tls-dlopen-static.c

Source group: `group-002269-16f66e7a90bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/ctype/Makefile`
- **Purpose:** Builds the `ctype` subdir of glibc, including exported routines, auxiliary objects, and TLS/namespace regression tests.
- **Important symbols/config:** `routines` (`ctype`, `ctype-c99`, `ctype-c99_l`, `ctype-extn`, `ctype_l`, `isctype`), `aux := ctype-info`, `tests`, `tests-static`, `modules-names`.
- **Dependencies:** Pulls in top-level build rules via `../Makeconfig` and `../Rules`; test link deps on `$(shared-thread-library)` / `$(static-thread-library)`.
- **Integration role:** Wires special test artifacts (`tst-ctype-tls-mod.so`) and runtime env (`LD_LIBRARY_PATH`) for namespace/TLS ctype behavior checks.
- **Risks:** Test correctness depends on precise loader/library-path setup; missing `.so` dependency wiring can hide TLS init regressions.

### `sources/base-system/glibc/ctype/Versions`
- **Purpose:** Declares symbol versioning for libc ctype exports.
- **Important symbols/config:** Public ABI groups `GLIBC_2.0`, `GLIBC_2.2`, `GLIBC_2.3`; private init entry `__ctype_init` in `GLIBC_PRIVATE`.
- **Dependencies:** Consumed by linker/version-script machinery in glibc build.
- **Integration role:** Preserves backward ABI for legacy globals (`__ctype_b`, `__ctype_tolower`, etc.) while exposing newer accessor/function symbols.
- **Risks:** Wrong version assignment causes ABI breaks or symbol resolution mismatches across old/new binaries.

### `sources/base-system/glibc/ctype/ctype-c99.c`
- **Purpose:** Real function implementation of C99 `isblank`.
- **Important symbols/config:** `#define __NO_CTYPE` to avoid macro substitution; `isblank(int)` delegates to `__isctype(c, _ISblank)`.
- **Dependencies:** `<ctype.h>` internal macros/bitmasks and `__isctype`.
- **Integration role:** Ensures callable symbol exists even when macros are disabled or function pointers are needed.
- **Risks:** Classification correctness relies on active locale table behind `__isctype`.

### `sources/base-system/glibc/ctype/ctype-c99_l.c`
- **Purpose:** Locale-explicit C99 `isblank_l` implementation.
- **Important symbols/config:** `__isblank_l(int, locale_t)` uses `__isctype_l`; `weak_alias(__isblank_l, isblank_l)`.
- **Dependencies:** Locale handle structure contracts from `<ctype.h>`/locale internals.
- **Integration role:** Provides both internal-prefixed and public locale-aware entry points.
- **Risks:** Depends on valid `locale_t` internals (`__ctype_b` table layout).

### `sources/base-system/glibc/ctype/ctype-extn.c`
- **Purpose:** Implements non-ANSI/XSI ctype extensions (`_tolower`, `_toupper`, `toascii`, `isascii`).
- **Important symbols/config:** Locale table macros via `_NL_CURRENT(..._TOLOWER/_TOUPPER)+128`; weak aliases for `__toascii_l` / `__isascii_l`.
- **Dependencies:** Localeinfo/NL item infrastructure and `<ctype.h>` helper macros (`__toascii`, `__isascii`).
- **Integration role:** Keeps historical APIs available with function symbols, complementing macro forms in header.
- **Risks:** `_tolower/_toupper` do not perform bounds checks; callers with out-of-range values can index invalid table entries.

### `sources/base-system/glibc/ctype/ctype-info.c`
- **Purpose:** Defines ctype accessor backing storage/init and legacy compatibility globals.
- **Important symbols/config:** TLS vars `__libc_tsd_CTYPE_B/TOLOWER/TOUPPER`; `__ctype_init`; GLIBC_2.0/2.2 compat globals (`__ctype_b`, `__ctype32_*`); `compat_symbol`.
- **Dependencies:** `<locale/localeinfo.h>`, `_NL_CURRENT`, C-locale fallback objects (`_nl_C_LC_CTYPE_*`), `shlib-compat.h`.
- **Integration role:** Core bridge between runtime locale state, per-thread ctype tables, and stable legacy ABI.
- **Risks:** TLS init ordering/namespace behavior is subtle; file explicitly addresses secondary-namespace fallback, so regressions here can break `dlmopen` threads.

### `sources/base-system/glibc/ctype/ctype.c`
- **Purpose:** Real function definitions for classic `is*`, plus `tolower`/`toupper`.
- **Important symbols/config:** Macro-generated `isalnum`…`isxdigit`; table lookups from `_NL_CURRENT`; bounds check `c >= -128 && c < 256`; `libc_hidden_def` for case converters.
- **Dependencies:** `<ctype.h>` internals and locale NL tables.
- **Integration role:** Provides ABI function bodies behind macro APIs and optimized inline paths.
- **Risks:** Range guard exists for `tolower`/`toupper` but not for all classification macro expansion contexts elsewhere.

### `sources/base-system/glibc/ctype/ctype.h`
- **Purpose:** Public/internal ctype API surface with optimized macros/inlines and locale variants.
- **Important symbols/config:** `_ISbit` endian-aware bit encoding; classification enum (`_ISupper`…`_ISalnum`); accessor declarations `__ctype_*_loc`; macro/function dual model (`__NO_CTYPE`, `__USE_EXTERN_INLINES`, `__OPTIMIZE__`); `__tobody` optimization helper; POSIX locale-specific APIs/macros.
- **Dependencies:** `features.h`, endian/type headers, locale_t definitions, compiler builtins.
- **Integration role:** Central contract for libc users and libc internals, balancing standards conformance, ABI compatibility, and performance.
- **Risks:** Heavy feature-macro branching can change semantics subtly; unsafe inputs to internal macros like `_tolower`/`_toupper` remain caller-sensitive.

### `sources/base-system/glibc/ctype/ctype_l.c`
- **Purpose:** Real function implementations for locale-specific `is*` and case mapping.
- **Important symbols/config:** Macro-generated `__is*` functions with weak aliases to public `*l`; direct table reads in `(__tolower_l)` / `(__toupper_l)`.
- **Dependencies:** `locale_t` internal fields `__ctype_b`, `__ctype_tolower`, `__ctype_toupper`.
- **Integration role:** Function-symbol fallback for macro locale APIs, usable via pointers/DSO boundaries.
- **Risks:** `__tolower_l`/`__toupper_l` perform unchecked indexing; correctness depends on caller-provided `c` domain and valid locale object.

### `sources/base-system/glibc/ctype/isctype.c`
- **Purpose:** Out-of-line implementation of GNU `isctype`.
- **Important symbols/config:** `#undef __isctype`; `__isctype(int ch, int mask)` checks `_NL_CTYPE_CLASS` table at offset `+128`; weak alias to `isctype`.
- **Dependencies:** Locale NL table lookup via `_NL_CURRENT`.
- **Integration role:** Supports GNU extension and provides a real symbol where macro/inlines are not applicable.
- **Risks:** No explicit bounds check on `ch` before indexing.

### `sources/base-system/glibc/ctype/test_ctype.c`
- **Purpose:** Exhaustive functional test over `UCHAR_MAX` plus `EOF` for classification and conversion APIs.
- **Important symbols/config:** Baseline macros `ISLOWER`/`TOUPPER`; `TRYEM` macro checks many predicates including `isblank`; verifies `tolower(EOF)==EOF` and `toupper(EOF)==EOF`.
- **Dependencies:** Standard libc headers/functions only.
- **Integration role:** Regression guard for visible behavior of ctype operations in default execution path.
- **Risks:** Primarily ASCII-oriented oracle (`ISLOWER`/`TOUPPER`) and char-loop test; does not deeply exercise non-C locales.

### `sources/base-system/glibc/ctype/tst-ctype-tls-dlmopen.c`
- **Purpose:** Instantiates TLS/namespace ctype test in `dlmopen` mode.
- **Important symbols/config:** `DO_STATIC_TEST 0`, includes shared skeleton.
- **Dependencies:** `tst-ctype-tls-skeleton.c`.
- **Integration role:** Ensures secondary-link-map behavior is explicitly covered.
- **Risks:** Thin wrapper; failures map to skeleton/loader behavior, not local logic.

### `sources/base-system/glibc/ctype/tst-ctype-tls-dlopen-static.c`
- **Purpose:** Instantiates TLS ctype test in static-test (`dlopen`) mode.
- **Important symbols/config:** `DO_STATIC_TEST 1`, includes same skeleton.
- **Dependencies:** `tst-ctype-tls-skeleton.c`.
- **Integration role:** Complements `dlmopen` coverage with static-thread-library-linked path.
- **Risks:** Runtime environment sensitivity (library path/static deps), as reflected in Makefile env overrides.

### `sources/base-system/glibc/ctype/tst-ctype-tls-mod.c`
- **Purpose:** Test module exporting wrappers around ctype macros/functions.
- **Important symbols/config:** `my_isalpha`, `my_toupper`, `my_tolower`.
- **Dependencies:** `<ctype.h>` macro/function behavior inside a loaded module/namespace.
- **Integration role:** Probe target loaded by skeleton test to validate ctype state in secondary namespace.
- **Risks:** Minimal itself; acts as canary for hidden TLS/locale initialization issues.

### `sources/base-system/glibc/ctype/tst-ctype-tls-skeleton.c`
- **Purpose:** Shared harness validating ctype correctness from dynamically loaded module, including thread execution.
- **Important symbols/config:** `DO_STATIC_TEST` switch (`xdlopen` vs `xdlmopen`), symbol lookups via `xdlsym`, `checks` run in main and spawned thread.
- **Dependencies:** glibc support test framework (`check.h`, `xdlfcn.h`, `xthread.h`, `test-driver.c`), module `.so` path from `support_objdir_root`.
- **Integration role:** Direct regression test for the fallback/TLS initialization path described in `ctype-info.c`, especially in secondary namespaces.
- **Risks:** Loader-API or threading timing issues can cause intermittent failures; relies on test infra wrappers for deterministic abort/reporting.

### Study Notes (Cross-file)
- The core design is “macro-first, function-symbol fallback,” with thread/locale indirection via `__ctype_*_loc`.
- `+128` indexing offset is a recurring invariant enabling `EOF`/signed-char compatibility; track every place that omits bounds checks.
- Secondary namespace support (`dlmopen`) is explicitly hardened by TLS fallback init in `ctype-info.c`; the new 2025–2026 tests are focused on this regression class.
- ABI compatibility is split between version script (`Versions`) and runtime `compat_symbol` exports; both must stay aligned in changes.

