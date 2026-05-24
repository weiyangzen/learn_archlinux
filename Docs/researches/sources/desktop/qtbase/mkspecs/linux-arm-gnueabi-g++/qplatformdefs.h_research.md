# Research: sources/desktop/qtbase/mkspecs/linux-arm-gnueabi-g++/qplatformdefs.h

Source group: `group-013811-a9621e5ed55c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/mkspecs/linux-arm-gnueabi-g++/qmake.conf`

**Purpose**
- Defines a Qt `mkspec` for cross-compiling with the GNU EABI ARM toolchain (`arm-linux-gnueabi-*`) using `qmake`.

**Important symbols / configuration**
- Build system behavior:
  - `MAKEFILE_GENERATOR = UNIX`
  - `CONFIG += incremental`
  - `QMAKE_INCREMENTAL_STYLE = sublib`
- Base includes:
  - `../common/linux.conf`
  - `../common/gcc-base-unix.conf`
  - `../common/g++-unix.conf`
- Toolchain overrides (core cross-compile pivot):
  - `QMAKE_CC = arm-linux-gnueabi-gcc`
  - `QMAKE_CXX = arm-linux-gnueabi-g++`
  - `QMAKE_LINK`, `QMAKE_LINK_SHLIB` set to ARM g++
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP` switched to ARM-prefixed binutils
- Finalization:
  - `load(qt_config)` loads Qt build feature/config state after spec setup.

**Dependencies**
- Relies on shared mkspec fragments in `mkspecs/common/`.
- Requires ARM GNU cross-toolchain binaries available in `PATH`.

**Integration role**
- This spec is selected by qmake/mkspec selection to generate makefiles targeting ARM Linux EABI.
- It layers on common Linux/GCC defaults, then pins architecture-specific executables.

**Risks**
- Hardcoded tool names can fail if toolchain prefix/version differs.
- No explicit sysroot/ABI flags here; correctness depends on inherited configs/environment.
- Incremental/sublib behavior may affect rebuild granularity and troubleshooting complexity.

**Study notes**
- Key to understand: this file mostly overrides compiler/binutils identity, not full flags policy.
- Follow-up files for full behavior: included `linux.conf`, `gcc-base-unix.conf`, `g++-unix.conf`, and any `qt_config`-driven feature toggles.

---

## FILE: `sources/desktop/qtbase/mkspecs/linux-arm-gnueabi-g++/qplatformdefs.h`

**Purpose**
- Provides platform definitions for this ARM mkspec by delegating entirely to Linux g++ defaults.

**Important symbols / configuration**
- Single include:
  - `#include "../linux-g++/qplatformdefs.h"`
- No local macro or type overrides are introduced.

**Dependencies**
- Fully dependent on `mkspecs/linux-g++/qplatformdefs.h` for platform-level compile-time definitions.

**Integration role**
- Ensures this ARM-target mkspec inherits the same platform defs as generic Linux g++, avoiding duplication.

**Risks**
- ARM-specific platform-definition needs cannot be addressed unless added here later.
- Any behavioral changes in upstream `linux-g++/qplatformdefs.h` automatically propagate to this target.

**Study notes**
- This is a pure alias/delegation header; architecture specialization for this spec is done in `qmake.conf`, not here.

