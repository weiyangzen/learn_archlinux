# Research: sources/desktop/qtbase/mkspecs/devices/linux-arm-amlogic-8726M-g++/qeglfshooks_8726m.cpp

Source group: `group-013756-f8542a3b0511`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/mkspecs/devices/linux-arm-amlogic-8726M-g++/qeglfshooks_8726m.cpp`

**Purpose**
- Implements an `EGLFS` platform hook class (`QEglFS8726MHooks`) for the Amlogic 8726M device mkspec, providing screen-size detection and native window lifecycle.

**Important symbols / behavior**
- `QEglFS8726MHooks : public QEglFSHooks`
  - `screenSize()`: opens `/dev/fb0`, queries `FBIOGET_VSCREENINFO`, returns `QSize(xres, yres)`.
  - `createNativeWindow(...)`: allocates `fbdev_window`, sets `width/height`, returns as `EGLNativeWindowType`.
  - `destroyNativeWindow(...)`: deletes native window.
- Global registration:
  - `QEglFS8726MHooks eglFS8726MHooks;`
  - `QEglFSHooks *platformHooks = &eglFS8726MHooks;` (binds this hook implementation into eglfs platform hook mechanism).

**Dependencies**
- Qt private EGLFS hook API: `private/qeglfshooks_p.h`.
- Linux framebuffer API: `<linux/fb.h>`, `open/ioctl/close`.
- EGL fbdev native window struct: `<EGL/fbdev_window.h>`.

**Integration role**
- Coupled with mkspec `qmake.conf` via `EGLFS_PLATFORM_HOOKS_SOURCES`; compiled only for this device target to customize Qt’s default EGLFS behavior.

**Risks**
- Hard dependency on `/dev/fb0`; nonstandard framebuffer paths or permissions cause `qFatal` (process abort).
- Uses `qFatal` for runtime probing errors; no fallback path.
- As shown, `createNativeWindow` redeclares `window` (`fbdev_window *window`) with same name as parameter, which would be a compile error unless actual source differs.
- `delete window` assumes `EGLNativeWindowType` is pointer-compatible with allocated type.

**Study notes**
- Verify expected ABI for `EGLNativeWindowType` on this BSP.
- Check whether modern Qt EGLFS integrations replaced this hook pattern with device integration plugins.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-arm-amlogic-8726M-g++/qmake.conf`

**Purpose**
- Defines qmake toolchain and platform settings for cross-compiling Qt/apps to Linux ARM Amlogic 8726M using GCC and EGLFS.

**Important symbols / configuration**
- Build system defaults:
  - `MAKEFILE_GENERATOR = UNIX`
  - `CONFIG += incremental`, `QMAKE_INCREMENTAL_STYLE = sublib`
- Common includes:
  - `linux.conf`, `gcc-base-unix.conf`, `g++-unix.conf`
- Device sanity test:
  - `defineTest(qtConfSanitizeMkspec) { deviceSanityCheckCompiler() }`
- Cross toolchain mapping via `CROSS_COMPILE` prefix:
  - `QMAKE_CC/CXX/LINK/... = $${CROSS_COMPILE}...`
- ARM tuning flags:
  - `-mfloat-abi=softfp -mfpu=neon -mcpu=cortex-a9`
- EGLFS hook wiring:
  - `EGLFS_PLATFORM_HOOKS_SOURCES = $$PWD/qeglfshooks_8726m.cpp`
- Runtime platform default:
  - `QT_QPA_DEFAULT_PLATFORM = eglfs`
- Final config load:
  - `load(qt_config)`

**Dependencies**
- Relies on qmake feature files and device config loader (`load(device_config)`).
- Requires properly exported `CROSS_COMPILE` toolchain prefix.

**Integration role**
- Central glue that ties compiler/binutils, CPU flags, and EGLFS device hooks into Qt build generation for this board profile.

**Risks**
- CPU/FPU flags are hardware-specific; mismatch can break binary compatibility or runtime.
- `softfp` vs toolchain/sysroot ABI mismatch is a common failure point.
- Defaulting to `eglfs` may fail if target image expects X11/Wayland instead.

**Study notes**
- Confirm toolchain triple/ABI and sysroot match these flags.
- Validate whether `deviceSanityCheckCompiler()` catches ABI drift sufficiently.

---

## `sources/desktop/qtbase/mkspecs/devices/linux-arm-amlogic-8726M-g++/qplatformdefs.h`

**Purpose**
- Reuses standard Linux GCC platform definitions for this device mkspec.

**Important symbols / configuration**
- Single include:
  - `#include "../../linux-g++/qplatformdefs.h"`

**Dependencies**
- Inherits all platform macro/type/file-operation definitions from the generic `linux-g++` mkspec.

**Integration role**
- Avoids device-specific duplication; keeps this device profile aligned with shared Linux platform defs.

**Risks**
- Any required Amlogic-specific platform-def overrides are not present here; must be handled elsewhere if needed.

**Study notes**
- Useful signal that customization for this mkspec is focused in `qmake.conf` and EGLFS hooks, not low-level platform defs.

