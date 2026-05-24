# Research: sources/desktop/qtbase/mkspecs/aix-g++/qplatformdefs.h

Source group: `group-013730-f55486622ff4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/aix-g++/qmake.conf`

**Purpose**  
Defines the qmake toolchain/platform spec for building Qt on AIX with GCC (`aix-g++` mkspec).

**Important symbols/configuration**  
- Platform/generator: `MAKEFILE_GENERATOR = UNIX`, `QMAKE_PLATFORM = aix`.
- Base inheritance: `include(../common/unix.conf)`.
- Compiler selection: `QMAKE_COMPILER = gcc`, `QMAKE_CC = gcc`, `QMAKE_CXX = g++`.
- C/C++ flags:
  - Architecture/threading: `-mpowerpc`, `-D_THREAD_SAFE`.
  - Build modes: `-O2` (release), `-g` (debug).
  - Warnings: `-Wall -W` on, `-w` off.
  - Dependency gen: `-M`.
- Parser tools: `flex`, `yacc` with `QMAKE_YACCFLAGS = -d`.
- X11/OpenGL include/lib roots hardcoded to `/usr/X11R6/...`.
- Linking:
  - Shared libs/plugins: `QMAKE_LFLAGS_SHLIB = -shared`, plugin reuses this.
  - Thread link search path: `-L/usr/lib/threads`.
  - `QMAKE_AIX_SHLIB = 1` marks AIX shared-library behavior.
- Libraries:
  - Dynamic loading: `-ldl`.
  - X11: `-lXext -lX11 -lm`.
  - OpenGL: `-lGL`.
  - Threads: `-lpthreads`.
- Binutils/tools: `ar cqs`, `objcopy`, `nm -P`.
- Ends with `load(qt_config)` to merge broader Qt build configuration.

**Dependencies**  
- Depends on qmake common spec: `../common/unix.conf`.
- Expects AIX GCC toolchain and Unix build tools (`gcc/g++`, `ar`, `nm`, `flex`, `yacc`).
- Assumes X11/OpenGL and pthread-related libraries/paths are present on system.

**Integration role**  
Acts as the platform-specific build contract for qmake when `aix-g++` is selected, supplying compile/link flags and tool names consumed by Qt modules during Makefile generation.

**Risks**  
- Hardcoded legacy paths (`/usr/X11R6`, `/usr/lib/threads`) may fail on newer/custom AIX layouts.
- `QMAKE_LIBS_DYNLOAD = -ldl` may be toolchain/platform-variant sensitive.
- Global warning suppression option (`-w`) exists and can hide issues if used.
- Minimal/empty linker flags (`QMAKE_LFLAGS_*`) may require downstream overrides for stricter builds.

**Study notes**  
- Compare with sibling mkspecs (`aix-*`, `linux-g++`) to identify AIX-specific deltas.
- Trace where `QMAKE_AIX_SHLIB` is consumed in Qt/qmake logic to understand AIX shared-lib naming/export behavior.

---

## FILE: `sources/desktop/qtbase/mkspecs/aix-g++/qplatformdefs.h`

**Purpose**  
Provides the mkspec-local platform header entry point for AIX by forwarding to shared AIX platform definitions.

**Important symbols/configuration**  
- Include guard: `QPLATFORMDEFS_H`.
- Single dependency include: `#include "../common/aix/qplatformdefs.h"`.

**Dependencies**  
- Fully relies on `mkspecs/common/aix/qplatformdefs.h` for actual platform macros/types/system-call mappings.

**Integration role**  
Keeps `aix-g++` mkspec aligned with shared AIX platform behavior while allowing mkspec-local include resolution expected by Qt build structure.

**Risks**  
- Any AIX behavior change must happen in the shared common header; local file has no overrides.
- Relative include path coupling means directory layout changes can break resolution.

**Study notes**  
- Real platform semantics are not here; inspect `../common/aix/qplatformdefs.h` for file API, stat/open flags, and portability macros used by Qt core.

