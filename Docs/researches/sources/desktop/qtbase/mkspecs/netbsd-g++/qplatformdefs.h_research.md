# Research: sources/desktop/qtbase/mkspecs/netbsd-g++/qplatformdefs.h

Source group: `group-013833-e774238ae730`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/netbsd-g++/qmake.conf`

**Purpose**
Defines the Qt `qmake` mkspec for building with GNU C++ on NetBSD, setting platform defaults, search paths, and toolchain behavior.

**Important symbols / configuration**
- `MAKEFILE_GENERATOR = UNIX`: use Unix-style makefile generation.
- `QMAKE_PLATFORM = netbsd`: tags platform identity for conditional logic.
- `include(../common/bsd/bsd.conf)`: imports shared BSD baseline settings.
- NetBSD package paths:
  - `QMAKE_INCDIR_POST = /usr/pkg/include`
  - `QMAKE_LIBDIR_POST = /usr/pkg/lib`
- X11/OpenGL include/lib defaults (NetBSD X11R7):
  - `QMAKE_INCDIR_X11`, `QMAKE_LIBDIR_X11`
  - `QMAKE_INCDIR_OPENGL`, `QMAKE_LIBDIR_OPENGL`
- Runtime linker paths:
  - `QMAKE_RPATHDIR += $$QMAKE_LIBDIR $$QMAKE_LIBDIR_X11`
- Toolchain/common behavior includes:
  - `../common/gcc-base-unix.conf`
  - `../common/g++-unix.conf`
- `load(qt_config)`: loads Qt feature/config resolution.

**Dependencies**
- Relies on shared mkspec fragments under `mkspecs/common/...`.
- Assumes NetBSD filesystem conventions (`/usr/pkg`, `/usr/X11R7`).
- Depends on `qt_config` feature loading.

**Integration role**
Acts as the NetBSD GNU++ platform entrypoint in Qt’s build system, composing common Unix/BSD/GCC rules with NetBSD-specific path and rpath adjustments.

**Risks**
- Hardcoded legacy paths (`/usr/X11R7`) may diverge on newer system layouts.
- Fixed `rpath` additions can cause unexpected runtime resolution if local policy differs.
- Package path assumptions (`/usr/pkg`) may fail in non-default or custom prefix environments.

**Study notes**
- Compare with other BSD/Linux mkspecs to isolate truly NetBSD-specific deltas.
- Trace variable precedence (local assignments vs included confs) to understand final compiler/linker flags.
- Verify how `QMAKE_RPATHDIR` is consumed in generated link lines for shared binaries/plugins.

---

### `sources/desktop/qtbase/mkspecs/netbsd-g++/qplatformdefs.h`

**Purpose**
Provides the NetBSD GNU++ platform defs header for Qt by delegating to the shared BSD platform definitions.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`.
- Single include:
  - `#include "../common/bsd/qplatformdefs.h"`

**Dependencies**
- Fully dependent on `mkspecs/common/bsd/qplatformdefs.h` for actual platform macro/type/IO definitions.

**Integration role**
Serves as a thin per-mkspec adapter so NetBSD-specific mkspec structure remains consistent while reusing BSD-common platform definitions.

**Risks**
- Any NetBSD-specific divergence from BSD-common behavior cannot be expressed here unless this wrapper is expanded later.
- Changes in shared BSD defs immediately affect NetBSD builds (tight coupling by indirection).

**Study notes**
- For actual platform ABI/IO macro behavior, analyze `common/bsd/qplatformdefs.h` rather than this wrapper.
- Useful as an indicator that NetBSD currently inherits BSD defaults without local overrides.

