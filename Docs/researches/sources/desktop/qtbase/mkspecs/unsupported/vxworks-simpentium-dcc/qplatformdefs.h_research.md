# Research: sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-dcc/qplatformdefs.h

Source group: `group-013853-98f07c5356ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-dcc/qmake.conf`

**Purpose**
- Defines a qmake mkspec for building Qt/Qt apps on VxWorks SimPentium using Wind River Diab (`dcc`/`dld`) toolchain.
- Marked under `unsupported`, so it is legacy/specialized platform plumbing rather than a primary maintained target.

**Important symbols/configuration**
- Platform/build model:
  - `MAKEFILE_GENERATOR = UNIX`
  - `QMAKE_PLATFORM = vxworks`
  - `CONFIG += incremental`
  - `QMAKE_INCREMENTAL_STYLE = sublib`
- VxWorks/arch identity:
  - `VXWORKS_ARCH = simlinux`
  - `VXWORKS_CPU = SIMLINUX`
  - `VXWORKS_DIAB_SPEC = -tX86LH:vxworks66`
  - `VXWORKS_ARCH_MUNCH = pentium`
- Compiler/linker:
  - `QMAKE_COMPILER = wr_dcc`
  - `QMAKE_CC/QMAKE_CXX = dcc`
  - `QMAKE_LINK/QMAKE_LINK_SHLIB = dld`
- Key C/C++ flags:
  - Diab target/options + VxWorks headers under `$(WIND_BASE)`
  - Defines: `CPU`, `VX_CPU_FAMILY`, `TOOL_FAMILY`, `TOOL`, `_WRS_KERNEL`, `VXWORKS`, `_VSB_CONFIG_FILE`
  - Warnings mostly disabled (`-Xsuppress-warnings`)
  - Debug uses `-g`
- Link flags/libraries:
  - Library path under `$(WIND_BASE)/target/lib/...`
  - App link flag includes `-r5`
  - X11/OpenGL include/lib roots from `$(WIND_HOME)/GSS`
  - `QMAKE_LIBS_X11 = -lXext -lX11`, `QMAKE_LIBS_OPENGL = -lGL`
- Tool utilities:
  - `ar cqs`, `objcopy`, `nm -P`, `strip --strip-unneeded`
- Ends with `load(qt_config)`.

**Dependencies**
- Includes `../common/unix.conf`.
- Requires Wind River environment variables (`WIND_BASE`, `WIND_HOME`) and VxWorks SDK layout.
- Assumes Diab tool binaries (`dcc`, `dld`, etc.) are on PATH.

**Integration role**
- qmake consumes this spec when selected to generate build rules for this exact cross-target; it controls compile/link flags and platform libs for both Qt and downstream projects.

**Risks**
- Unsupported spec may drift from current Qt/VxWorks toolchains.
- Hardcoded target tuple (`vxworks66`) and x86/simlinux assumptions reduce portability.
- Global warning suppression can hide defects.
- Tight dependency on specific SDK directory structure and env vars.

**Study notes**
- Compare with neighboring VxWorks specs (especially `vxworks-simpentium-g++`) to see what is compiler-specific vs shared.
- Validate whether `_VSB_CONFIG_FILE` path and `-r5` are still correct for current SDK/runtime expectations.

---

### FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-simpentium-dcc/qplatformdefs.h`

**Purpose**
- Reuses platform definitions from the g++ variant instead of duplicating them.

**Important symbols/configuration**
- Single include:
  - `#include "../vxworks-simpentium-g++/qplatformdefs.h"`

**Dependencies**
- Hard dependency on sibling mkspec file `vxworks-simpentium-g++/qplatformdefs.h`.

**Integration role**
- Provides the platform abstraction header expected by this dcc mkspec, delegating actual low-level defs to the g++ spec’s implementation.

**Risks**
- If dcc and g++ need different platform/compiler conditionals, this shared include can introduce subtle incompatibilities.
- Changes in the g++ file automatically affect dcc behavior (tight coupling).

**Study notes**
- Inspect the referenced g++ `qplatformdefs.h` to confirm no GNU-compiler-specific assumptions leak into dcc builds.

