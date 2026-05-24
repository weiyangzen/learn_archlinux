# Research: sources/desktop/qtbase/mkspecs/solaris-g++-64/qplatformdefs.h

Source group: `group-013845-9b22fe546c30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/solaris-g++-64/qmake.conf`

**Purpose**
Defines the Qt `qmake` mkspec for building Qt/projects on Solaris with `g++` in 64-bit mode.

**Important symbols/configuration**
- `MAKEFILE_GENERATOR = UNIX`: use Unix-style makefile generation.
- `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`: enables incremental/sub-library build behavior.
- Includes layered base configs:
  - `../common/solaris.conf`
  - `../common/gcc-base.conf`
  - `../common/g++-base.conf`
- Forces 64-bit compile/link:
  - `QMAKE_CFLAGS = -m64`
  - `QMAKE_LFLAGS = -m64`
- X11/OpenGL 64-bit lib paths:
  - `QMAKE_LIBDIR_X11 = /usr/X11/lib/64`
  - `QMAKE_LIBDIR_OPENGL = /usr/X11/lib/64`
- Shared object/linker behavior:
  - `QMAKE_LFLAGS_SHLIB = -shared`
  - `QMAKE_LFLAGS_PLUGIN = $$QMAKE_LFLAGS_SHLIB`
  - `QMAKE_LFLAGS_SONAME = -h$$LITERAL_WHITESPACE` (Solaris soname form)
  - `QMAKE_LFLAGS_NOUNDEF = -z defs` (no undefined symbols)
  - `QMAKE_LFLAGS_RPATH = -Wl,-R,`
- Build-type link flags:
  - `QMAKE_LFLAGS_RELEASE =` (empty)
  - `QMAKE_LFLAGS_DEBUG = -g`
- `load(qt_config)` imports Qt feature/config state.

**Dependencies**
Relies heavily on shared/common mkspec fragments and `qt_config`; this file is a Solaris-64 override layer rather than full standalone spec.

**Integration role**
Acts as platform toolchain glue between Qt’s generic build logic and Solaris-specific linker/library layout, especially for plugin/shared-lib generation and 64-bit ABI consistency.

**Risks**
- Hardcoded `/usr/X11/lib/64` may mismatch modern system layout.
- Empty release linker flags may omit desired optimization/hardening from this layer (must come from included files).
- `-z defs` can break builds if plugins/modules intentionally defer symbol resolution.

**Study notes**
Trace include chain (`solaris.conf`, `gcc-base.conf`, `g++-base.conf`) to understand final effective flags; this file mainly captures Solaris-specific deltas.

---

### FILE: `sources/desktop/qtbase/mkspecs/solaris-g++-64/qplatformdefs.h`

**Purpose**
Provides Solaris-specific low-level platform definitions and API wrappers used by Qt’s POSIX abstraction layer for this mkspec.

**Important symbols/configuration**
- Sets `_POSIX_PTHREAD_SEMANTICS` before system headers to expose expected POSIX APIs.
- Pulls core Unix/POSIX networking/process headers (`unistd.h`, `pthread.h`, sockets, shm, etc.).
- `#define QT_USE_XOPEN_LFS_EXTENSIONS` before including `../common/posix/qplatformdefs.h` to enable large-file/XOPEN behavior.
- Overrides socket macros to avoid Solaris `_XOPEN_SOURCE_EXTENDED` remapping issues:
  - `QT_SOCKET_CONNECT -> qt_socket_connect`
  - `QT_SOCKET_BIND -> qt_socket_bind`
  - Inline wrappers call global `::connect` / `::bind`
  - Undefines potential macro forms of `connect`/`bind`
- Defines:
  - `QT_SNPRINTF ::snprintf`
  - `QT_VSNPRINTF ::vsnprintf`

**Dependencies**
- Depends on Qt core header `qglobal.h`.
- Extends shared POSIX platform layer via `../common/posix/qplatformdefs.h`.
- Assumes Solaris header behavior/macro remapping semantics.

**Integration role**
Stabilizes syscall/function naming and ABI-facing C APIs so upper Qt code can use uniform `QT_*` macros across platforms without Solaris macro side effects.

**Risks**
- Fragile ordering: feature macros must be defined before includes; changes can silently alter exposed prototypes.
- Inline wrappers use non-const `struct sockaddr *`; mismatches with stricter signatures could trigger warnings in newer toolchains.
- Platform drift risk if modern Solaris/illumos headers differ from assumptions.

**Study notes**
When debugging Solaris socket/build issues, inspect preprocessor output around `connect`/`bind` and verify `_POSIX_PTHREAD_SEMANTICS` + XOPEN defines are active before headers.

