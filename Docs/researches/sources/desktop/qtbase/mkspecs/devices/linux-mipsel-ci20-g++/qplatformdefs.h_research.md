# Research: sources/desktop/qtbase/mkspecs/devices/linux-mipsel-ci20-g++/qplatformdefs.h

Source group: `group-013773-8c74abf43c54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/devices/linux-mipsel-ci20-g++/qmake.conf`

**Purpose**
Defines the Qt mkspec toolchain/profile for cross-compiling Qt (and Qt apps) to CI20-class MIPS little-endian Linux devices using `mips-mti-linux-gnu-*`, targeting X11.

**Important symbols / configuration**
- `CROSS_COMPILE = mips-mti-linux-gnu-`
  - Prefix used by qmake-generated build rules to pick cross tools (`gcc`, `g++`, `ld`, etc.).
- `include(../common/linux_device_pre.conf)` and `include(../common/linux_device_post.conf)`
  - Pull in shared Linux-device defaults/overrides before and after local settings.
- `QMAKE_CFLAGS = -EL -march=mips32r2`
  - Forces little-endian (`-EL`) and MIPS32r2 ISA.
- `QMAKE_CXXFLAGS = $${QMAKE_CFLAGS}`
  - Mirrors C flags into C++ flags.
- `QMAKE_LFLAGS = -EL`
  - Enforces little-endian at link stage too.
- `QT_QPA_DEFAULT_PLATFORM = xcb`
  - Default Qt platform plugin is X11/XCB (not eglfs/linuxfb/wayland).
- `QMAKE_LIBS_EGL = -lEGL -lIMGegl -lusc`
- `QMAKE_LIBS_OPENGL_ES2 = -lGLESv2 $${QMAKE_LIBS_EGL}`
  - Explicit GLES/EGL link set, including vendor-specific IMG/USC libs.
- `load(qt_config)`
  - Final qmake config load step.

**Dependencies**
- Qt mkspec common files in `../common/`.
- Cross toolchain named with `mips-mti-linux-gnu-` prefix.
- Target sysroot/toolchain libraries providing `EGL`, `GLESv2`, `IMGegl`, `usc`.
- X11/XCB runtime stack on target.

**Integration role**
Acts as the device-specific build contract between Qt’s generic build system and this MIPS CI20 target: ABI/endian/ISA, linker behavior, graphics stack, and default QPA backend.

**Risks**
- Hardcoded vendor libs (`-lIMGegl -lusc`) may fail on non-matching driver stacks.
- `-march=mips32r2` can break on incompatible CPUs/toolchains.
- `xcb` default requires X11 availability; headless/eglfs setups may misbehave.
- Endianness flags must match full toolchain/sysroot or runtime/link incompatibilities can occur.

**Study notes**
- Compare against sibling device mkspecs to see what is CI20-specific vs shared.
- Validate where `linux_device_pre/post.conf` set compilers/sysroot/spec defaults.
- Confirm whether modern target images still ship IMG/USC libs or require alternate GL/EGL linkage.

---

### `sources/desktop/qtbase/mkspecs/devices/linux-mipsel-ci20-g++/qplatformdefs.h`

**Purpose**
Provides platform definitions for this mkspec by reusing the generic Linux g++ platform header.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

No local macro overrides are introduced here.

**Dependencies**
- Relies entirely on `mkspecs/linux-g++/qplatformdefs.h` for low-level platform/compiler definitions used by QtCore/Qt build internals.

**Integration role**
Keeps this device spec thin: toolchain/device differences live in `qmake.conf`, while POSIX/Linux platform behavior is inherited from standard Linux g++ definitions.

**Risks**
- If CI20 needs special platform macro tweaks, this file currently provides none.
- Relative include path coupling can break if mkspec layout changes.

**Study notes**
- Review upstream `linux-g++/qplatformdefs.h` to understand effective macros/types.
- Check other MIPS device specs for cases where they add custom platformdefs overrides.

