# Research: sources/base-system/zstd/lib/module.modulemap

Source group: `group-009586-e4544a4f032b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/zstd/lib/.gitignore`
- **Purpose:** Ignores local build/install artifacts generated in `lib/`.
- **Important symbols/config:** `libzstd.pc`, `libzstd-nomt`.
- **Dependencies:** Tied to `Makefile` targets that generate pkg-config metadata and single-thread shared variant.
- **Integration role:** Keeps repo clean when running `make install` / `make libzstd-nomt`.
- **Risks:** If artifact names change in build scripts, ignored list can drift and pollute git status.
- **Study notes:** Minimal but useful signal of expected generated outputs.

### `sources/base-system/zstd/lib/BUCK`
- **Purpose:** Buck build graph for modular `libzstd` components.
- **Important symbols/config:** `cxx_library` targets (`zstd`, `common`, `compress`, `decompress`, `legacy`, `threading`, `zdict`, etc.); `exported_preprocessor_flags` like `-DZSTD_LEGACY_SUPPORT=0`, `-DZSTD_MULTITHREAD`; `-pthread` linker flag on `threading`.
- **Dependencies:** Fine-grained internal deps connect common primitives (`mem`, `errors`, `bitstream`, `entropy`, `xxhash`) to top-level library features.
- **Integration role:** Enables selective linking and packaging in Buck-based builds instead of Make.
- **Risks:** `errors` target appears to miss a comma between `exported_headers` and `srcs` in the snippet; that would break parsing. Also legacy forced off here may differ from other build systems.
- **Study notes:** Good map of architectural split: core common + optional compress/decompress/deprecated/legacy/dictbuilder.

### `sources/base-system/zstd/lib/Makefile`
- **Purpose:** Main GNU Make entrypoint to build static/shared `libzstd`, install headers/libs, and generate pkg-config.
- **Important symbols/config:** Feature toggles `ZSTD_LIB_COMPRESSION/DECOMPRESSION/DICTBUILDER/DEPRECATED`; threading variants `-mt`/`-nomt`; platform SONAME logic; `libzstd.a`, shared lib, `libzstd.pc`; `BUILD_DIR` hash-based object separation.
- **Dependencies:** Includes `libzstd.mk` (file lists, flags, versioning) and indirectly `install_oses.mk`; relies on toolchain (`cc`, `ar`, `pthread`, `sed`, `ln`).
- **Integration role:** Canonical build/install path and packaging contract for downstream distros and local installs.
- **Risks:** Behavior differs by OS and target type (static default single-threaded vs shared default multi-threaded), easy to mislink if consumers ignore `-pthread`. Many env-controlled knobs can create non-reproducible builds if not pinned.
- **Study notes:** `libzstd-nomt` special case excludes `zstdmt_compress.c` while still compiling some threading-related files for dictBuilder behavior.

### `sources/base-system/zstd/lib/README.md`
- **Purpose:** Human-facing guide to library layout, build modes, API tiers, modularization, and tuning knobs.
- **Important symbols/config:** Documents macros like `ZSTD_LEGACY_SUPPORT`, `ZSTD_LIB_MINIFY`, `HUF_FORCE_DECOMPRESS_X1`, `STATIC_BMI2`, `DYNAMIC_BMI2`, visibility macros, multithread rules, `MT=1` for pkg-config generation.
- **Dependencies:** Explains relationships among directories (`common`, `compress`, `decompress`, `dictBuilder`, `legacy`, `deprecated`) and build files (`Makefile`, `BUCK`, `libzstd.pc.in`).
- **Integration role:** Primary contract for integrators choosing footprint/perf tradeoffs.
- **Risks:** README claims can diverge from actual scripts over time; consumers may misuse experimental/static-only APIs in dynamic contexts.
- **Study notes:** Strong emphasis on binary-size minimization strategy and feature gating order (module selection first, then minify flags).

### `sources/base-system/zstd/lib/install_oses.mk`
- **Purpose:** Defines host OS detection and whitelist for supported `make install` targets.
- **Important symbols/config:** `UNAME := ... uname`; `INSTALL_OS_LIST` includes Unix variants plus `MSYS_NT%` and `CYGWIN_NT%`.
- **Dependencies:** Included by `libzstd.mk`, then used by `Makefile` install guard.
- **Integration role:** Prevents install target from running on unsupported environments.
- **Risks:** Pattern matching on `uname` strings can miss edge distributions/variants.
- **Study notes:** Small but critical gate controlling whether install rules are active at all.

### `sources/base-system/zstd/lib/libzstd.mk`
- **Purpose:** Shared build logic: source discovery, version derivation, compiler/linker flags, feature macros, hash-based object dir selection.
- **Important symbols/config:** `ZSTD_LIB_MINIFY`, `ZSTD_LEGACY_SUPPORT`, asm toggle `ZSTD_NO_ASM`, compressor exclusion flags, security/linker probes (`-z noexecstack`, `-z cet-report=error`), `ZSTD_*_FILES` lists, `HASH_DIR`.
- **Dependencies:** Consumed by `Makefile`; includes `install_oses.mk`; parses `zstd.h` for version macros.
- **Integration role:** Normalizes build parameters across targets and enables deterministic separation of object outputs by flag set.
- **Risks:** Auto-detection/probing logic can behave differently across compilers; shell-dependent commands (`sed`, `md5sum`, `ls|grep`) can affect portability/reproducibility.
- **Study notes:** Central place to inspect if build output differs unexpectedly between environments.

### `sources/base-system/zstd/lib/libzstd.pc.in`
- **Purpose:** Template for generated `pkg-config` metadata.
- **Important symbols/config:** `@PREFIX@`, `@EXEC_PREFIX@`, `@INCLUDEDIR@`, `@LIBDIR@`, `@VERSION@`, `@LIBS_MT@`, `@LIBS_PRIVATE@`; `Libs: -lzstd`.
- **Dependencies:** Filled by `Makefile` `sed` substitution during `libzstd.pc` generation.
- **Integration role:** Downstream compiler/linker discovery for applications (`pkg-config --cflags --libs libzstd`).
- **Risks:** Incorrect MT/static flag placement can cause missing `-pthread` at consumer link time.
- **Study notes:** License expression included directly in pkg-config metadata.

### `sources/base-system/zstd/lib/module.modulemap`
- **Purpose:** Clang module map for C headers.
- **Important symbols/config:** Root module `libzstd` exporting `zstd.h`, submodules `dictbuilder` (`zdict.h`) and `errors` (`zstd_errors.h`).
- **Dependencies:** Depends on header names and include layout stability.
- **Integration role:** Improves import ergonomics and compile-time behavior in module-aware toolchains (e.g., Apple/Clang ecosystems).
- **Risks:** Header path/name changes can silently break module consumers.
- **Study notes:** Uses `extern_c` to ensure C linkage semantics for C++ clients.

### `sources/base-system/zstd/lib/zdict.h`
- **Purpose:** Public dictionary builder API, plus static-linking-only advanced/experimental dictionary training interfaces.
- **Important symbols/config:** Visibility/export macros (`ZDICTLIB_API`, `ZDICTLIB_STATIC_API`); core APIs `ZDICT_trainFromBuffer`, `ZDICT_finalizeDictionary`; parameter structs (`ZDICT_params_t`, `ZDICT_cover_params_t`, `ZDICT_fastCover_params_t`); error helpers `ZDICT_isError`, `ZDICT_getErrorName`; gating macro `ZDICT_STATIC_LINKING_ONLY`.
- **Dependencies:** Uses `size_t`; interoperates with `zstd` dictionary usage APIs in `zstd.h`; implementation lives in `dictBuilder/*.c`.
- **Integration role:** Enables training/finalizing dictionaries used to improve small-payload compression in production pipelines.
- **Risks:** Advanced APIs are unstable and unsafe for dynamic-link ABI expectations; training memory usage can be high; misuse of sample sets yields poor/failed dictionaries.
- **Study notes:** Header embeds extensive practical guidance (sample sizing, dictionary sizing, retraining heuristics), useful for ops tuning, not just API signatures.

### `sources/base-system/zstd/lib/zstd.h`
- **Purpose:** Main public API surface for compression/decompression, contexts, streaming, dictionaries, parameters, and static-linking-only advanced/experimental APIs.
- **Important symbols/config:** Version macros (`1.6.0` in snippet), stable API markers (`ZSTDLIB_API`), error helpers (`ZSTD_isError`), one-shot APIs (`ZSTD_compress`, `ZSTD_decompress`), context APIs (`ZSTD_CCtx`, `ZSTD_DCtx`), streaming (`ZSTD_compressStream2`, `ZSTD_decompressStream`), parameter enums (`ZSTD_cParameter`, `ZSTD_dParameter`), dictionary APIs (`CDict`/`DDict`), and huge `ZSTD_STATIC_LINKING_ONLY` section.
- **Dependencies:** Includes `zstd_errors.h`; relies on compile-time flags (`ZSTD_MULTITHREAD`, visibility macros, static-link-only guards).
- **Integration role:** Canonical ABI/contract for all consumers; maps directly onto modules exposed by build scripts.
- **Risks:** Very broad API with deprecated and experimental surfaces increases misuse risk; static-only experimental APIs used with shared libs can break ABI/compatibility; many sticky parameter semantics can surprise callers if contexts are reused incorrectly.
- **Study notes:** Treat in layers: stable core first, then advanced stable params, then static-only experimental; keep strict separation in application wrappers.

### `sources/base-system/zstd/lib/zstd_errors.h`
- **Purpose:** Defines `ZSTD_ErrorCode` enum and error-string helper API.
- **Important symbols/config:** `ZSTD_ErrorCode` values (stable `<100`, unstable `>=100`), export macro `ZSTDERRORLIB_API`, function `ZSTD_getErrorString`.
- **Dependencies:** Used by `zstd.h` and runtime error conversion functions.
- **Integration role:** Enables structured error handling and mapping numeric codes to diagnostics.
- **Risks:** Comments note enum values historically unstable before v1.3.1 and still unstable for higher range; callers should prefer semantic checks (`ZSTD_isError`) over hardcoded numeric assumptions.
- **Study notes:** Distinguish transportable error handling (enum names) from implementation-detail values (especially non-stable codes).

