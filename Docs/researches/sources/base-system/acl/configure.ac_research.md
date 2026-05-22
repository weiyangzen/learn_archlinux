# Research: sources/base-system/acl/configure.ac

## Purpose
Defines Autoconf/Automake project configuration for ACL 2.3.2: compiler/toolchain checks, feature toggles, gettext setup, libtool versioning input, dependency probes, generated files, and post-config symlink commands.

## Important Symbols / Config
- Project identity: `AC_INIT([acl], [2.3.2], [acl-devel@nongnu.org])`.
- Defaults/paths: `AC_PREFIX_DEFAULT(/usr)`, `AC_CONFIG_AUX_DIR([build-aux])`, `AC_CONFIG_MACRO_DIR([m4])`, `AC_CONFIG_HEADERS([include/config.h])`.
- Build system flags: `AM_INIT_AUTOMAKE([-Wall foreign 1.15 dist-xz subdir-objects])`, `AM_SILENT_RULES([yes])`.
- Compiler/system checks: `AC_PROG_CC`, `AM_PROG_CC_C_O`, `AC_USE_SYSTEM_EXTENSIONS`, `AC_FUNC_GCC_VISIBILITY`, `AC_C_BIGENDIAN`, `AC_SYS_LARGEFILE`, `AM_PROG_AR`, `LT_INIT`.
- i18n: `AM_GNU_GETTEXT_VERSION([0.19.6])`, `AM_GNU_GETTEXT_REQUIRE_VERSION([0.19.8])`, `AM_GNU_GETTEXT([external])`.
- Debug toggle:
  - `--enable-debug` adds `-DDEBUG`.
  - default adds `-DNDEBUG`.
- Libtool revision derivation:
  - Parses semantic version into `LT_REVISION` via `printf "%d%d%02d"`.
  - Enforces strict version shape via `AC_MSG_ERROR` guard.
- Package-specific dependency checks: `AC_PACKAGE_NEED_ATTR_ERROR_H`, `AC_PACKAGE_NEED_GETXATTR_LIBATTR`.
- Post-config commands:
  - Recreate `include/acl` and `include/sys` as symlinks to source `include`.
- Generated outputs: `libacl.pc`, `Makefile`, `po/Makefile.in`.

## Dependencies
- GNU Autotools stack plus Libtool and external gettext.
- Local m4 macros implementing `AC_PACKAGE_NEED_*` checks.
- Assumes semantic `major.minor.patch` versioning for `LT_REVISION` logic.

## Integration Role
- Central build-configuration contract across all modules included by `Makefile.am`.
- Bridges platform capability detection with compile-time flags and install metadata generation.

## Risks
- Version-format guard can hard-fail configure if release naming changes.
- Symlink recreation (`rm -rf` + link) may behave unexpectedly on restricted filesystems or nonstandard packaging environments.
- External gettext dependency can complicate minimal build environments.

## Study Notes
- Contains both portability probes and project policy decisions (debug default off, external gettext).
- `LT_REVISION` auto-derivation is a notable release-engineering convention to keep ABI metadata tied to package version.
