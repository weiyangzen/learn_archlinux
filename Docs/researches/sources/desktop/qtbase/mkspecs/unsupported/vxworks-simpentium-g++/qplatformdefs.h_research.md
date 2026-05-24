# Research: sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-g++/qplatformdefs.h

Source group: `group-013854-0e0cc0a1d971`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-g++/qmake.conf`

**Purpose**
- Defines a qmake mkspec for building Qt on an **unsupported VxWorks simulator Pentium target** (`simlinux`/`SIMLINUX`) using GNU toolchain naming (`ccpentium`, `c++pentium`).

**Important symbols/configuration**
- `QMAKE_PLATFORM = vxworks`, `DEFINES += VXWORKS`.
- Includes shared baselines:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- Target identity:
  - `VXWORKS_ARCH = simlinux`
  - `VXWORKS_CPU = SIMLINUX`
  - `VXWORKS_ARCH_MUNCH = pentium`
- Compiler flags inject VxWorks kernel/tool macros and VSB config header:
  - `-DCPU=...`, `-DVX_CPU_FAMILY=...`, `-D_WRS_KERNEL`, `-D_VSB_CONFIG_FILE='<../lib/h/config/vsbConfig.h>'`
  - Header search under `$(WIND_BASE)/target/h...`
- Explicitly removes `-fPIC` for shared/static lib flags.
- Shared/app link flags use `-Wl,-Ur` and VxWorks lib path, avoiding normal ELF `-shared`.

**Dependencies**
- Requires VxWorks SDK layout via `WIND_BASE`.
- Depends on qmake include fragments in `mkspecs/common/*`.
- Assumes tool binaries named with `pentium` suffix exist in PATH.

**Integration role**
- Drives qmake-generated Makefiles for this target, shaping all compile/link behavior for Qt modules and apps when this mkspec is selected.

**Risks**
- Marked `unsupported`; likely stale against modern VxWorks/Qt changes.
- Hardcoded SDK include/lib paths and macro contracts can break across VxWorks versions.
- Removing PIC/shared defaults may conflict with components expecting standard shared-object semantics.
- `QMAKE_LIBS_THREAD` and `QMAKE_LIBS_DYNLOAD` empty: features depending on those may fail unless provided elsewhere.

**Study notes**
- Compare with other VxWorks mkspecs to see which settings are simulator-specific vs generic.
- Validate where `-Ur` is required in current toolchain docs.
- Trace inherited defaults from the three included common `.conf` files to understand final effective flags.

---

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-g++/qplatformdefs.h`

**Purpose**
- Adapts Qt’s POSIX/platform macro layer to VxWorks-specific ABI/prototype quirks for this mkspec.

**Important symbols/configuration**
- Includes:
  - `qglobal.h`
  - `qfunctions_vxworks.h`
  - `../../common/posix/qplatformdefs.h` (then overrides selected macros)
- Overrides I/O and FS wrappers:
  - `QT_LSTAT -> QT_STAT`
  - `QT_MKDIR(dir, perm) -> ::mkdir(dir)` (drops `perm`)
  - `QT_READ/QT_WRITE` cast buffer to `char*`
- Socket compatibility:
  - Forces `QT_SOCKLEN_T = int`
  - Wraps `QT_SOCKET_CONNECT` with explicit `sockaddr*` cast
- Uses libc formatting symbols:
  - `QT_SNPRINTF`, `QT_VSNPRINTF`

**Dependencies**
- Relies on prior macro definitions from common POSIX `qplatformdefs.h`.
- Requires VxWorks headers/prototypes (especially socket API behavior referenced in comment).
- Coupled to Qt’s internal platform abstraction expectations in core/network code.

**Integration role**
- Ensures Qt source compiles against VxWorks headers by normalizing function signatures/types used through Qt’s `QT_*` wrappers.

**Risks**
- `QT_SOCKLEN_T=int` may diverge from system headers (`socklen_t` unsigned int), risking warnings or subtle ABI mismatches.
- `QT_MKDIR` ignoring mode argument may affect permission-related assumptions in portable code.
- Buffer casts in `QT_READ/QT_WRITE` reduce type safety and may hide const-correctness issues.

**Study notes**
- Audit call sites relying on `QT_MKDIR` mode semantics.
- Check `qfunctions_vxworks.h` for additional compatibility shims that interact with these overrides.
- Confirm current VxWorks socket prototypes for target version before changing `QT_SOCKLEN_T`.

