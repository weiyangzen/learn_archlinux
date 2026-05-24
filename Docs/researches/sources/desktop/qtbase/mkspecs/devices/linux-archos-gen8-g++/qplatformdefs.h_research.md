# Research: sources/desktop/qtbase/mkspecs/devices/linux-archos-gen8-g++/qplatformdefs.h

Source group: `group-013755-3fe3f5ab44cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-archos-gen8-g++/qmake.conf`

**Purpose**
- Device mkspec for building Qt/Qt apps targeting Archos Gen8 tablets (ARM Cortex-A8) with SDE firmware.
- Adapts Qt’s generic Linux/GCC settings to a cross-compile embedded target with EGLFS default.

**Important symbols / configuration**
- Build system core:
  - `MAKEFILE_GENERATOR = UNIX`
  - `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
- Base inheritance:
  - `include(../../common/linux.conf)`
  - `include(../../common/gcc-base-unix.conf)`
  - `include(../../common/g++-unix.conf)`
- Device sanity hook:
  - `load(device_config)`
  - `defineTest(qtConfSanitizeMkspec) { deviceSanityCheckCompiler() }`
- Platform default:
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
- Cross-toolchain override via `CROSS_COMPILE` prefix:
  - `QMAKE_CC`, `QMAKE_CXX`, `QMAKE_LINK`, `QMAKE_LINK_SHLIB`
  - `QMAKE_AR`, `QMAKE_OBJCOPY`, `QMAKE_NM`, `QMAKE_STRIP`
- ARM tuning:
  - `COMPILER_FLAGS = -march=armv7-a -mtune=cortex-a8 -mfpu=neon -mfloat-abi=softfp`
  - Applied to `QMAKE_CFLAGS`, `QMAKE_CXXFLAGS`; release adds `-O3`
- Core libs:
  - `QMAKE_LIBS += -lrt -lpthread -ldl`
- Graphics/sysroot wiring:
  - EGL/GLES/OpenVG include/lib dirs from `$$[QT_SYSROOT]/usr/include|lib`
  - `QMAKE_LIBS_EGL = -lEGL -lIMGegl -lsrv_um`
  - `QMAKE_LIBS_OPENGL_ES2 = -lGLESv2 ...`, `QMAKE_LIBS_OPENVG = -lOpenVG ...`
- Final load: `load(qt_config)`

**Dependencies**
- Relies on Qt common mkspec fragments (`linux.conf`, `gcc-base-unix.conf`, `g++-unix.conf`).
- Requires `device_config` and `qt_config` feature loading in qmake.
- Expects a valid `CROSS_COMPILE` toolchain and `QT_SYSROOT` containing target headers/libs.
- Implicit dependency on vendor GPU userspace libs (`IMGegl`, `srv_um`) and EGL/GLES/OpenVG stacks.

**Integration role**
- Acts as the target-specific contract between Qt’s build system and the Archos Gen8 runtime/toolchain environment.
- Ensures generated makefiles, compiler flags, linker inputs, and default QPA backend match device constraints.

**Risks**
- Hard-coded legacy GPU libs (`-lIMGegl -lsrv_um`) may fail on mismatched firmware/sysroot.
- `-mfloat-abi=softfp` must match toolchain/ABI of all linked binaries; mismatch causes runtime/link issues.
- `-O3` can expose optimization-sensitive bugs on old embedded stacks.
- `eglfs` default assumes single-fullscreen EGL path; unsuitable for X11/Wayland workflows.

**Study notes**
- Compare this spec against sibling device mkspecs to see minimal delta pattern (toolchain, ABI, QPA, graphics libs).
- Verify where `CROSS_COMPILE` and `QT_SYSROOT` are injected in the larger build pipeline.
- Trace `deviceSanityCheckCompiler()` in `device_config` for preflight expectations.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-archos-gen8-g++/qplatformdefs.h`

**Purpose**
- Thin forwarding header for platform definitions; reuses standard Linux g++ platform defs.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Directly depends on `mkspecs/linux-g++/qplatformdefs.h`.
- No local macro overrides or extra platform typedefs.

**Integration role**
- Keeps this device mkspec aligned with generic Linux/G++ low-level platform constants/types while allowing device-specific behavior to stay in `qmake.conf`.

**Risks**
- If Archos Gen8 needed nonstandard libc/kernel/platform defines, this file does not provide them.
- Any changes in upstream `linux-g++/qplatformdefs.h` propagate here automatically.

**Study notes**
- Useful signal: device specialization is build/config-focused, not C/C++ platform-def header-focused.
- For portability debugging, inspect included `linux-g++/qplatformdefs.h` first before assuming device-local header issues.

