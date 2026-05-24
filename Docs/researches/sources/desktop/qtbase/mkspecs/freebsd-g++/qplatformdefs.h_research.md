# Research: sources/desktop/qtbase/mkspecs/freebsd-g++/qplatformdefs.h

Source group: `group-013802-dae8151f9c9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/freebsd-g++/qmake.conf`

**Purpose**
Defines the qmake mkspec for building Qt on FreeBSD with GCC/G++ toolchains.

**Important symbols / configuration**
- `MAKEFILE_GENERATOR = UNIX`: use Unix-style Makefile generation.
- `QMAKE_PLATFORM = freebsd`: tags target platform for spec selection and conditional logic.
- `QMAKE_INCDIR_POST = /usr/local/include`
- `QMAKE_LIBDIR_POST = /usr/local/lib`  
  These add FreeBSD’s default third-party prefix search paths after primary include/lib paths.
- Includes:
  - `../common/bsd/bsd.conf`
  - `../common/gcc-base-unix.conf`
  - `../common/g++-unix.conf`
- `load(qt_config)`: pulls resolved Qt feature/config state into the spec.

**Dependencies**
Relies on shared mkspec fragments under `mkspecs/common` for BSD defaults and GCC/G++ compiler/linker flags, plus qmake’s `qt_config` feature loader.

**Integration role**
Acts as the FreeBSD + GCC specialization layer in Qt’s mkspec stack: minimal local overrides, with most behavior inherited from common BSD/Unix/GCC configs.

**Risks / caveats**
- Hardcoded `/usr/local` assumptions may miss nonstandard prefixes (custom ports/pkg layouts, cross builds, staged sysroots).
- Postfix search dirs can affect header/library resolution order and accidentally pull host libraries in mixed environments.

**Study notes**
Trace included files to understand actual compiler flags and linker behavior; this file mostly wires platform identity and FreeBSD path conventions.

---

## `sources/desktop/qtbase/mkspecs/freebsd-g++/qplatformdefs.h`

**Purpose**
Provides platform definitions entrypoint for this mkspec by delegating entirely to common BSD platform defs.

**Important symbols / configuration**
- Include guard: `QPLATFORMDEFS_H`
- Single include: `../common/bsd/qplatformdefs.h`

**Dependencies**
Fully dependent on shared BSD `qplatformdefs.h` for POSIX/platform macro mappings used by Qt core/platform abstraction code.

**Integration role**
Keeps FreeBSD-G++ spec aligned with generic BSD platform definitions, avoiding per-spec divergence.

**Risks / caveats**
- Any FreeBSD-specific behavior not represented in common BSD defs cannot be expressed here (by design).
- Changes in common BSD defs immediately impact this mkspec with no local override buffer.

**Study notes**
For platform macro behavior, inspect `mkspecs/common/bsd/qplatformdefs.h`; this wrapper itself is intentionally thin.

