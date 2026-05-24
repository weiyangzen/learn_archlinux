# Research: sources/desktop/qtbase/mkspecs/devices/linux-emu-g++/qplatformdefs.h

Source group: `group-013763-bbed8c92607c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-emu-g++/qmake.conf`

**Purpose**
Defines a Qt mkspec for an Embedded Linux emulator target (`-device emu`), tuned for cross-compiling against a Yocto sysroot and using GLES/EGL instead of desktop OpenGL.

**Important symbols / configuration**
- `include(../common/linux_device_pre.conf)` / `include(...post.conf)`: wraps this spec with standard Linux device defaults/overrides.
- `QMAKE_LIBS_EGL = -lQtGlesStreamClient`: forces EGL linkage through a Qt GLES stream client library.
- `QMAKE_LIBS_OPENGL_ES2` and `QMAKE_LIBS_OPENGL_ES2_DEBUG` both alias to `QMAKE_LIBS_EGL`: ensures ES2 builds (release/debug) use the same EGL-backed lib set.
- `EGLFS_DEVICE_INTEGRATION = eglfs_emu`: selects the preferred `eglfs` backend plugin for emulator runtime.
- `load(qt_config)`: loads resolved Qt build configuration after mkspec values are set.

**Dependencies**
- Qt mkspec common fragments in `mkspecs/devices/common/`.
- An emulator-compatible EGL/GLES stack exposing `QtGlesStreamClient`.
- Cross-toolchain/sysroot setup (as indicated by the configure example with `CROSS_COMPILE` and `-sysroot`).

**Integration role**
Acts as the device-specific build/link policy layer used by qmake/configure for this emulator target, especially graphics backend selection and GL/EGL linkage behavior.

**Risks**
- Hard dependency on `-lQtGlesStreamClient`; missing/ABI-mismatched lib will fail link/runtime.
- Backend lock-in (`eglfs_emu`) may break on environments expecting another EGLFS integration.
- Cross-compilation variables are external; incorrect sysroot/toolchain prefixes can silently misconfigure builds.

**Study notes**
- Compare with other device mkspecs to see how `EGLFS_DEVICE_INTEGRATION` and `QMAKE_LIBS_*` differ per platform.
- Trace where `eglfs_emu` plugin is built/packaged to validate end-to-end runtime availability.


### FILE: `sources/desktop/qtbase/mkspecs/devices/linux-emu-g++/qplatformdefs.h`

**Purpose**
Reuses Linux GCC platform definitions for this emulator mkspec without introducing device-specific platform macro changes.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Base platform definitions from `mkspecs/linux-g++/qplatformdefs.h`.

**Integration role**
Keeps low-level platform/compiler/CRT defines aligned with standard `linux-g++`, while `qmake.conf` carries the emulator-specific behavior.

**Risks**
- Any assumptions unique to emulator libc/kernel interfaces are not handled here; this file intentionally does not specialize.
- Upstream changes in `linux-g++/qplatformdefs.h` propagate directly to this device spec.

**Study notes**
- If platform-level issues arise, inspect inherited `linux-g++/qplatformdefs.h` first; this file is only a passthrough.

