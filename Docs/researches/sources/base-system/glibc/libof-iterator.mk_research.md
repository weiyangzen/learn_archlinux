# Research: sources/base-system/glibc/libof-iterator.mk

Source group: `group-002196-5f6131ded90f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/Makerules`
- **Purpose:** Core build logic shared by top-level and subdir makefiles; defines compile/link/install/test/clean behavior.
- **Important symbols/configuration:** `before-compile`, `sysdep-makefiles`, `sysd-rules`, `object-suffixes`, `compile-command.*`, `build-shlib`, `build-module`, `install-*`, ABI/symbol-version generation rules (`abi-versions.h`, `libc-abis.h`, `gnu/lib-names.h`).
- **Dependencies:** `Makeconfig`, many scripts under `scripts/` (AWK/Python/shell), generated `config.make`, sysdeps `Makefile`s, toolchain (`CC`, `LD`, `AR`, `OBJDUMP`, etc.).
- **Integration role:** Orchestrates almost every artifact class (objects, archives, DSOs, headers, tests, installs) and normalizes behavior across architectures/sysdeps.
- **Risks:** Very high coupling; subtle ordering issues (`before-compile`, sysdeps precedence), dependency-file rewriting, and conditional paths can cause non-obvious rebuild bugs.
- **Study notes:** Read in passes: generated headers → sysdeps rule generation → compile/link templates → install rules → tests/ABI checks.

## `sources/base-system/glibc/README`
- **Purpose:** Project-level orientation (what glibc is, supported targets, kernel baseline, docs/bug-reporting pointers).
- **Important symbols/configuration:** States Linux kernel minimum (3.2+) and architecture triples; points to `INSTALL`, `manual/`, Bugzilla procedures.
- **Dependencies:** Informational, not build-executed.
- **Integration role:** Human entry point for porting/support expectations.
- **Risks:** Support matrix can drift if not updated with actual configure/sysdeps behavior.
- **Study notes:** Cross-check architecture/kernel claims against `configure.ac` and sysdeps.

## `sources/base-system/glibc/Rules`
- **Purpose:** Subdirectory build driver included by each subdir `Makefile`.
- **Important symbols/configuration:** Requires `subdir`, includes `Makeconfig` then `Makerules`; defines `all`, `others`, `tests`, header checks, subdir install/clean wrappers.
- **Dependencies:** `Makerules`, test scripts (`check-installed-headers.sh`, Python checks, merge/evaluate scripts), per-subdir variables.
- **Integration role:** Standardizes per-subdir behavior while delegating heavy logic to `Makerules`.
- **Risks:** Behavior depends heavily on variable conventions; incorrect subdir variables silently miswire targets/tests.
- **Study notes:** Understand target layering: `all`/`others`/`tests`/`subdir_*` forwarding.

## `sources/base-system/glibc/SECURITY.md`
- **Purpose:** Security bug classification, reporting, triage, fixing, and CVE policy.
- **Important symbols/configuration:** `security+`/`security?` Bugzilla workflow; subsystem-specific exceptions (regex, wordexp, AIO, cancellation, `ldd` usage).
- **Dependencies:** External process links (security page, Bugzilla, consensus/release process).
- **Integration role:** Maintainer governance document for vulnerability handling.
- **Risks:** Misclassification risk in exception-heavy areas; policy/process drift over time.
- **Study notes:** Focus on “service breakage” definition and triage metadata requirements.

## `sources/base-system/glibc/SHARED-FILES`
- **Purpose:** Inventory of files synchronized/shared with upstream projects (gnulib, gettext, Linux, Unicode, tzcode/tzdata, core-math).
- **Important symbols/configuration:** Grouped lists plus sync provenance comments (dates/commits/releases).
- **Dependencies:** Used via `scripts/glibc_shared_code.py` lookup.
- **Integration role:** Provenance tracking for imported code and update workflows.
- **Risks:** Manual list can be incomplete/stale; duplicated entries (e.g., `argp/argp-ba.c`) indicate maintenance fragility.
- **Study notes:** Treat as source-of-truth hint, then verify with file headers and git history.

## `sources/base-system/glibc/abi-tags`
- **Purpose:** Maps configuration regexes to ELF ABI note OS/version tag values.
- **Important symbols/configuration:** Pattern-to-tag table (Linux, GNU/Hurd, Solaris, FreeBSD-gnu, knetbsd-gnu, Syllable); no catch-all default.
- **Dependencies:** Consumed by build/config machinery generating startup ABI notes.
- **Integration role:** Encodes minimum compatible kernel/OS ABI in linked programs.
- **Risks:** Regex precedence/order sensitive; wrong match changes ABI tag semantics.
- **Study notes:** Compare with host tuple munging in `configure.ac`.

## `sources/base-system/glibc/aclocal.m4`
- **Purpose:** Custom autoconf macro library for glibc configure generation.
- **Important symbols/configuration:** Strict `GLIBC_AUTOCONF_VERSION=2.72`, `GLIBC_PROVIDES`, tool/version checks, compiler/linker feature probes, TEST_CC/TEST_CXX dual-path helpers.
- **Dependencies:** Autoconf M4 runtime; invoked by `configure.ac`.
- **Integration role:** Provides reusable probe primitives and glibc-specific autoconf behavior.
- **Risks:** Legacy macros (`AC_TRY_*`) and custom wrapping are brittle across autoconf evolution.
- **Study notes:** Map macros here to call sites in `configure.ac` for faster comprehension.

## `sources/base-system/glibc/config.h.in`
- **Purpose:** Template for generated `config.h` feature macros.
- **Important symbols/configuration:** Architecture/toolchain toggles (`HAVE_IFUNC`, `USE_MULTIARCH`, `STACK_PROTECTOR_LEVEL`, `USE_NSCD`, many arch-specific capability flags).
- **Dependencies:** Populated by `configure` results and sysdeps fragments.
- **Integration role:** Central compile-time feature switchboard across C/asm sources.
- **Risks:** Mis-set macro can alter ABI/behavior globally; defaults (`0`/`undef`) must match expected configure paths.
- **Study notes:** Separate `_LIBC` and non-`_LIBC` sections when tracing macro consumers.

## `sources/base-system/glibc/config.make.in`
- **Purpose:** Template for generated `config.make` consumed by makefiles.
- **Important symbols/configuration:** Install dirs, target triplet fields, tool variables, feature results (`build-shared`, `multi-arch`, `stack-protector`, `fortify-source`, etc.).
- **Dependencies:** `configure` substitutions plus appended `config_vars`.
- **Integration role:** Runtime configuration contract between configure phase and make phase.
- **Risks:** Incorrect substitutions propagate widely; tool-path/value quoting issues can break builds.
- **Study notes:** Correlate each `@var@` with `AC_SUBST`/`LIBC_CONFIG_VAR` in `configure.ac`.

## `sources/base-system/glibc/configure.ac`
- **Purpose:** Master configure logic for toolchain checks, feature probes, sysdeps resolution, and generated outputs.
- **Important symbols/configuration:** Host canonicalization, compiler/binutils minimums, `sysdeps` directory search/implication expansion, hardening flags, IFUNC/multiarch gating, SELinux/libgd checks, PIE/static-PIE, SFrame, generated files (`config.make`, `Makefile`, `config.h`).
- **Dependencies:** `aclocal.m4` macros, sysdeps `preconfigure`/`configure` fragments, external tools (`gcc/clang`, binutils, make, bison, gawk, python, etc.).
- **Integration role:** Determines final build topology and feature matrix.
- **Risks:** Extremely stateful and order-dependent; small probe changes can cascade into architecture support or ABI behavior.
- **Study notes:** Best read by phases: args/options → toolchain sanity → sysdeps discovery → feature probes → output emission.

## `sources/base-system/glibc/extra-lib.mk`
- **Purpose:** Iterator fragment to define build/install rules for each `extra-libs` entry.
- **Important symbols/configuration:** `object-suffixes-$(lib)`, `all-$(lib)-routines`, `extra-objs`, conditional install/noinstall handling, `.so` map dependencies.
- **Dependencies:** Included repeatedly by `Makerules`; depends on per-lib variables (`$(lib)-routines`, `$(lib)-static-only-routines`, etc.).
- **Integration role:** Expands declarative extra-library metadata into concrete archive/shared-library targets.
- **Risks:** Variable-name conventions are strict; incorrect per-lib metadata leads to missing/incorrect artifacts.
- **Study notes:** Track one sample library expansion end-to-end to understand pattern.

## `sources/base-system/glibc/gen-locales.mk`
- **Purpose:** Defines locale generation target set from `LOCALES`.
- **Important symbols/configuration:** `LOCALE_SRCS`, `CHARMAPS` normalization (including `SJIS`→`SHIFT_JIS`), `gen-locales`.
- **Dependencies:** `localedata/gen-locale.sh`, built `locale/localedef`, locale/charmap source files.
- **Integration role:** Bridges declarative locale list to concrete generated `LC_CTYPE` files.
- **Risks:** Sed-based parsing of locale names/modifiers is fragile to naming edge cases.
- **Study notes:** Validate with examples containing modifiers and explicit charmaps.

## `sources/base-system/glibc/libc-abis`
- **Purpose:** Ordered registry of ABI feature levels used to generate libc ABI version enum/header.
- **Important symbols/configuration:** Feature entries like `UNIQUE`, platform-scoped `IFUNC`, `ABSOLUTE`; append-only policy.
- **Dependencies:** Parsed by `scripts/gen-libc-abis` through `Makerules`.
- **Integration role:** Determines encoded ABI version requirement (`EI_ABIVERSION`) for produced binaries.
- **Risks:** Reordering/editing existing lines can break ABI interpretation; platform wildcard mistakes misclassify features.
- **Study notes:** Treat file as monotonic ABI ledger; never “clean up” ordering.

## `sources/base-system/glibc/libof-iterator.mk`
- **Purpose:** Tiny iterator fragment mapping source unit to module/library namespace.
- **Important symbols/configuration:** Sets `libof-$(notdir $(cpp-src)) := $(lib)` while consuming `cpp-srcs-left`.
- **Dependencies:** Included from `Makerules`/`extra-lib.mk` contexts.
- **Integration role:** Supports module classification used by subsequent build logic.
- **Risks:** `notdir` collisions can alias different paths with same basename.
- **Study notes:** Check whether callers ever rely on full path uniqueness.

## `sources/base-system/glibc/o-iterator.mk`
- **Purpose:** Generic iterator over object suffixes, executing caller-provided `$(o-iterator-doit)`.
- **Important symbols/configuration:** Consumes `object-suffixes-left`, binds current `o`.
- **Dependencies:** Included many times from `Makerules`/`extra-lib.mk`.
- **Integration role:** Reduces duplication for per-suffix rule generation (`.o`, `.os`, `.oS`, etc.).
- **Risks:** Hard to debug because behavior depends on macro state at include site.
- **Study notes:** Read together with each `define o-iterator-doit` block in callers.

## `sources/base-system/glibc/shlib-versions`
- **Purpose:** Baseline shared-library soname/version mapping.
- **Important symbols/configuration:** Entries like `ld=ld.so.1`, `libdl=2`, NSS module revisions, `libgcc_s=1`, `libmvec=1`, etc.; precedence/order semantics.
- **Dependencies:** Merged with sysdeps `shlib-versions`; consumed by version-map/build machinery.
- **Integration role:** Drives installed shared library naming and compatibility expectations.
- **Risks:** Wrong version bumps or ordering can break dynamic linking compatibility.
- **Study notes:** Compare with `Versions*` files and install rules in `Makerules`.

## `sources/base-system/glibc/test-skeleton.c`
- **Purpose:** Compatibility wrapper for legacy tests, forwarding to modern `<support/test-driver.c>`.
- **Important symbols/configuration:** Adapts old macros (`TEST_FUNCTION`, `PREPARE`, `CLEANUP_HANDLER`, `CMDLINE_PROCESS`) into function hooks expected by new driver.
- **Dependencies:** `support/*` headers and `support/test-driver.c`; optional pthread support if `_PTHREAD_H` defined.
- **Integration role:** Keeps old tests runnable during gradual migration to new test framework.
- **Risks:** Legacy macro-based behavior can obscure control flow and hide test harness assumptions.
- **Study notes:** Prefer new driver for new tests; use this file only when porting legacy cases.

## `sources/base-system/glibc/version.h`
- **Purpose:** Defines current project version metadata.
- **Important symbols/configuration:** `RELEASE "development"`, `VERSION "2.43.9000"`.
- **Dependencies:** Read by configure (`configure.ac`) to populate `VERSION`/`RELEASE` substitutions.
- **Integration role:** Single source for advertised glibc version during build and packaging metadata generation.
- **Risks:** Inconsistent bumping can desync tarball/release labeling.
- **Study notes:** Check this file first when reconciling branch maturity vs release artifacts.

