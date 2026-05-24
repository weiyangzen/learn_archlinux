# Research: sources/base-system/efivar/src/include/scan-build.mk

Source group: `group-002004-b764c9437947`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/efivar/src/include/coverity.mk`
- **Purpose:** Adds Coverity static-analysis workflow targets (`cov-int`, archive, upload) into the project’s Make graph.
- **Important symbols/config:**
  - `COV_EMAIL`, `COV_TOKEN`, `COV_URL` from `git config efivar.*` via `get-config`.
  - `COV_FILE=$(NAME)-coverity-$(VERSION)-$(COMMIT_ID).tar.bz2`.
  - `COV_BUILD` probe checks `cov-build` presence; `cov-test` hard-fails if missing.
- **Dependencies:** Requires `rules.mk` helper `get-config`; relies on `NAME`, `VERSION`, `COMMIT_ID` from defaults/version includes in parent makefiles; external tools `cov-build`, `curl`, `tar`.
- **Integration role:** Hooks into normal lifecycle by extending `clean` with `cov-clean`, and defining high-level `coverity` target as `cov-file + cov-upload`.
- **Risks:**
  - Token/email exposed in echoed `curl` command.
  - Upload silently skipped when config keys missing (prints file path only), which can mask CI misconfiguration.
  - `clean` side effects broadened globally through included make fragment.
- **Study notes:** Upload payload version is `$(VERSION).1` (hardcoded suffix), description is commit hash; good place to check if Coverity API contract changes.

## `sources/base-system/efivar/src/include/defaults.mk`
- **Purpose:** Central build/install defaults and toolchain flags for efivar, including hardening and host/target split.
- **Important symbols/config:**
  - Install dirs: `PREFIX`, `LIBDIR`, `MANDIR`, `PCDIR`, etc.
  - Toolchain resolution: `CROSS_COMPILE`, `COMPILER`, `CC`, `CCLD`, `HOSTCC`, `HOSTCCLD`.
  - Security/behavior flags via `CPPFLAGS`, `CFLAGS`, `LDFLAGS`, `SOFLAGS`; includes `-Werror`, PIE/RELRO/now, undefined-symbol guards.
  - `HOST_MARCH=-march=native` except `ia64/riscv64/ppc64le`.
  - Metadata: `COMMIT_ID` from `git log`, `NAME=efivar`, `ENABLE_DOCS ?= 1`.
- **Dependencies:** Uses helper macros from `rules.mk` (`set-if-undefined`, `family`, pkg-config helpers). References `gcc.specs` and `TOPDIR`.
- **Integration role:** Acts as baseline policy for all compile/link/install targets across subtree makefiles.
- **Risks:**
  - Aggressive `-Werror` and linker fatal-warning settings may break builds on newer toolchains.
  - `-march=native` for host tools can reduce reproducibility/portability in distributed builds.
  - `COMMIT_ID` fallback to `master` in non-git contexts can degrade traceability.
- **Study notes:** Compiler-family suffix system (`*_GCC`, `*_CLANG`) is key extension point for per-toolchain tuning.

## `sources/base-system/efivar/src/include/deprecated.mk`
- **Purpose:** Backward-compatibility shim mapping legacy lowercase/autotools-style vars to current uppercase vars.
- **Important symbols/config:**
  - Maps `prefix -> PREFIX`, `exec_prefix -> EXEC_PREFIX`, etc., only when uppercase not already set.
  - Build-host compatibility: `CC_FOR_BUILD -> HOSTCC`, `CCLD_FOR_BUILD -> HOSTCCLD`.
- **Dependencies:** Uses GNU Make `origin` checks; intended to be included after defaults so overrides are controlled.
- **Integration role:** Smooths migration for older invocations/scripts without forcing immediate caller changes.
- **Risks:**
  - Hidden override behavior can confuse debugging (value source depends on `origin` state).
  - Marked deprecated; eventual removal can break older downstream packaging scripts.
- **Study notes:** Useful to audit external build callers before cleanup/removal.

## `sources/base-system/efivar/src/include/deps.mk`
- **Purpose:** Dependency-file generation module for C/assembly sources.
- **Important symbols/config:**
  - Includes `version.mk`, `rules.mk`, `defaults.mk`.
  - Pattern rules create `.%.d` using `-MM -MG -MF`; then rewrites `:` to `: |` with `sed`.
  - `deps` target builds dependency files from `SOURCES` excluding headers.
- **Dependencies:** Requires compiler + `sed`; depends on `deps-of` helper from `rules.mk`.
- **Integration role:** Provides a reusable “precompute deps” target (`all : deps`) for subdirs that include this fragment.
- **Risks:**
  - `sed -i` behavior can vary across platforms.
  - `-MG` treats missing headers as generated, potentially hiding include mistakes until later stages.
- **Study notes:** The order-only rewrite (`: |`) indicates intent to avoid rebuild cascades from timestamp-only prerequisite behavior.

## `sources/base-system/efivar/src/include/gcc.specs`
- **Purpose:** GCC specs override enforcing PIE/hardening and linker strictness globally when used via `-specs=...`.
- **Important symbols/config:**
  - `*cc1_options`: injects `-fPIE` by default and `-grecord-gcc-switches`.
  - `*self_spec`: adds `-pie` unless shared/static; static path adds relro/now and no-fatal-warnings linker override.
  - `*link`: adds `--fatal-warnings`, `--no-undefined-version`, `--no-allow-shlib-undefined`, `-z now`, build-id, PIE logic.
- **Dependencies:** Activated from `defaults.mk` via `CFLAGS_GCC` specs inclusion.
- **Integration role:** Hardens all GCC compiles/links consistently, independent of individual target rules.
- **Risks:**
  - Toolchain-version sensitivity; GCC specs internals can be brittle.
  - Can conflict with caller-provided non-PIE/static-link expectations.
- **Study notes:** Central place to inspect if binaries unexpectedly become PIE or linker semantics differ from command-line flags.

## `sources/base-system/efivar/src/include/rules.mk`
- **Purpose:** Core shared make rules/macros for compilation, linking, docs generation, ABI checks, templating, and config helpers.
- **Important symbols/config:**
  - Helper macros: `set-if-undefined`, `family`, `deps-of`, `get-config`, `pkg-config-*`.
  - Pattern rules for objects, executables, shared libs, static binaries, preprocess/asm outputs.
  - ABI tooling targets: `%.abixml` (abidw), `%.abicheck` (abidiff).
  - Template substitution (`substitute-version`) for `.pc/.spec/.map` from `.in`.
- **Dependencies:** External tools `ar`, compiler toolchain, `mandoc`, `abidw`, `abidiff`, `pkg-config`, `sed`, git.
- **Integration role:** Foundational include used by other fragments (`defaults.mk`, `deps.mk`, Coverity/scan integrations) to standardize behavior.
- **Risks:**
  - Many implicit pattern rules increase coupling and may create surprising rule resolution.
  - Link rules include strict linker flags from defaults; failures can surface from transitive deps quickly.
  - ABI check rules depend on optional tools that may be absent in minimal environments.
- **Study notes:** `family` mechanism is the main abstraction for compiler-specific flags across the build system.

## `sources/base-system/efivar/src/include/scan-build.mk`
- **Purpose:** Adds Clang `scan-build` static-analysis targets and cleanup.
- **Important symbols/config:**
  - `SCAN_BUILD` probe for tool presence; `scan-test` errors if unavailable.
  - `scan-build` target runs `clean`, then `$(MAKE) -C src makeguids`, then `scan-build ... CC=clang all`.
  - Output directory fixed as `scan-results`.
- **Dependencies:** Requires `scan-build`, clang toolchain, and `src` submake target `makeguids`.
- **Integration role:** Provides analysis entrypoints (`scan`, `scan-build-all`) parallel to normal build flow.
- **Risks:**
  - Forces `CC=clang`; may diverge from production GCC behavior.
  - `scan-clean : clean` plus explicit cleanup can make analysis runs destructive to prior artifacts.
- **Study notes:** `scan-build-all` is just an alias dependency chain; no separate behavior beyond `scan-build`.

## `sources/base-system/efivar/src/include/version.mk`
- **Purpose:** Single-source version constant for build metadata.
- **Important symbols/config:** `VERSION=39`.
- **Dependencies:** Consumed by multiple includes for defines, package naming, Coverity upload version, and substitution templates.
- **Integration role:** Lightweight shared version anchor across make fragments.
- **Risks:** Manual bump required; drift risk if external packaging/version files are not synchronized.
- **Study notes:** Because `CPPFLAGS` embeds `LIBEFIVAR_VERSION=$(VERSION)`, version changes affect compile-time macros and output artifact naming.

