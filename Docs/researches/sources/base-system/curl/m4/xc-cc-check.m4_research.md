# Research: sources/base-system/curl/m4/xc-cc-check.m4

Source group: `group-001357-179d33a254e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/m4/xc-cc-check.m4`

- **Purpose**
  - Wraps compiler/preprocessor discovery (`AC_PROG_CC`, `AC_PROG_CPP`, etc.) with guard logic so key build vars are validated and then restored.
- **Important symbols/config**
  - Private: `_XC_PROG_CC_PREAMBLE`, `_XC_PROG_CC`, `_XC_PROG_CC_POSTLUDE`.
  - Public: `XC_CHECK_PROG_CC`.
  - Saves/restores `IFS`, `LIBS`, `CFLAGS`, `LDFLAGS`, `CPPFLAGS`; re-`AC_SUBST`s `CC`, `CPP`, and flags.
  - Enforces ordering via many `AC_BEFORE` constraints.
- **Dependencies**
  - Requires `XC_CHECK_BUILD_FLAGS`, `AC_PROG_INSTALL`, `AC_PROG_CC`, `AM_PROG_CC_C_O`, `AC_PROG_CPP`.
- **Integration role**
  - Centralizes “safe CC/CPP detection” so downstream configure logic sees stable flag variables and consistent substitution.
- **Risks**
  - Restoring vars can hide side effects expected by unusual third-party macros.
  - Strict macro ordering may conflict with custom `configure.ac` sequencing.
- **Study notes**
  - Compare behavior with plain `AC_PROG_CC` flow to see exactly which variable mutations are neutralized.

## `sources/base-system/curl/m4/xc-lt-iface.m4`

- **Purpose**
  - Provides a version-tolerant libtool integration layer that normalizes shared/static/PIC behavior and exposes final decisions in `xc_lt_*` variables.
- **Important symbols/config**
  - Public: `XC_LIBTOOL`.
  - Core phases: `_XC_LIBTOOL_PREAMBLE` (policy setup), `_XC_LIBTOOL_BODY` (`LT_INIT` or legacy libtool path), `_XC_LIBTOOL_POSTLUDE` (derived checks).
  - Output vars include: `xc_lt_build_shared`, `xc_lt_build_static`, `xc_lt_shlib_use_version_info`, `xc_lt_shlib_use_no_undefined`, `xc_lt_shlib_use_mimpure_text`, PIC/single-version flags.
  - Host-specific policy branches for `os2`, `aix`, `cygwin`, `mingw`, `solaris2`, `linux/freebsd/midnightbsd`, CPU `x86_64/amd64/ia64`.
- **Dependencies**
  - Requires `XC_CHECK_PATH_SEPARATOR`, `AC_CANONICAL_HOST`, `AC_PROG_CC`; uses `LT_INIT` or `AC_PROG_LIBTOOL` + `AC_LIBTOOL_WIN32_DLL`.
- **Integration role**
  - Acts as stable abstraction over libtool/autoconf version drift; consumers can key decisions off `xc_lt_*` instead of raw libtool internals.
- **Risks**
  - Hardcoded OS/CPU heuristics may age poorly for newer platforms/toolchains.
  - Undefining `LT_INIT`/`AC_PROG_LIBTOOL` macros after use is powerful but can surprise later macro code if reused.
- **Study notes**
  - Track where `xc_lt_*` vars are consumed in make/lib build rules; that reveals real packaging/linking impact.

## `sources/base-system/curl/m4/xc-val-flgs.m4`

- **Purpose**
  - Validates user/build flag-variable hygiene (`LIBS`, `LDFLAGS`, `CPPFLAGS`, `CFLAGS`) and emits targeted guidance when flags are misplaced.
- **Important symbols/config**
  - Private checkers: `_XC_CHECK_VAR_LIBS`, `_XC_CHECK_VAR_LDFLAGS`, `_XC_CHECK_VAR_CPPFLAGS`, `_XC_CHECK_VAR_CFLAGS`.
  - Public:
    - `XC_CHECK_USER_FLAGS`: early, **fatal** on errors.
    - `XC_CHECK_BUILD_FLAGS`: later, **warn-only** on errors.
  - Detects misuse patterns like `-D/-U/-I` in wrong vars, libraries in non-`LIBS`, rpath/library-path in wrong vars.
- **Dependencies**
  - `XC_CHECK_USER_FLAGS` must run before `XC_CHECK_PROG_CC` (`AC_BEFORE`).
- **Integration role**
  - Enforces canonical separation of compile/preprocess/link inputs, reducing subtle configure/build failures.
- **Risks**
  - Splitting on shell words means quoted/complex flags may be interpreted bluntly.
  - Policy is strict; unconventional but functional flag setups are blocked in user-check mode.
- **Study notes**
  - Good reference for expected flag ownership in this build system; useful when debugging user env overrides.

## `sources/base-system/curl/m4/zz40-xc-ovr.m4`

- **Purpose**
  - Defines an early configure preamble and overrides autoconf/libtool path-separator internals to force consistent bootstrap behavior across tool versions.
- **Important symbols/config**
  - Version markers: `XC_CONFIGURE_PREAMBLE_VER_MAJOR/MINOR`.
  - Public: `XC_CONFIGURE_PREAMBLE`, `XC_CHECK_PATH_SEPARATOR`.
  - Preamble sets:
    - deterministic shell env (`IFS`, `LANG`, `LC_ALL`, `LANGUAGE`),
    - checks for required commands/utilities (`echo`, `test`, `expr`, `sed`, `grep`, `tr`, `wc`, `cat`),
    - auto-detects `PATH_SEPARATOR` (`:` vs `;`) with user override support.
  - Macro overrides: `_AS_PATH_SEPARATOR_PREPARE`, `_AC_INIT_PREPARE_FS_SEPARATORS`, `_LT_AC_LIBTOOL_SYS_PATH_SEPARATOR`.
- **Dependencies**
  - Heavy `AC_BEFORE`/`AC_REQUIRE` choreography to run before common tool-discovery and libtool/automake init macros.
- **Integration role**
  - Establishes a portable “bootstrap floor” before normal autoconf probes, then verifies separator consistency later.
- **Risks**
  - Overriding upstream internals can break with future autoconf/libtool macro changes.
  - Forcing `LANG/LC_ALL/LANGUAGE=C` may mask locale-specific behavior some environments expect.
- **Study notes**
  - Key file for understanding why configure ordering is strict in this tree; read first when diagnosing early configure aborts.

## `sources/base-system/curl/m4/zz50-xc-ovr.m4`

- **Purpose**
  - Overrides specific libtool language-config macros to no-ops, avoiding unnecessary C++/Fortran/GCJ probing in C-only builds.
- **Important symbols/config**
  - Redefines to `:`:
    - `AC_LIBTOOL_LANG_CXX_CONFIG`
    - `AC_LIBTOOL_LANG_F77_CONFIG`
    - `AC_LIBTOOL_LANG_GCJ_CONFIG`
  - Public helper `XC_OVR_ZZ50` enforces visibility before `AC_PROG_LIBTOOL`.
- **Dependencies**
  - Depends on libtool macro names existing (`m4_ifdef` guards make this conditional/safe).
- **Integration role**
  - Reduces configure script size/time and prevents irrelevant language detection noise.
- **Risks**
  - If project later needs non-C libtool support, these overrides silently suppress required setup.
  - Coupled to libtool 1.5-era macro naming; effectiveness depends on macro compatibility.
- **Study notes**
  - This is a performance/minimization override; revisit if language scope expands beyond C.

