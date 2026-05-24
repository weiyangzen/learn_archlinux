# Research: sources/desktop/qtbase/mkspecs/linux-icc-64/qplatformdefs.h

Source group: `group-013821-f9df9ad874c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/linux-icc-64/qmake.conf`

**Purpose**
- Defines the `qmake` mkspec for Intel C++ on 64-bit Linux where system libraries are under `lib64`.
- Reuses the generic Intel Linux spec, then applies only 64-bit library directory overrides.

**Important symbols/configuration**
- `include(../linux-icc/qmake.conf)`: inherits baseline toolchain/build flags from `linux-icc`.
- `QMAKE_LIBDIR_X11 = /usr/X11R6/lib64`
- `QMAKE_LIBDIR_OPENGL = /usr/X11R6/lib64`
- Effective behavior: switches specific link-search paths from `lib` to `lib64` for X11/OpenGL.

**Dependencies**
- Hard dependency on `../linux-icc/qmake.conf` for all non-overridden settings.
- Assumes X11/OpenGL libs are discoverable at `/usr/X11R6/lib64`.

**Integration role**
- Selected by Qt build tooling when targeting this platform/compiler combo.
- Influences linker resolution for modules that need X11/OpenGL during Qt and app builds.

**Risks**
- Path fragility: `/usr/X11R6/lib64` may not exist on newer distros using different layouts.
- Narrow overrides: only X11/OpenGL libdir vars are changed; other library paths remain inherited and may mismatch on unusual systems.
- Historical toolchain note (Intel 10.x) suggests potential drift versus modern Intel compilers.

**Study notes**
- Compare with `mkspecs/linux-icc/qmake.conf` to see complete inherited flags/tool commands.
- Verify how these `QMAKE_LIBDIR_*` vars are consumed in Qt module `.pri`/link steps.
- Check whether modern distro packaging expects `/usr/lib64` instead of `/usr/X11R6/lib64`.

---

### FILE: `sources/desktop/qtbase/mkspecs/linux-icc-64/qplatformdefs.h`

**Purpose**
- Reuses platform definition macros/types from the GNU/Linux g++ platformdefs for this Intel 64-bit spec.

**Important symbols/configuration**
- Single include: `#include "../linux-g++/qplatformdefs.h"`
- No local macro overrides in this file.

**Dependencies**
- Directly depends on `mkspecs/linux-g++/qplatformdefs.h` content and compatibility.

**Integration role**
- Supplies low-level platform abstraction definitions (via inherited header) for code built under this mkspec.
- Keeps ICC-64 platform defs aligned with Linux g++ defaults unless overridden elsewhere.

**Risks**
- Coupling risk: changes in `linux-g++/qplatformdefs.h` automatically propagate here.
- If ICC behavior diverges from g++, lack of local overrides could hide compiler/platform edge cases.

**Study notes**
- Inspect `linux-g++/qplatformdefs.h` to understand the actual active definitions.
- Confirm whether any ICC-specific platformdefs exist in sibling mkspecs for comparison.

