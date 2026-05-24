# Research: sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-dcc/qplatformdefs.h

Source group: `group-013851-d202317df952`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-dcc/qmake.conf`

**Purpose**
- Defines a Qt `qmake` mkspec for an unsupported VxWorks target: PowerPC + Wind River Diab toolchain (`dcc`/`dld`).
- Specializes build/link flags, include/lib paths, and Qt feature wiring for this platform.

**Important symbols/configuration**
- Platform/tool identity: `QMAKE_PLATFORM=vxworks`, `QMAKE_COMPILER=wr_dcc`, `QMAKE_CC=dcc`, `QMAKE_CXX=dcc`, `QMAKE_LINK=dld`.
- CPU/arch knobs: `VXWORKS_ARCH=ppc`, `VXWORKS_CPU=PPC32`, `VXWORKS_DIAB_SPEC=-tPPC7400FV:vxworks66`.
- Build behavior: `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE=sublib`, `MAKEFILE_GENERATOR=UNIX`.
- Key defines injected into C/C++ flags: `_WRS_KERNEL`, `VXWORKS`, `CPU=...`, `VX_CPU_FAMILY=...`, `TOOL_FAMILY=diab`, and `_VSB_CONFIG_FILE`.
- Thread macro only: `QMAKE_CFLAGS_THREAD += -D_REENTRANT` (no explicit thread libs).
- X11/OpenGL wiring via Wind River GSS paths and libs: `-lXext -lX11`, `-lGL`.
- Loads shared Qt config tail: `load(qt_config)`.

**Dependencies**
- Inherits baseline Unix behavior via `include(../common/unix.conf)`.
- Requires VxWorks env vars and SDK layout (`WIND_BASE`, `WIND_HOME`).
- Assumes Diab toolchain binaries are available (`dcc`, `dld`, `ar`, `objcopy`, `nm`, `strip`).

**Integration role**
- Acts as the mkspec selected when building Qt/apps for this legacy VxWorks PPC Diab target.
- Propagates consistent compile/link flags into all qmake-generated Makefiles for this target.

**Risks**
- Marked under `unsupported`; maintenance and compatibility are likely limited.
- Hardcoded `vxworks66`/`PPC7400FV` spec may mismatch newer BSP/toolchain variants.
- `_D_WRS_KERNEL` and related defines imply kernel-oriented assumptions that may not fit RTP/user-space scenarios.
- `QMAKE_LIBS_NETWORK` is intentionally blank with a comment about optional `-lnetwrap`; network symbol resolution can vary by kernel config.
- Minimal warning/dependency flag setup may reduce diagnostics and dependency tracking quality.

**Study notes**
- Compare with neighboring VxWorks mkspecs to see how RTP vs kernel and GCC vs Diab are distinguished.
- Validate where `QMAKE_LFLAGS_APP += -r5` is consumed in Qt’s VxWorks link model.
- Trace `_VSB_CONFIG_FILE` usage to confirm expected VSB header location for this target.

---

## FILE: `sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-dcc/qplatformdefs.h`

**Purpose**
- Provides platform defs for this mkspec by delegating entirely to another VxWorks platform header.

**Important symbols/configuration**
- Single include: `#include "../vxworks-simpentium-g++/qplatformdefs.h"`.

**Dependencies**
- Depends directly on the `vxworks-simpentium-g++` platform defs file for all actual macro/type/ABI definitions.

**Integration role**
- Reuses existing VxWorks qplatform definitions instead of duplicating them for the Diab PPC variant.

**Risks**
- Cross-target reuse can hide ABI/toolchain mismatches (this spec is Diab/PPC, included header path is from a different variant name).
- Any changes in the referenced header affect this target transitively.

**Study notes**
- Inspect the referenced `qplatformdefs.h` to verify assumptions that are compiler-agnostic vs GCC-specific.
- Confirm this include path is intentional historical reuse, not stale copy/paste.

