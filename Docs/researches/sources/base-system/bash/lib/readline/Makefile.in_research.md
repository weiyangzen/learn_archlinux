# Research: sources/base-system/bash/lib/readline/Makefile.in

## Purpose
Autoconf-substituted build recipe for Bash’s in-tree Readline and History static libraries (`libreadline.a`, `libhistory.a`).

## Important Symbols / Config
- Toolchain vars: `CC`, `AR`, `RANLIB`, `CFLAGS`, `CPPFLAGS`, `DEFS`, `LOCAL_DEFS`, `INCLUDES`.
- Targets:
  - `all`: builds `libreadline.a` and `libhistory.a`.
  - `documentation`: delegates to `doc/Makefile`.
  - `install`/`uninstall`: intentionally print "should not be installed" (in-tree copy is non-installable).
- Core source sets:
  - `CSOURCES`, `HSOURCES`, `OBJECTS`, `HISTOBJ`, `COLORSOBJ`, `TILDEOBJ`.
- Special compile rule:
  - `tilde.o` built with `-DREADLINE_LIBRARY` to align behavior when shared with Bash.
- Includes detailed dependency lines for most `.o` files.

## Dependencies
- Consumes `@...@` substitutions from configure.
- Depends on generated `${BUILD_DIR}/config.h` and many internal headers (`rlprivate.h`, `xmalloc.h`, `rlmbutil.h`, etc.).
- Ties into documentation subtree (`doc`).

## Integration Role
Defines how this subtree is built inside Bash, including feature toggles from configure and static library composition used by the parent project.

## Risks
- Manual dependency section can drift from real includes and cause stale/incremental build issues.
- In-tree non-install policy can surprise packagers expecting standalone Readline installability.
- Wrong `CCFLAGS` composition can silently alter ABI/behavior across platforms.

## Study Notes
- `colors.c`/`parse-colors.c` are first-class objects in Readline build here.
- `compat.c` remains part of default object list for legacy API aliases.
- Good index for source-to-object integration mapping.
