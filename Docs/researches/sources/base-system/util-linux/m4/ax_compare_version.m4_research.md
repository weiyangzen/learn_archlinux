# Research: sources/base-system/util-linux/m4/ax_compare_version.m4

Source group: `group-009279-49c6c30a8b09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/util-linux/m4/ax_check_vscript.m4`
- **Purpose:** Detect linker support for shared-library version scripts and expose usable flags/conditions to Automake.
- **Important symbols/config:**
  - `_AX_CHECK_VSCRIPT(flag, global-sym, action-if-link-succeeds, [junk-file])` does compile/link probe with generated `conftest.map`.
  - `AX_CHECK_VSCRIPT` defines `--disable-symvers`, cache var `ax_cv_check_vscript_flag`, output `VSCRIPT_LDFLAGS`.
  - Automake conditionals: `HAVE_VSCRIPT`, `HAVE_VSCRIPT_COMPLEX`.
- **Dependencies:** Autoconf (`AC_LINK_IFELSE`, `AC_CACHE_CHECK`, `AC_ARG_ENABLE`), Automake (`AM_CONDITIONAL`), linker behavior (`--version-script` vs `-M`).
- **Integration role:** Lets util-linux selectively enable symbol visibility/versioning in `Makefile.am` without hardcoding linker dialect.
- **Risks:** False positives around `-M` are explicitly guarded, but platform-specific linker quirks can still affect detection; relies on link-time probes, not runtime validation.
- **Study notes:** Good example of two-phase capability detection: first “basic support”, then “complex wildcard support”.

## `sources/base-system/util-linux/m4/ax_compare_version.m4`
- **Purpose:** Provide robust version-string comparison in configure logic.
- **Important symbols/config:**
  - `AX_COMPARE_VERSION(A, OP, B, [if-true], [if-false])`.
  - Supports `eq/ne/le/ge/lt/gt` and scoped equality (`eq0`, `eqN`, `ne0`, `neN`).
  - Result exposed in shell var `ax_compare_version=true|false`.
- **Dependencies:** Requires `AC_PROG_AWK`; uses `sed`, `sort`, shell tests, m4 branching (`m4_case`, `m4_bmatch`).
- **Integration role:** Central utility macro for feature gating based on tool/library/kernel version comparisons in configure scripts.
- **Risks:** Normalization strips non-digits and zero-pads 4-digit chunks; unusual version formats may compare unexpectedly. External tool behavior (`sort` collation) can matter.
- **Study notes:** Macro optimizes generated configure code by expanding only needed operator branches at autoconf time.

## `sources/base-system/util-linux/m4/compiler.m4`
- **Purpose:** Add warning flags only when the compiler/preprocessor accepts them.
- **Important symbols/config:**
  - `UL_AS_VAR_APPEND` compatibility shim for older Autoconf.
  - `UL_WARN_ADD(option[, var])` probes with `-Werror` and appends to `WARN_CFLAGS` (or custom var).
- **Dependencies:** Autoconf language state (`AC_LANG_WERROR`, `AC_PREPROC_IFELSE`), CPPFLAGS mutation, cache vars (`ul_cv_warn_*`).
- **Integration role:** Keeps warning policy strict but portable across compilers by feature-probing each warning flag.
- **Risks:** Probe is preprocessor-based, so compile-time acceptance may still differ for some flags; cache key includes raw option text (special chars can be awkward).
- **Study notes:** Shows safe pattern for temporarily forcing `Werror` and restoring prior language-specific state.

## `sources/base-system/util-linux/m4/gtk-doc.m4`
- **Purpose:** Optional gtk-doc documentation build integration.
- **Important symbols/config:**
  - `GTK_DOC_CHECK([min-version])`.
  - Options: `--with-html-dir=PATH`, `--enable-gtk-doc`.
  - Outputs `HTML_DIR`, `GTKDOC_CHECK`; conditionals `ENABLE_GTK_DOC`, `GTK_DOC_USE_LIBTOOL`.
- **Dependencies:** `PKG_CHECK_EXISTS` from `pkg.m4`, `AC_PATH_PROGS`, libtool ordering (`AC_BEFORE`).
- **Integration role:** Hooks documentation generation into configure/automake only when explicitly enabled and dependencies exist.
- **Risks:** Enabling docs hard-fails when gtk-doc missing/too old; relies on pkg-config metadata correctness.
- **Study notes:** Straightforward “opt-in feature with hard dependency enforcement” pattern.

## `sources/base-system/util-linux/m4/pkg.m4`
- **Purpose:** Canonical pkg-config macro suite for dependency discovery and flag extraction.
- **Important symbols/config:**
  - Core: `PKG_PROG_PKG_CONFIG`, `PKG_CHECK_EXISTS`, `PKG_CHECK_MODULES`, `PKG_CHECK_MODULES_STATIC`.
  - Install dir helpers: `PKG_INSTALLDIR`, `PKG_NOARCH_INSTALLDIR`.
  - Extra helpers: `PKG_CHECK_VAR`, `PKG_WITH_MODULES`, `PKG_HAVE_WITH_MODULES`, `PKG_HAVE_DEFINE_WITH_MODULES`, `PKG_PREREQ`.
- **Dependencies:** pkg-config executable, Autoconf macros, environment overrides (`PKG_CONFIG`, `*_CFLAGS`, `*_LIBS`, `PKG_CONFIG_PATH`, `PKG_CONFIG_LIBDIR`).
- **Integration role:** Foundation for most third-party dependency checks across the build system; standardizes failure diagnostics and override pathways.
- **Risks:** First `AC_REQUIRE` expansion order can surprise if macros are conditionally executed; static mode (`--static`) may pull many transitive libs and break on incomplete `.pc` files.
- **Study notes:** This is upstream pkg.m4 (serial 12); behavior is widely known and should be treated as shared infrastructure.

## `sources/base-system/util-linux/m4/tls.m4`
- **Purpose:** Detect whether target toolchain/libc support `__thread` TLS safely.
- **Important symbols/config:**
  - `AX_CHECK_TLS`; option `--disable-tls`.
  - Cache var `ax_cv_have_tls`; defines `HAVE_TLS` when enabled and supported.
  - Includes dynamic, static, pthread cross-thread address checks; cross-compile fallback with link-only tests.
- **Dependencies:** `AC_CANONICAL_HOST`, compile/link/run probes, `pthread` availability (`-pthread`/`-lpthread` attempts), host pattern handling for shared checks on Linux.
- **Integration role:** Controls whether util-linux can compile code paths relying on thread-local storage.
- **Risks:** Runtime checks are skipped/limited in cross-compiling; false positives possible when link succeeds but runtime semantics differ on target.
- **Study notes:** Stronger-than-usual TLS detection because it validates thread-local instance separation, not just syntax acceptance.

## `sources/base-system/util-linux/m4/ul.m4`
- **Purpose:** Project-specific macro toolbox for feature toggles, platform gating, syscall fallback handling, and library/program detection.
- **Important symbols/config:**
  - Compatibility defs: `m4_ifblank`, `m4_ifnblank`.
  - Dependency checks/utilities: `UL_PKG_STATIC`, `UL_CHECK_LIB`, `UL_NCURSES_CHECK`, `UL_TINFO_CHECK`.
  - Build gating family: `UL_BUILD_INIT`, `UL_DEFAULT_ENABLE`, `UL_ENABLE_ALIAS`, `UL_REQUIRES_*`, `UL_CONFLICTS_BUILD`, `UL_REQUIRES_BUILD`.
  - Arch/syscall helpers: `UL_SET_ARCH`, `UL_REQUIRES_ARCH`, `UL_EXCLUDE_ARCH`, `UL_CHECK_SYSCALL`, `UL_REQUIRES_SYSCALL_CHECK`.
  - LIBS stack helpers: `UL_SET_LIBS`, `UL_RESTORE_LIBS`.
- **Dependencies:** Autoconf/Automake core macros, host canonicalization, pkg-config macros, libc/kernel syscall headers.
- **Integration role:** Encodes util-linux policy for `enable/check/yes/no` feature semantics and portability decisions in one reusable macro layer.
- **Risks:** Heavy reliance on convention-driven variable names (`enable_*`, `build_*`, `have_*`) means misuse can silently mis-gate features; macro metaprogramming complexity raises maintenance cost.
- **Study notes:** Key file for understanding util-linux configure flow; many feature decisions are declarative wrappers around these macros.

## `sources/base-system/util-linux/m4/year2038.m4`
- **Purpose:** Probe and enable 64-bit-capable `time_t` (post-2038 timestamps), with optional strict recommendation mode.
- **Important symbols/config:**
  - Internal probes: `_AC_SYS_YEAR2038_TEST_CODE`, `_AC_SYS_YEAR2038_OPTIONS`, `_AC_SYS_YEAR2038_PROBE`, `_AC_SYS_YEAR2038_ENABLE`.
  - Public macros: `AC_SYS_YEAR2038`, `AC_SYS_YEAR2038_RECOMMENDED`.
  - util-linux hook: `UL_YEAR2038_INIT`.
  - Configure switch wiring: `--enable/--disable-year2038` (mode depends on macro use site).
- **Dependencies:** `AC_SYS_LARGEFILE`, compile probes with different CPPFLAGS (`-D_TIME_BITS=64`, MinGW compat defines), optional runtime sanity via `touch`/`ls` when not cross-compiling.
- **Integration role:** Centralizes Y2038 readiness decisions and required preprocessor defines before compilation.
- **Risks:** Cross-compiling cannot fully runtime-validate behavior; probe checks representability of `time_t` but not full libc time API correctness.
- **Study notes:** Contains explicit failure paths for forced 32-bit `time_t` configurations and clear user guidance to override via `--disable-year2038` when intentional.

