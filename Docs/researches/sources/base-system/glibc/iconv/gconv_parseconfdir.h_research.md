# Research: sources/base-system/glibc/iconv/gconv_parseconfdir.h

Source group: `group-002298-f4d38106a34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/iconv/Makefile`
- **Purpose:** Build rules for glibc `iconv` subsystem, including libc routines, `iconv` CLI, `iconvconfig`, and test targets.
- **Important symbols/config:** `routines`, `iconv_prog-modules`, `iconvconfig-modules`, `tests`, `tests-special`, `GCONV_PATH/GCONV_DIR` compile-time defines, `run-built-tests` and `build-shared` conditionals.
- **Dependencies:** Reuses code from `../locale/programs` and `../intl`; includes common glibc build files (`Makeconfig`, `Rules`, `gen-locales.mk`).
- **Integration role:** Connects library internals with userland tools and validates install/cache behavior via shell-driven tests.
- **Risks/study notes:** Test behavior is highly environment-gated (`run-built-tests`, locales, shared builds). Path macros strongly affect runtime module/cache lookup behavior.

## FILE: `sources/base-system/glibc/iconv/Versions`
- **Purpose:** Symbol version map for `iconv`/gconv symbols exported from libc.
- **Important symbols/config:** Public `iconv`, `iconv_open`, `iconv_close` at `GLIBC_2.1`; internal/private gconv entry points under `GLIBC_PRIVATE`.
- **Dependencies:** glibc symbol versioning/linker scripts.
- **Integration role:** ABI contract boundary between public API and libc-internal hooks used by other subsystems/modules.
- **Risks/study notes:** Any symbol move between public/private nodes is ABI-sensitive.

## FILE: `sources/base-system/glibc/iconv/dummy-repertoire.c`
- **Purpose:** Stub repertoire API for `iconv` tool path so shared parser code can compile without full repertoire support.
- **Important symbols/config:** `repertoire_find_value` always returns `ILLEGAL_CHAR_VALUE`; `repertoire_find_symbol` always `NULL`.
- **Dependencies:** `repertoire.h` constants/types.
- **Integration role:** Enables reuse of `linereader.c` and related locale tooling code in `iconv` program.
- **Risks/study notes:** Intentional feature gap; callers must tolerate “no repertoire mapping.”

## FILE: `sources/base-system/glibc/iconv/gconv.c`
- **Purpose:** Core runtime conversion driver for a prepared conversion descriptor.
- **Important symbols/config:** `__gconv`, flush mode when `inbuf==NULL`, loop retry on `__GCONV_EMPTY_INPUT`, pointer demangling for module function pointers.
- **Dependencies:** `gconv_int.h`, dynamic-call macro `DL_CALL_FCT`, `pointer_guard.h`.
- **Integration role:** Shared conversion execution engine used by `iconv()` wrapper and internal callers.
- **Risks/study notes:** Flush semantics and repeated call loop are subtle; incorrect step metadata can cause stalled/no-progress loops.

## FILE: `sources/base-system/glibc/iconv/gconv.h`
- **Purpose:** Internal-facing interface for gconv module authors (not normal application API).
- **Important symbols/config:** gconv status enums, open flags, `__gconv_step`, `__gconv_step_data`, `__gconv_t`, function pointer typedefs.
- **Dependencies:** libc type headers and mbstate/wchar types.
- **Integration role:** Canonical contract between gconv core and conversion modules.
- **Risks/study notes:** Struct layout is critical ABI inside libc/module boundary; flags and state fields drive error/translit behavior.

## FILE: `sources/base-system/glibc/iconv/gconv_builtin.c`
- **Purpose:** Runtime lookup table for builtin conversions compiled into libc.
- **Important symbols/config:** `map[]` generated from `gconv_builtin.h`; `__gconv_get_builtin_trans`.
- **Dependencies:** `gconv_builtin.h` macro list, `gconv_int.h`.
- **Integration role:** Avoids dynamic module loading for common encodings.
- **Risks/study notes:** Uses `assert` if name not found; assumes callers validated names.

## FILE: `sources/base-system/glibc/iconv/gconv_builtin.h`
- **Purpose:** Macro data file declaring builtin aliases and transformations.
- **Important symbols/config:** `BUILTIN_ALIAS`, `BUILTIN_TRANSFORMATION`, endian-specific alias/transform blocks.
- **Dependencies:** Included by multiple translation units with different macro definitions.
- **Integration role:** Single-source declaration for builtin module graph used by loader, config, and cache builders.
- **Risks/study notes:** Edits affect many codegen sites; naming/case/format must stay strict.

## FILE: `sources/base-system/glibc/iconv/gconv_cache.c`
- **Purpose:** Load and query binary `gconv-modules.cache`.
- **Important symbols/config:** `__gconv_load_cache`, `__gconv_lookup_cache`, hash probe (`find_module_idx`), mmap-or-malloc loading, `GCONV_PATH` disables cache.
- **Dependencies:** `iconvconfig.h` cache format, `hash-string`, dynamic loader hooks, `pointer_guard`.
- **Integration role:** Fast-path resolution of conversion steps, bypassing text config parse.
- **Risks/study notes:** Careful bounds checks mitigate corrupted cache data; fallback paths and mixed builtin/dso module handling are key to understand.

## FILE: `sources/base-system/glibc/iconv/gconv_charset.c`
- **Purpose:** Normalize/parse charset specs and suffix options (`TRANSLIT`, `IGNORE`).
- **Important symbols/config:** `find_suffix`, `gconv_parse_code`, `__gconv_create_spec`, `__gconv_destroy_spec`.
- **Dependencies:** `gconv_charset.h` (`strip`), locale-aware case-insensitive compares.
- **Integration role:** Front door parsing for `iconv_open` and `iconv` program.
- **Risks/study notes:** Historical behavior preserved: `IGNORE` from `tocode` controls input-error handling; fromcode suffixes ignored for compatibility.

## FILE: `sources/base-system/glibc/iconv/gconv_charset.h`
- **Purpose:** Inline utilities/constants for charset triplet normalization.
- **Important symbols/config:** suffix constants, `strip()` canonicalizer, `upstr()`.
- **Dependencies:** locale-aware ctype (`_nl_C_locobj_ptr`), `gconv_int.h`.
- **Integration role:** Shared normalization rules between library and tools.
- **Risks/study notes:** Canonicalization silently drops disallowed chars; trailing slashes normalized to two separators.

## FILE: `sources/base-system/glibc/iconv/gconv_close.c`
- **Purpose:** Internal close path for gconv descriptor.
- **Important symbols/config:** `__gconv_close`, frees per-step intermediate buffers, then descriptor, then step implementations via `__gconv_close_transform`.
- **Dependencies:** `gconv_int.h`.
- **Integration role:** Resource lifecycle counterpart to `__gconv_open`.
- **Risks/study notes:** Assumes `__GCONV_IS_LAST` flags correctly mark buffer ownership chain.

## FILE: `sources/base-system/glibc/iconv/gconv_conf.c`
- **Purpose:** Parse text config (`gconv-modules`/aliases/modules) and build in-memory DB when cache unavailable.
- **Important symbols/config:** path handling (`__gconv_get_path`), module tree insertion/cost conflict rules, builtin injection, one-time init via `__libc_once`.
- **Dependencies:** `gconv_parseconfdir.h`, `gconv_builtin.h`, libc tsearch/tree and locks.
- **Integration role:** Slow-path population of alias/module databases used by derivation.
- **Risks/study notes:** User `GCONV_PATH` alters search path semantics and cache usage; relative path expansion depends on cwd when env var is set.

## FILE: `sources/base-system/glibc/iconv/gconv_db.c`
- **Purpose:** Manage alias/module DB and compute conversion derivations.
- **Important symbols/config:** global DB roots, `__gconv_find_transform`, path search (`find_derivation`), derivation cache (including negative results), module refcount/release.
- **Dependencies:** `gconv_conf`, `gconv_cache`, `gconv_dl`, libc locks/tree APIs.
- **Integration role:** Central resolver from normalized charset pair to executable step chain.
- **Risks/study notes:** Algorithm is explicit graph search with cost metrics (`cost_hi`,`cost_lo`); negative caching semantics are subtle and intentionally preserved.

## FILE: `sources/base-system/glibc/iconv/gconv_dl.c`
- **Purpose:** Load/unload shared conversion modules and cache handles.
- **Important symbols/config:** `__gconv_find_shlib`, `__gconv_release_shlib`, delayed unload heuristic (`TRIES_BEFORE_UNLOAD`), mangled function pointers.
- **Dependencies:** libc dl wrappers (`__libc_dlopen/dlsym/dlclose`), tree traversal.
- **Integration role:** Dynamic backend for non-builtin conversion steps.
- **Risks/study notes:** Refcount can go non-positive to implement delayed eviction; correctness depends on paired release calls and lock discipline in callers.

## FILE: `sources/base-system/glibc/iconv/gconv_int.h`
- **Purpose:** Internal master header for gconv subsystem.
- **Important symbols/config:** internal structs (`gconv_module`, `gconv_spec`, `__gconv_loaded_object`), helper macros (`get16/get32`, `norm_add_slashes`), internal function prototypes, illegal-input flag helpers.
- **Dependencies:** `gconv.h`, libc internal locale/lock APIs.
- **Integration role:** Shared contract across all iconv/gconv internals.
- **Risks/study notes:** Heavy macro usage and hidden symbols mean refactors can easily break cross-file assumptions.

## FILE: `sources/base-system/glibc/iconv/gconv_open.c`
- **Purpose:** Build executable conversion descriptor from parsed spec.
- **Important symbols/config:** `__gconv_open`, locale-default `//` handling, per-step buffer allocation sized by `GCONV_NCHAR_GOAL * max_needed_to`, translit flag propagation.
- **Dependencies:** `__gconv_find_transform`, locale codeset lookup, `gconv_int.h`.
- **Integration role:** Allocation/init bridge between transformation graph and runtime execution (`__gconv`).
- **Risks/study notes:** Partial-init bailout path is complex; memory/state cleanup correctness is critical.

## FILE: `sources/base-system/glibc/iconv/gconv_parseconfdir.h`
- **Purpose:** Shared static helper for parsing `gconv-modules` and `gconv-modules.d/*.conf`.
- **Important symbols/config:** `read_conf_file`, `gconv_parseconfdir`, libc-vs-nonlibc macro remapping.
- **Dependencies:** stdio/dirent/stat APIs; callbacks `add_alias`/`add_module` supplied by includer.
- **Integration role:** Code-sharing layer between libc runtime parser and `iconvconfig` tool.
- **Risks/study notes:** Inline-header implementation pattern requires includers to match expected symbol contracts.

## FILE: `sources/base-system/glibc/iconv/gconv_simple.c`
- **Purpose:** Builtin conversion implementations (ASCII, UTF-8, UCS2/UCS4 and endian variants).
- **Important symbols/config:** many `__gconv_transform_*` routines generated via `loop.c`/`skeleton.c`; error handlers for invalid ranges/surrogates; `__gconv_btwoc_ascii`.
- **Dependencies:** `gconv_builtin.h`, `gconv_int.h`, generated loop framework.
- **Integration role:** Fast builtin conversion engine backing common transformations without external modules.
- **Risks/study notes:** Macro-driven codegen is dense; surrogate and range validation logic is security-relevant in UCS conversions.

## FILE: `sources/base-system/glibc/iconv/gconv_trans.c`
- **Purpose:** Transliteration fallback using locale translit tables.
- **Important symbols/config:** `__gconv_transliterate`, binary search over locale translit map, ignore-ranges/default-missing fallbacks.
- **Dependencies:** locale data (`_NL_CTYPE_TRANSLIT_*`), current step converter function pointer.
- **Integration role:** Error-recovery path triggered when direct conversion fails and transliteration is enabled.
- **Risks/study notes:** Correct pointer/state updates are subtle; behavior depends heavily on locale data quality.

## FILE: `sources/base-system/glibc/iconv/iconv.c`
- **Purpose:** Public `iconv(3)` function implementation.
- **Important symbols/config:** wraps `__gconv`, updates byte counters, maps gconv statuses to `errno`.
- **Dependencies:** `iconv.h`, `gconv_int.h`.
- **Integration role:** Stable libc API layer over internal gconv engine.
- **Risks/study notes:** Return/errno contract must match standards; flush mode (`inbuf==NULL`) behavior is critical for stateful encodings.

## FILE: `sources/base-system/glibc/iconv/iconv.h`
- **Purpose:** Public header for `iconv_open`, `iconv`, `iconv_close`.
- **Important symbols/config:** `iconv_t` typedef and API declarations.
- **Dependencies:** `features.h`, `stddef.h`.
- **Integration role:** External ABI surface for applications.
- **Risks/study notes:** Minimal header; ABI break risk is mostly in function signatures/attributes.

## FILE: `sources/base-system/glibc/iconv/iconv_charmap.c`
- **Purpose:** `iconv` CLI path for conversions involving POSIX charmap files.
- **Important symbols/config:** trie-like `convtable`, table builders (`use_from_charmap`, `use_to_charmap`, `use_both_charmaps`), stream/file processing functions.
- **Dependencies:** `iconv` API, charmap parsing/iteration APIs, mmap/read paths.
- **Integration role:** Supports nonstandard charmap-based conversion mode required by POSIX utility behavior.
- **Risks/study notes:** Large-file path may consume substantial memory (`process_fd` reads whole file); invalid-sequence handling depends on global `omit_invalid`.

## FILE: `sources/base-system/glibc/iconv/iconv_close.c`
- **Purpose:** Public `iconv_close(3)` wrapper.
- **Important symbols/config:** validates `(iconv_t)-1` and maps to `EBADF`; calls `__gconv_close`.
- **Dependencies:** `iconv.h`, `gconv_int.h`.
- **Integration role:** Public lifecycle endpoint.
- **Risks/study notes:** Small but contract-sensitive.

## FILE: `sources/base-system/glibc/iconv/iconv_open.c`
- **Purpose:** Public `iconv_open(3)` wrapper.
- **Important symbols/config:** builds `gconv_spec` via `__gconv_create_spec`, opens via `__gconv_open`, maps `NOCONV/NODB` to `EINVAL`.
- **Dependencies:** `gconv_charset.h`, `gconv_int.h`.
- **Integration role:** Public entry point for descriptor creation with suffix parsing support.
- **Risks/study notes:** Error mapping intentionally narrow; relies on parser’s compatibility semantics.

## FILE: `sources/base-system/glibc/iconv/iconv_prog.c`
- **Purpose:** Implementation of `iconv` command-line utility.
- **Important symbols/config:** argp options (`-f/-t/-c/-o/-l`, hidden `--buffer-size`), dual path (charmap mode vs iconv mode), overlap-safe output staging (memory/temp file/direct output), known-name listing.
- **Dependencies:** `iconv` API, `gconv_int` internals for diagnostics, `iconvconfig.h` cache format for listing.
- **Integration role:** User-facing conversion tool and diagnostic frontend over gconv.
- **Risks/study notes:** Output/input overlap logic is complex but important to prevent clobbering source files; exit-status behavior preserves “illegal input occurred” semantics even with `-c`.

## FILE: `sources/base-system/glibc/iconv/iconv_prog.h`
- **Purpose:** Shared declarations for `iconv` utility sources.
- **Important symbols/config:** global `omit_invalid`; `charmap_conversion` prototype.
- **Dependencies:** charmap and record-status headers.
- **Integration role:** Thin interface boundary between `iconv_prog.c` and `iconv_charmap.c`.
- **Risks/study notes:** Global-state coupling (`omit_invalid`) is simple but non-reentrant.

## FILE: `sources/base-system/glibc/iconv/iconvconfig.c`
- **Purpose:** Build binary `gconv-modules.cache` from module config files.
- **Important symbols/config:** parses directories/options (`--prefix`, `--output`, `--nostdlib`), collects aliases/modules/builtins, assigns name indices, writes structured cache with hash/module/extra tables.
- **Dependencies:** `gconv_parseconfdir.h`, `gconv_builtin.h`, `iconvconfig.h` format, string-table helpers.
- **Integration role:** Offline compiler for runtime cache consumed by `gconv_cache.c`.
- **Risks/study notes:** Cache layout/offset arithmetic must stay synchronized with reader validation; path-prefix and temp-file rename behavior impact install-time correctness.

## FILE: `sources/base-system/glibc/iconv/iconvconfig.h`
- **Purpose:** On-disk cache format definitions shared by writer/reader.
- **Important symbols/config:** `gidx_t`, `gconvcache_header`, `hash_entry`, `module_entry`, `extra_entry`, magic constant, cache path macro.
- **Dependencies:** compile-time `GCONV_DIR`.
- **Integration role:** Binary protocol contract between `iconvconfig` and libc runtime cache loader.
- **Risks/study notes:** Uses 16-bit indices/offsets (`gidx_t`), so size limits and validation checks are important.

## FILE: `sources/base-system/glibc/iconv/loop.c`
- **Purpose:** Macro-based conversion loop framework reused by conversion modules.
- **Important symbols/config:** configurable macros (`MIN/MAX_NEEDED_*`, `BODY`, `LOOPFCT`, error-handler macros), main loop and single-character fallback generator.
- **Dependencies:** `gconv_int.h`, locale/translit helpers via macros.
- **Integration role:** Core codegen scaffold used by `gconv_simple.c` and potentially other modules for consistent behavior.
- **Risks/study notes:** Very macro-heavy; correctness depends on each includer defining complete/consistent macro sets. Error-handling macros encode key `iconv -c` semantics.

