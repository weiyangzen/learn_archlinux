# Research: sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-g++/qplatformdefs.h

Source group: `group-013852-845396074dcf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### File: [qmake.conf](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-g++/qmake.conf)

**Purpose**
- Defines a Qt `qmake` mkspec for an **unsupported VxWorks PPC + GNU toolchain** target.
- Overrides default Unix/GCC behavior to match VxWorks kernel/module build constraints.

**Important symbols/configuration**
- Platform/build model:
  - `QMAKE_PLATFORM = vxworks`
  - `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
  - `DEFINES += VXWORKS`
- Arch/toolchain identity:
  - `VXWORKS_ARCH = ppc`, `VXWORKS_CPU = PPC32`, `VXWORKS_ARCH_MUNCH = ppc`
  - `QMAKE_CC = ccppc`, `QMAKE_CXX = c++ppc` (via `$$VXWORKS_ARCH_MUNCH`)
- Compile flags:
  - Includes from `$(WIND_BASE)/target/h` and `.../wrn/coreip`
  - VxWorks/Wind River macros: `CPU`, `VX_CPU_FAMILY`, `TOOL_FAMILY`, `TOOL`, `_WRS_KERNEL`
  - VSB config header define: `_VSB_CONFIG_FILE='<../lib/h/config/vsbConfig.h>'`
  - Explicitly removes PIC for shared/static lib vars (`QMAKE_CFLAGS_SHLIB`, etc. set empty/commented intent)
- Link flags:
  - Uses `-Wl,-Ur` and Wind target lib path
  - Removes normal ELF-style `-shared` expectation for shlibs/plugins
- Runtime libs:
  - `QMAKE_LIBS_DYNLOAD` and `QMAKE_LIBS_THREAD` empty
  - Optional network wrap lib commented out

**Dependencies**
- Included base specs:
  - `../../common/linux.conf`
  - `../../common/gcc-base-unix.conf`
  - `../../common/g++-unix.conf`
- Environment/toolchain:
  - `WIND_BASE` must be set and contain expected VxWorks headers/libs.
  - Wind River compiler driver names (`ccppc`, `c++ppc`) must exist in PATH.

**Integration role**
- Serves as the core build spec for this unsupported target; downstream Qt modules inheriting this spec get VxWorks-specific compile/link behavior without per-project duplication.

**Risks**
- `unsupported` location implies bit-rot risk and limited CI coverage.
- Hardcoded include/lib path layout under `WIND_BASE` may fail across VxWorks versions.
- Empty thread/dynload libs may hide missing runtime capabilities until link/runtime.
- `-Ur` and non-`-shared` semantics are platform-specific; portability assumptions from other Qt mkspecs do not hold.
- Comment header mentions `vxworks-simpentium-g++`, which does not match this directory name, indicating copy-forward maintenance risk.

**Study notes**
- Compare with neighboring VxWorks mkspecs to confirm whether `_WRS_KERNEL` and no-PIC policy are consistent for RTP vs kernel module scenarios.
- Validate tool naming (`ccppc`/`c++ppc`) against the intended Wind River release before using this spec.

---

### File: [qplatformdefs.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/mkspecs/unsupported/vxworks-ppc-g++/qplatformdefs.h)

**Purpose**
- Thin forwarding header: reuses platform definitions from another mkspec instead of redefining them.

**Important symbols/configuration**
- Single include:
  - `#include "../vxworks-simpentium-g++/qplatformdefs.h"`

**Dependencies**
- Depends entirely on `../vxworks-simpentium-g++/qplatformdefs.h` existing and remaining compatible.

**Integration role**
- Keeps this spec aligned with the `vxworks-simpentium-g++` platform definitions, likely to minimize duplication across VxWorks variants.

**Risks**
- Tight coupling to sibling path/name; rename/removal of `vxworks-simpentium-g++` breaks this spec.
- Any ABI/OS macro drift in the upstream included header directly impacts this target.
- The cross-spec include reinforces legacy naming mismatch and may confuse maintenance.

**Study notes**
- Follow the included header to understand actual POSIX/CRT macro mappings; this file alone contains no effective platform definitions.


