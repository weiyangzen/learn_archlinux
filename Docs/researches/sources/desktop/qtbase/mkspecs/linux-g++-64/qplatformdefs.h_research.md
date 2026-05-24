# Research: sources/desktop/qtbase/mkspecs/linux-g++-64/qplatformdefs.h

Source group: `group-013818-902937678d1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/linux-g++-64/qmake.conf`

- **Purpose**
  - Defines a Qt `qmake` mkspec for 64-bit GNU/Linux with split `lib`/`lib64` layouts.
  - Tailors compiler/linker flags and library search paths for that platform profile.

- **Important symbols / configuration**
  - `MAKEFILE_GENERATOR = UNIX`: use Unix makefile backend.
  - `CONFIG += incremental` and `QMAKE_INCREMENTAL_STYLE = sublib`: enables incremental build behavior with sub-library granularity.
  - `QMAKE_CFLAGS = -m64`, `QMAKE_LFLAGS = -m64`: force 64-bit compile/link mode.
  - `QMAKE_LIBDIR_X11` / `QMAKE_LIBDIR_OPENGL = /usr/X11R6/lib64`: hardcoded legacy X11/OpenGL library dir.

- **Dependencies**
  - Includes shared spec fragments:
    - `../common/linux.conf`
    - `../common/gcc-base-unix.conf`
    - `../common/g++-unix.conf`
  - `load(qt_config)` brings in Qt feature/config resolution.

- **Integration role**
  - Acts as the platform specialization layer in Qt’s mkspec hierarchy.
  - Inherits generic Linux/GCC behavior, then overlays 64-bit and libdir specifics.

- **Risks / compatibility concerns**
  - `/usr/X11R6/lib64` is legacy on many modern distros; may be nonexistent, causing lookup/link issues unless overridden.
  - Hard `-m64` can conflict with cross-toolchains/multilib setups if host/target assumptions differ.
  - Incremental build mode may interact with project-level build assumptions.

- **Study notes**
  - Compare with `linux-g++` and other `*-64` mkspecs to isolate only 64-bit deltas.
  - Trace include order effects: later included files may override earlier assignments.
  - Check where `QMAKE_LIBDIR_*` is consumed in Qt modules for actual linker behavior.

---

### `sources/desktop/qtbase/mkspecs/linux-g++-64/qplatformdefs.h`

- **Purpose**
  - Provides platform definitions for this mkspec by delegating entirely to the base Linux GNU++ platform header.

- **Important symbols / configuration**
  - Single include:
    - `#include "../linux-g++/qplatformdefs.h"`
  - No local macro or type overrides in this file.

- **Dependencies**
  - Fully dependent on `sources/desktop/qtbase/mkspecs/linux-g++/qplatformdefs.h` for effective platform defs.

- **Integration role**
  - Keeps the `linux-g++-64` spec aligned with `linux-g++` platform definitions while varying build flags in `qmake.conf`.
  - Reduces duplication and drift risk for preprocessor/platform ABI definitions.

- **Risks / compatibility concerns**
  - Any needed 64-bit-specific preprocessor/platform tweaks cannot happen here unless this file is extended.
  - Behavior is tightly coupled to upstream changes in `linux-g++/qplatformdefs.h`.

- **Study notes**
  - For real platform macro behavior, inspect the included base header; this file is a thin alias layer.
  - Useful as evidence that 64-bit specialization is primarily in qmake variables, not C/C++ platform defs here.

