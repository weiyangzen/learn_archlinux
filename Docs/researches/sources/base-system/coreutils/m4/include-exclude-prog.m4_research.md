# Research: sources/base-system/coreutils/m4/include-exclude-prog.m4

Source group: `group-001150-e6e20ba10a88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/coreutils/m4/check-decl.m4`

- **Purpose**: Defines `gl_CHECK_DECLS`, a shared autoconf wrapper that probes whether key account/TTY-related functions are *declared* by system headers.
- **Important symbols/config**:
  - `AC_CHECK_HEADERS_ONCE([grp.h pwd.h])`
  - Local `headers` block with conditional includes gated by `HAVE_GRP_H` / `HAVE_PWD_H`
  - `AC_CHECK_DECLS([getgrgid, getpwuid, ttyname], ..., $headers)`
  - `AC_CHECK_DECLS_ONCE([geteuid getlogin getuid])`
- **Dependencies**: Autoconf macros (`AC_DEFUN`, `AC_CHECK_HEADERS_ONCE`, `AC_CHECK_DECLS*`), system headers (`sys/types.h`, `unistd.h`, optionally `grp.h`, `pwd.h`).
- **Integration role**: Feeds configure-time `HAVE_DECL_*` style results used by portable runtime code paths in coreutils/gnulib.
- **Risks**:
  - Declaration checks are header-set sensitive; missing/incorrect include ordering can cause false negatives.
  - Platform headers with nonstandard guards may still hide declarations.
- **Study notes**: Compare generated `config.h`/`config.log` for declaration outcomes; this macro is intentionally isolated for reuse across packages.

---

### `sources/base-system/coreutils/m4/include-exclude-prog.m4`

- **Purpose**: Implements configure-time program install list mutation (opt-in/opt-out binaries) via `--enable-install-program` and `--enable-no-install-program`.
- **Important symbols/config**:
  - `gl_ADD_PROG(var, prog)`: append helper for space-separated list variables.
  - `gl_REMOVE_PROG(var, prog)`: removes one program token from list.
  - `gl_INCLUDE_EXCLUDE_PROG(var, default_no_install_csv)`:
    - Parses CLI options with `AC_ARG_ENABLE`.
    - Normalizes comma lists to spaces (`tr -s , ' '`).
    - Errors on include+exclude conflict.
    - Warns on redundant/invalid requests.
- **Dependencies**: Shell text utilities (`sed`, `tr`), autoconf messaging/options macros.
- **Integration role**: Drives final build/install program set and associated manpage install behavior from user configure flags.
- **Risks**:
  - Token-list manipulation is whitespace-sensitive and shell-fragile.
  - `gl_REMOVE_PROG` uses command substitution pipeline; unusual program names (spaces/shell metacharacters) are not supported.
- **Study notes**: Validate behavior with conflicting flags and defaults to confirm expected warnings/errors in `configure` output.

---

### `sources/base-system/coreutils/m4/jm-macros.m4`

- **Purpose**: Central coreutils configure macro bundle (`coreutils_MACROS`) plus foundational header/type checks (`gl_CHECK_ALL_HEADERS`, `gl_CHECK_ALL_TYPES`).
- **Important symbols/config**:
  - `coreutils_MACROS` orchestrates:
    - tool discovery (`HELP2MAN`)
    - prerequisite chains (`gl_CHECK_ALL_TYPES`, `gl_CHECK_DECLS`, `gl_PREREQ`, `AC_FUNC_FSEEKO`)
    - portability/feature defines (`ARGMATCH_DIE`, `GNULIB_NO_VLA`, `HAVE_INOTIFY`, `HAVE_CAP`, `HAVE_FPSETPREC`, `TTY_GROUP_NAME`)
    - function probes (`AC_CHECK_FUNCS*`, Android-specific `gl_CHECK_FUNCS_ANDROID([syncfs], ...)`)
    - optional libcap handling with `--disable-libcap`
    - `SEQ_LIBM` link test loop for `-lm`
  - `gl_CHECK_ALL_HEADERS`: one-shot checks for many OS-specific headers.
  - `gl_CHECK_ALL_TYPES`: endianness, inline/volatile, `struct stat` members, fallback typedef defines for portability.
- **Dependencies**: Heavy autoconf/automake + gnulib macro ecosystem; optional libraries (`libselinux`, `libcap`, sometimes `libm`).
- **Integration role**: Primary configure-time feature matrix for coreutils compilation flags, conditional code, and link libraries.
- **Risks**:
  - Large macro surface means order/`AC_REQUIRE` interactions are critical.
  - Optional library logic can fail hard when user forces `--enable` and deps are missing.
  - Platform/compiler drift may invalidate historical assumptions (e.g., old FreeBSD precision logic).
- **Study notes**: Map each `AC_DEFINE`/`AC_SUBST` to consumers in `src/` and `lib/`; inspect `configure.ac` call order to understand dependency graph.

---

### `sources/base-system/coreutils/m4/prereq.m4`

- **Purpose**: Defines `gl_PREREQ`, a compact prerequisite aggregator for coreutils `lib/` code.
- **Important symbols/config**:
  - `m4_pattern_forbid([^gl_[ABCDEFGHIJKLMNOPQRSTUVXYZ]])` enforces macro namespace discipline.
  - `gl_PREREQ` requires:
    - `gl_FUNC_NONREENTRANT_EUIDACCESS`
    - `gl_FUNC_XATTR`
  - Notes explicitly that gnulib module listing is handled elsewhere (`bootstrap.conf`).
- **Dependencies**: gnulib-provided macros and autoconf `AC_REQUIRE`.
- **Integration role**: Ensures selected portability/runtime support checks are available before building affected library sources.
- **Risks**:
  - Hidden coupling to gnulib module availability; if bootstrap inputs drift, `AC_REQUIRE` resolution can break.
- **Study notes**: Cross-check against `bootstrap.conf` and generated `m4/` imports to verify these required macros are present.

---

### `sources/base-system/coreutils/m4/stat-prog.m4`

- **Purpose**: `cu_PREREQ_STAT_PROG` captures configure prerequisites and struct-shape detection logic needed by `src/stat.c`.
- **Important symbols/config**:
  - Requires filesystem usage/type helpers: `gl_FSUSAGE`, `gl_FSTYPENAME`.
  - Header probes for platform-specific fs APIs (`sys/vfs.h`, `sys/mount.h`, `nfs/*`, `OS.h`, etc.).
  - Builds `statvfs_includes` and `statfs_includes` blocks for targeted member checks.
  - Conditional selection logic aligned with `USE_STATVFS` in `src/stat.c` (explicit sync comment).
  - Detects members like `f_basetype`, `f_fstypename`, `f_type`, `f_namemax`.
  - Compile tests detect whether `f_fsid` is integer, defining:
    - `STRUCT_STATVFS_F_FSID_IS_INTEGER` or
    - `STRUCT_STATFS_F_FSID_IS_INTEGER`.
- **Dependencies**: Autoconf compile/member checks, prior cache vars like `fu_cv_sys_stat_statvfs*`, many OS filesystem headers.
- **Integration role**: Determines which filesystem-stat structure/API flavor and fields `stat` utility can safely use on target platform.
- **Risks**:
  - Complex platform branching can regress if `src/stat.c` logic diverges from this macro.
  - Cache-variable assumptions (`fu_cv_*`) require upstream checks to run correctly.
  - Legacy OS header combinations may produce brittle compile-test outcomes.
- **Study notes**: Review `src/stat.c` conditional blocks against this macro’s decision tree; treat the “keep in sync” comment as a maintenance hotspot.

