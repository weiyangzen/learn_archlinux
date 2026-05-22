# Research: `sources/base-system/bash/support/shobj-conf`

## Purpose
Generates platform-specific shell variable assignments describing how to build shared objects/libraries loadable by Bash (`enable -f`).

## Important Symbols / Config
- Inputs: `-c host_cpu`, `-o host_os`, `-v host_vendor`, optional `-C` compiler.
- Core emitted variables:
- `SHOBJ_CC`, `SHOBJ_CFLAGS`, `SHOBJ_LD`, `SHOBJ_LDFLAGS`, `SHOBJ_XLDFLAGS`, `SHOBJ_LIBS`
- `SHLIB_XLDFLAGS`, `SHLIB_LIBS`, `SHLIB_DOT`, `SHLIB_LIBPREF`, `SHLIB_LIBSUFF`, `SHLIB_LIBVERSION`, `SHLIB_DLLVERSION`
- Status flags: `SHOBJ_STATUS`, `SHLIB_STATUS`.
- Massive `case` matrix covers Linux, BSDs, Solaris, AIX, HP-UX, Darwin, Cygwin/MSYS/MinGW, SCO, SysV variants, etc.

## Dependencies
- Shell builtins and host tools (`uname`, compiler/linker behavior, sometimes `gcc -print-prog-name=ld`, `grep`).
- Build-system substitution downstream (typically configure/Makefile consumption).

## Integration Role
This is the portability decision table for Bash loadable builtins. Configure invokes it to map host triples to viable shared-object flags and naming conventions.

## Risks
- Many legacy/untested branches are explicitly marked or effectively unverified.
- Platform/linker drift can break assumptions (soname flags, PIC flags, loader semantics).
- Hardcoded heuristics for toolchain/linker detection can become stale.

## Study Notes
- Linux/*BSD/GNU paths converge on GCC + `-fPIC`/`-shared` style defaults.
- Windows-like targets set DLL naming/prefix details and import-lib flags.
- Unsupported hosts still emit structured status fields, enabling controlled fallback behavior.
