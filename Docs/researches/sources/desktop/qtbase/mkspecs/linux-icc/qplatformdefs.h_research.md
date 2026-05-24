# Research: sources/desktop/qtbase/mkspecs/linux-icc/qplatformdefs.h

Source group: `group-013819-1e5f9aa13ca0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/linux-icc/qmake.conf`

### Purpose
Defines the Qt `qmake` mkspec overrides for Linux builds using Intel C++ Compiler (`icc`, version 17+), layering Linux/ICC-specific flags on top of shared ICC Unix defaults.

### Important symbols / configuration
- Base include: `include(../common/icc-base-unix.conf)` then later `include(../common/linux.conf)`.
- Threading:
  - `QMAKE_CFLAGS_THREAD = -D_REENTRANT`
  - `QMAKE_LIBS_THREAD = -lpthread`
- Link behavior:
  - PIE apps: `QMAKE_LFLAGS_APP = -pie`
  - Shared libs/plugins: `-shared -shared-intel`
  - SONAME, undefined symbol enforcement, rpath-link:
    - `QMAKE_LFLAGS_SONAME = -Wl,-soname,`
    - `QMAKE_LFLAGS_NOUNDEF = -Wl,-z,defs`
    - `QMAKE_LFLAGS_RPATHLINK = -Wl,-rpath-link,`
  - Symbol/export control:
    - `QMAKE_LFLAGS_BSYMBOLIC_FUNC = -Wl,-Bsymbolic-functions`
    - `QMAKE_LFLAGS_DYNAMIC_LIST = -Wl,--dynamic-list,`
    - `QMAKE_LFLAGS_VERSION_SCRIPT = -Wl,--version-script,`
- LTO tuning for Linux ICC:
  - Adds `-fno-fat-lto-objects` to LTCG compile/link flags.
  - Provides opt-in fat objects via `QMAKE_CFLAGS_LTCG_FATOBJECTS = -ffat-lto-objects`.
- Tool bindings:
  - `QMAKE_AR = xiar cqs`, `QMAKE_NM = nm -P`, `QMAKE_OBJCOPY = objcopy`, `QMAKE_RANLIB` empty.
- Libraries:
  - Explicitly sets `QMAKE_LIBS =` (empty baseline), plus `-ldl`, X11, OpenGL, pthread groups.
- Finalization: `load(qt_config)`.

### Dependencies
- Relies on inherited variables/behavior from:
  - `../common/icc-base-unix.conf`
  - `../common/linux.conf`
  - `qt_config` feature loader
- Expects Intel toolchain utilities (`xiar`, ICC-compatible linker behavior).

### Integration role
Acts as the Linux+ICC specialization in Qt’s mkspec hierarchy, controlling compiler/linker flags and tool commands used by `qmake`-generated build rules for this platform/compiler pair.

### Risks
- ICC-version sensitivity (comment says 17.0+); older/newer toolchains may diverge in flag support.
- Hardcoded linker flags (`-pie`, `-z defs`, `-Bsymbolic-functions`) can expose compatibility issues with certain binaries/plugins.
- `QMAKE_RANLIB` unset assumes archive flow works without ranlib step.
- Uses X11/OpenGL libs explicitly; unsuitable for non-X11 Linux targets unless overridden upstream/downstream.

### Study notes
- Compare with sibling mkspecs (`linux-g++`, other ICC specs) to identify what is inherited vs overridden.
- Track where `QMAKE_*_LTCG*` is consumed in Qt build feature files to understand LTO mode switching.
- Verify whether current Qt branch still supports ICC-based Linux targets in CI/tooling.

---

## `sources/desktop/qtbase/mkspecs/linux-icc/qplatformdefs.h`

### Purpose
Provides platform definitions for `linux-icc` by directly reusing the `linux-g++` platform definitions.

### Important symbols / configuration
- Single include:
  - `#include "../linux-g++/qplatformdefs.h"`

### Dependencies
- Fully dependent on `linux-g++/qplatformdefs.h` for actual macro/type/platform definitions.

### Integration role
Keeps `linux-icc` aligned with Linux GNU platform ABI/header conventions without duplicating platform-def logic.

### Risks
- Any GCC-specific assumptions in `linux-g++/qplatformdefs.h` implicitly apply to ICC builds.
- Changes in `linux-g++` defs may affect ICC behavior transitively.

### Study notes
- To understand effective platform defs for ICC, inspect `mkspecs/linux-g++/qplatformdefs.h` directly.
- This file is a maintenance shortcut; behavior differences should be handled elsewhere (e.g., `qmake.conf` flags), not here.

