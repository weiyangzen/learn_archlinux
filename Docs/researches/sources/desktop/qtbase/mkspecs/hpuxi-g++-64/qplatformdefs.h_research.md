# Research: sources/desktop/qtbase/mkspecs/hpuxi-g++-64/qplatformdefs.h

Source group: `group-013804-97ff9ccaf131`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/hpuxi-g++-64/qmake.conf`

**Purpose**
- Defines the `qmake` mkspec for building Qt on HP-UX (64-bit) with GCC/G++.
- Establishes compiler, linker, flags, library paths, and platform libraries for this target.

**Important symbols/configuration**
- Platform/toolchain identity:
  - `MAKEFILE_GENERATOR = UNIX`
  - `QMAKE_PLATFORM = hpux`
  - `QMAKE_COMPILER = gcc`
  - `include(../common/unix.conf)`, `load(qt_config)`
- 64-bit ABI and build mode:
  - `QMAKE_CFLAGS = -mlp64`
  - `QMAKE_LFLAGS = -mlp64 -Wl,+s`
- Thread feature macros/flags:
  - C: `QMAKE_CFLAGS_THREAD = -D_POSIX_C_SOURCE=199506L -D_HPUX_SOURCE`
  - C++: `QMAKE_CXXFLAGS_THREAD = -D_POSIX_C_SOURCE=199506L`
  - Link: `QMAKE_LFLAGS_THREAD = -lpthread`, `QMAKE_LIBS_THREAD = -lpthread`
- Shared lib/linker behavior:
  - `QMAKE_LFLAGS_SHLIB = -fPIC -shared`
  - SONAME: `QMAKE_LFLAGS_SONAME = -Wl,+h,`
  - RPATH: `QMAKE_LFLAGS_RPATH = -Wl,+b,`
  - No undefined symbols: `QMAKE_LFLAGS_NOUNDEF = -Wl,+noallowunsats`
- Hardcoded system paths:
  - Core libs: `/usr/lib/hpux64`
  - X11/OpenGL include/lib directories under `/usr/include/X11R6`, `/usr/lib/hpux64/X11R6`, `/opt/graphics/OpenGL/...`

**Dependencies**
- External tools: `gcc`, `g++`, `flex`, `yacc`, `ar`, `nm`, `objcopy`.
- System libs: `-lm`, `-ldl`, `-lXext -lX11`, `-lGL`, `-lpthread`, `-ly`.
- Depends on inherited defaults from `../common/unix.conf` and Qt feature selection via `qt_config`.

**Integration role**
- Acts as the build contract when this mkspec is selected; `qmake` expands these variables into compile/link commands for all Qt modules and apps on this platform.

**Risks**
- Hardcoded HP-UX/X11/OpenGL paths may be wrong on nonstandard installs.
- Mixed macro strategy (`_HPUX_SOURCE` present in some contexts, not all thread flags) can create subtle header/API exposure differences between C and C++ units.
- HP-UX-specific linker flags (`+h`, `+b`, `+noallowunsats`) are toolchain-sensitive; portability is low.

**Study notes**
- Verify interaction of `_POSIX_C_SOURCE=199506L` and `_HPUX_SOURCE` against HP-UX pthread/header requirements.
- Confirm ABI consistency (`-mlp64`) across all third-party libs used by downstream projects.


### FILE: `sources/desktop/qtbase/mkspecs/hpuxi-g++-64/qplatformdefs.h`

**Purpose**
- Provides HP-UX-specific Qt platform definitions and POSIX type/feature adjustments for this mkspec.

**Important symbols/configuration**
- Base include chain:
  - Includes `qglobal.h`, then many POSIX/system headers, then `../common/posix/qplatformdefs.h`.
- Feature/type overrides after common POSIX defs:
  - `#define QT_USE_XOPEN_LFS_EXTENSIONS`
  - `#define QT_NO_READDIR64`
  - `#undef QT_OPEN_LARGEFILE` then `#define QT_OPEN_LARGEFILE 0`
  - `#undef QT_SOCKLEN_T` then `#define QT_SOCKLEN_T int`
- Thread macro:
  - `#define _REENTRANT` appears after including `<pthread.h>`.

**Dependencies**
- Qt core header: `qglobal.h`.
- HP-UX/POSIX headers: `unistd.h`, `pthread.h`, `dirent.h`, networking/socket and IPC headers, `dlfcn.h`, etc.
- Shared POSIX baseline from `../common/posix/qplatformdefs.h`.

**Integration role**
- Normalizes platform API and type expectations for Qt source on HP-UX; included as part of Qt’s platform abstraction layer during compilation with this mkspec.

**Risks**
- `_REENTRANT` is defined after `<pthread.h>` include, so it may be too late to affect conditional declarations in earlier headers.
- `QT_OPEN_LARGEFILE = 0` plus `QT_NO_READDIR64` can limit large-file behavior and 64-bit directory API usage.
- Forcing `QT_SOCKLEN_T` to `int` may conflict with system typedefs on some toolchain/header revisions.

**Study notes**
- Check whether thread-safety/feature macros are already guaranteed via compiler flags (`qmake.conf`) to compensate for header-order issues.
- Validate large-file expectations in modules that may assume modern `off_t`/`readdir64` behavior.

