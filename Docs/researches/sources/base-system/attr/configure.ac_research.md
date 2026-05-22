# Research: sources/base-system/attr/configure.ac

## Purpose
Primary autoconf specification for attr 2.5.2: detects platform/toolchain features, configures build options, and emits generated build files.

## Important Symbols / Config
- Project identity and policy:
  - `AC_INIT([attr], [2.5.2], [acl-devel@nongnu.org])`
  - `AC_PREFIX_DEFAULT(/usr)`
  - `AM_INIT_AUTOMAKE([-Wall foreign 1.15 dist-xz subdir-objects])`
- Toolchain/platform setup:
  - `AC_CANONICAL_HOST`, `AC_PROG_CC`, `AM_PROG_CC_C_O`, `AM_PROG_AR`, `LT_INIT`
  - `AC_USE_SYSTEM_EXTENSIONS`, `AC_SYS_LARGEFILE`, `AC_FUNC_GCC_VISIBILITY`
- Gettext integration:
  - `AM_GNU_GETTEXT_VERSION([0.18.2])`
  - `AM_GNU_GETTEXT([external])`
- Debug toggle:
  - `--enable-debug` adds `-DDEBUG`; default path adds `-DNDEBUG`.
- Libtool revision derivation:
  - Parses `PACKAGE_VERSION` as `major.minor.patch`.
  - Computes `LT_REVISION=$(printf "%d%d%02d" "$1" "$2" "$3")`.
  - Hard errors if version format constraints fail.
- OS conditionals:
  - Detects `linux*` host and sets `AM_CONDITIONAL([OS_LINUX], ...)`.
- Compiler capability probe:
  - Checks support for `__attribute__((__symver__(...)))` and defines `HAVE_SYMVER_ATTRIBUTE` when available.
- Configure outputs:
  - `AC_CONFIG_HEADERS([include/config.h])`
  - `AC_CONFIG_FILES([libattr.pc Makefile po/Makefile.in])`
  - Custom `AC_CONFIG_COMMANDS([include/attr], ...)` replacing `include/attr` with symlink to source include dir.

## Dependencies
- Autoconf/automake/libtool/gettext macro ecosystem (`m4` macros, `build-aux`).
- C compiler with feature checks used for conditional symbol versioning support.
- Generated outputs consumed by make and pkg-config.

## Integration Role
Defines project-wide configuration contract for all subcomponents (`libattr`, tools, docs, translations), including ABI/versioning behavior and feature toggles.

## Risks
- Strict version parsing for `LT_REVISION` can break configure if version string format changes.
- Symlink rewrite of `include/attr` may fail on constrained filesystems or unusual build environments.
- External gettext dependency introduces host-toolchain sensitivity.
- `-DNDEBUG` default disables assertions unless debug is explicitly enabled.

## Study Notes
- Symbol-version attribute support is probed at configure time; downstream ABI/export behavior can differ by compiler.
- Linux conditional exists, but file keeps portability scaffolding for other Unix-like hosts.
