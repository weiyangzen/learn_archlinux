# Research: sources/base-system/gawk/support/localeinfo.h

Source group: `group-002172-e4bd212a7788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/support/localeinfo.c`
- **Purpose**: Runtime locale probe/utilities for gawk support code: detects UTF-8/simplified locales, precomputes single-byte decode tables, and computes case-fold counterparts.
- **Important symbols/config**:
  - `init_localeinfo(struct localeinfo *)`: fills `multibyte`, `simple`, `using_utf8`, `sbclen`, `sbctowc`.
  - `is_using_utf8()`: probes `mbrtoc32("\xC4\x80") -> U+0100`.
  - `using_simple_locale(bool)`: heuristic using `strcoll` monotonic byte order + ASCII-compatible compile-time checks.
  - `case_folded_counterparts(...)` + `lonesome_lower[]`: expands non-bijective case mappings.
  - `verify(...)` checks compile-time assumptions (`MB_LEN_MAX <= SCHAR_MAX`, case-fold buffer bound).
- **Dependencies**: C locale/wide-char APIs (`mbrtoc32`, `towupper/lower`, `strcoll`), gnulib/config macros (`HAVE_UCHAR_H`, `GAWK`, MinGW branches), `localeinfo.h`.
- **Integration role**: Supplies fast locale classification/lookup used by regex/text processing paths needing byte-vs-multibyte behavior.
- **Risks**:
  - “Simple locale” detection is heuristic; exotic collations may be misclassified.
  - Case-fold table is hardcoded and may lag Unicode edge cases.
- **Study notes**: Trace callers of `init_localeinfo` and `case_folded_counterparts` to see how much behavior depends on `simple` and `using_utf8`.

## `sources/base-system/gawk/support/localeinfo.h`
- **Purpose**: Public interface and data model for locale precomputation.
- **Important symbols/config**:
  - `struct localeinfo` fields: `multibyte`, `simple`, `using_utf8`, `sbclen[256]`, `sbctowc[256]`.
  - `CASE_FOLDED_BUFSIZE = 32`.
  - APIs: `init_localeinfo`, `case_folded_counterparts`.
  - Portability typedef/macro fallback for `char32_t`/`c32toupper`/`c32tolower`.
- **Dependencies**: `wchar.h`, optional `uchar.h`, build-time macros (`HAVE_UCHAR_H`, `__MINGW32__`).
- **Integration role**: Shared contract between locale probing implementation and consumers.
- **Risks**: ABI expectations depend on `bool` and `wint_t` consistency across translation units.
- **Study notes**: Confirm all users treat `sbclen` negative values (`-1/-2`) exactly as documented.

## `sources/base-system/gawk/support/minrx.c`
- **Purpose**: Standalone “minimal” POSIX ERE engine (compile + execute), including GNU/BSD extension flags and multibyte handling.
- **Important symbols/config**:
  - Public entry points: `minrx_regcomp/regncomp`, `minrx_regexec/regnexec`, `minrx_regfree`, `minrx_regerror`.
  - Internal pipeline: parse (`alt/cat/rep/chr` etc.) -> node program (`NodeType`) -> NFA-like execution with epsilon closure.
  - Encoding strategy: `WConv` with `Byte`, `MBtoWC`, `UTF8`; fast UTF-8 decoder path.
  - Memory/control structures: `COWVec` (copy-on-write state vectors), `QSet/QVec` work queues, `setjmp/longjmp` error unwinding.
  - Feature flags from `minrx.h`: minimal quantifiers, GNU word/space escapes, brace compat, resume mode, first-byte skipping.
  - Uses local charset implementation via `#include "charset.c"`.
- **Dependencies**: libc locale/multibyte APIs, `nl_langinfo(CODESET)`, `minrx.h`, `charset.c`, optional gettext/config.
- **Integration role**: Alternative regex backend in gawk support tree; self-contained engine with explicit portability branches.
- **Risks**:
  - High algorithmic complexity and many custom data structures increase maintenance/debug difficulty.
  - `setjmp/longjmp`-based error handling can complicate resource ownership reasoning.
  - Inclusion of `charset.c` directly can create build/link coupling surprises.
- **Study notes**: Focus first on `compile()` and `execute()` state layout (`suboff/minvoff/nestoff`) to understand capture/minimal-match semantics.

## `sources/base-system/gawk/support/minrx.h`
- **Purpose**: Regex API contract for MinRX, intentionally close to POSIX `regex.h` with prefixed names.
- **Important symbols/config**:
  - Compile flags enum (`minrx_regcomp_flags_t`) and exec flags enum (`minrx_regexec_flags_t`), including GNU/BSD/minimal extensions.
  - Result codes `minrx_result_t`.
  - Types: `minrx_regex_t`, `minrx_regmatch_t`.
  - API surface: `minrx_reg(comp|ncomp|exec|nexec|error|free)`.
- **Dependencies**: `stddef.h`; C/C++ linkage guards.
- **Integration role**: Stable external interface used by callers independent of internal engine details.
- **Risks**: Behavior expectations differ from strict POSIX in extension flags; callers must choose flags carefully.
- **Study notes**: Map each non-POSIX flag to concrete parser/executor branches in `minrx.c`.

## `sources/base-system/gawk/support/pma.c`
- **Purpose**: Persistent memory allocator implementation backed by an mmapped file, with fallback to normal malloc when file is `NULL`.
- **Important symbols/config**:
  - Core APIs implemented: `pma_init`, `pma_malloc/calloc/realloc/free`, `pma_get/set_root`, `pma_check_and_dump`, `pma_set_avail_mem`.
  - Header/object model:
    - `pma_hdr_t` metadata in mapped file.
    - `ao_t` allocation objects with header-bit packing in pointer low bits (`IU`, `PIU`, `GROWN`).
    - Free lists by size class (`NFL=422`, `UB[]` bounds).
  - Mapping/alignment constraints: `ALGN=1GiB`, custom `addrgap()` probing virtual space, `MAP_NORESERVE` compatibility macro.
  - Diagnostic/return scheme: global `pma_errno` often set to source line numbers.
- **Dependencies**: POSIX file/mmap/stat APIs, 64-bit word-size assumptions, `pma.h`.
- **Integration role**: Supplies optional persistent heap semantics to gawk-side components that opt in via this allocator API.
- **Risks**:
  - Strong architecture assumptions (64-bit sizes/types, pointer-bit packing).
  - Assertions are disabled (`NDEBUG 1`) for performance; fewer runtime safety checks.
  - Global singleton `state` makes it non-reentrant and likely not thread-safe.
  - `pma_errno` as line number is useful for debugging but brittle across source revisions.
- **Study notes**: Start with `pma_init` + `split_ao` + `coalesce` + free-list operations (`fli/flr`) to validate allocator invariants.

## `sources/base-system/gawk/support/pma.h`
- **Purpose**: Public interface/docs for persistent allocator.
- **Important symbols/config**:
  - Version lock: `PMA_H_VERSION` must match `pma_version`.
  - Global error variable `pma_errno`.
  - API contracts for init, allocation family, root pointer, diagnostics, and free-memory fill.
  - Explicit fallback-mode limitation: only malloc-family APIs valid when initialized with `file == NULL`.
- **Dependencies**: C ABI only; `extern "C"` guards.
- **Integration role**: Consumer-facing contract and operational rules.
- **Risks**: Caller misuse (e.g., root APIs in fallback mode) is explicitly unsupported.
- **Study notes**: Treat header comments as normative behavior; implementation intentionally relies on them.

## `sources/base-system/gawk/support/random.c`
- **Purpose**: gawk-bundled BSD `random` implementation, extended with shuffle-buffer wrapper to lengthen period and reduce correlations.
- **Important symbols/config**:
  - Core state machine types `TYPE_0..TYPE_4` with degree/separation tables.
  - `srandom`, `initstate`, `setstate`, `random_old`.
  - `random()` wrapper adds Bays-Durham style shuffle buffer (`SHUFFLE_BITS=9`, 512 entries).
  - Optional `USE_WEAK_SEEDING` changes seeding quality/compatibility behavior.
- **Dependencies**: libc stdlib/time facilities; `random.h` macro renaming to avoid symbol clashes.
- **Integration role**: Internal deterministic PRNG used where gawk needs consistent non-libc-random behavior.
- **Risks**:
  - Global static state: not thread-safe.
  - Behavior/sequence depends on compile-time seeding mode.
  - Not cryptographic RNG.
- **Study notes**: Distinguish base generator (`random_old`) from shuffled output (`random`) when validating reproducibility.

## `sources/base-system/gawk/support/random.h`
- **Purpose**: Symbol-remap shim so bundled random APIs do not collide with system `random` symbols.
- **Important symbols/config**:
  - Macro renames: `initstate/setstate/random/srandom` -> `gawk_*`.
  - Local 32-bit typedef selection based on `SIZEOF_*` config macros.
  - Declares renamed functions.
- **Dependencies**: Configure-time integer-size macros.
- **Integration role**: Namespace isolation for bundled BSD random source.
- **Risks**: Type assumptions fail if neither `unsigned int` nor `unsigned long` is 32-bit under provided macros.
- **Study notes**: Ensure include ordering avoids conflicting `uint32_t/int32_t` definitions in other units.

## `sources/base-system/gawk/support/regcomp.c`
- **Purpose**: GNU regex compiler/parsing subsystem (glibc-derived): pattern parsing, NFA/DFA construction, fastmap generation, and regex object lifecycle helpers.
- **Important symbols/config**:
  - Front doors: `re_compile_pattern`, `re_set_syntax`, `re_compile_fastmap`, POSIX `regcomp/regerror/regfree`, BSD compat `re_comp`.
  - Internal stages: `re_compile_internal` -> `init_dfa` -> parse tree -> `analyze` (`calc_first/next/eclosure`) -> `create_initial_state`.
  - Extensive token/parser machinery (`peek_token`, bracket parsing, duplication operators).
  - UTF-8/single-byte optimization path (`optimize_utf8`) and static `utf8_sb_map`.
  - Error message tables `__re_error_msgid` + indices.
- **Dependencies**: `regex_internal` types/helpers, locale/ctype/wchar, optional `_LIBC` collation internals.
- **Integration role**: Main compile-time half of GNU regex engine used by bundled `regex.c` amalgamation.
- **Risks**:
  - Heavy conditional `_LIBC` vs non-libc paths; portability complexity.
  - Deep parser/state logic with many edge-case error codes.
  - Memory-heavy structures; failure-path correctness is critical.
- **Study notes**: Follow `re_compile_internal` as primary control-flow spine; then inspect bracket parsing and duplication handling for tricky syntax behavior.

## `sources/base-system/gawk/support/regex.c`
- **Purpose**: Aggregator/adapter translation unit for GNU regex engine in non-libc builds; wires together internals and exposed API symbols.
- **Important symbols/config**:
  - Includes and compiles `regex_internal.c`, `regcomp.c`, `regexec.c` directly.
  - `_LIBC` namespace remapping macros for symbol cleanliness/ABI compatibility.
  - Includes local locale integration (`../locale/localeinfo.h`) under `_LIBC`.
  - Maintains legacy `re_max_failures` compatibility symbol in libc compatibility blocks.
- **Dependencies**: `regex.h`, `regex_internal.h`, included implementation `.c` files, libc-config pragmas.
- **Integration role**: Single compilation unit that produces regex API implementation for this tree.
- **Risks**:
  - Direct `.c` inclusion can amplify compile-time coupling and macro side effects.
  - Behavior differences depend on `_LIBC` and toolchain feature macros.
- **Study notes**: For debugging symbol/link issues, start here: this file defines composition and namespace behavior.

