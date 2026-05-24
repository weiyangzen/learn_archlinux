# Research: sources/desktop/qtbase/mkspecs/devices/integrity-armv8-drive-cx/qplatformdefs.h

Source group: `group-013753-4225d47ff8b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-drive-cx/qmake.conf`

**Purpose**  
Device mkspec for building Qt on 64-bit Tegra X1 DRIVE CX targets running Vibrante Integrity, with EGLFS + OpenGL ES2 setup.

**Important symbols / configuration**
- `load(device_config)` and `load(qt_config)`: hooks into Qt’s device and configure-time mkspec pipeline.
- `include(../../common/ghs-integrity-armv8.conf)`: inherits common Green Hills/Integrity ARMv8 toolchain settings.
- `DEFINES += WIN_INTERFACE_CUSTOM`: enables a custom compile-time define for this target profile.
- `QT_QPA_DEFAULT_PLATFORM = eglfs`: default Qt platform plugin is fullscreen EGLFS.
- `EGLFS_DEVICE_INTEGRATION = eglfs_kms_egldevice`: selects EGLFS backend integration plugin.
- `QMAKE_LIBS_EGL` and `QMAKE_LIBS_OPENGL_ES2`: large NVIDIA/Integrity-specific link set; ES2 reuses EGL list.
- `VIBRANTE_INTEGRITY_PDK_TOPDIR` drives:
  - `QMAKE_INCDIR`, `QMAKE_LIBDIR`
  - `QMAKE_INCDIR_EGL`, `QMAKE_LIBDIR_EGL`
  - `QMAKE_INCDIR_OPENGL_ES2`, `QMAKE_LIBDIR_OPENGL_ES2`
- `defineTest(qtConfSanitizeMkspec)`: hard validation that `-device-option VIBRANTE_INTEGRITY_PDK_TOPDIR=...` is provided.

**Dependencies**
- Qt mkspec infrastructure (`device_config`, `qt_config`).
- Shared ARMv8 Integrity config file.
- Vibrante Integrity PDK headers/libs.
- NVIDIA graphics/runtime libs listed in `QMAKE_LIBS_EGL`.

**Integration role**
- Acts as the device-specific bridge between Qt configure/build logic and the vendor SDK/toolchain layout.
- Encodes platform plugin choice and link graph needed for EGL/ES2 runtime on this hardware/OS stack.

**Risks / watch points**
- Highly path-sensitive: missing/wrong `VIBRANTE_INTEGRITY_PDK_TOPDIR` fails configure.
- Heavy hardcoded lib list can break with SDK version drift or renamed vendor libs.
- Assumes EGLFS/KMS-EGLDevice path; non-matching runtime stack may fail at platform init.
- Static build usage in example suggests larger risk of unresolved transitive link deps.

**Study notes**
- Cross-check with `../../common/ghs-integrity-armv8.conf` for compiler/sysroot/toolchain flags.
- Verify availability/ABI compatibility of each `-l...` library in the targeted PDK.
- Confirm `eglfs_kms_egldevice` plugin is built/enabled in the Qt configuration.

---

### `sources/desktop/qtbase/mkspecs/devices/integrity-armv8-drive-cx/qplatformdefs.h`

**Purpose**  
Per-device `qplatformdefs.h` shim that delegates to shared Integrity platform definitions.

**Important symbols / configuration**
- Only meaningful directive:  
  `#include "../../common/integrity/qplatformdefs.h"`
- Standard include guard `QPLATFORMDEFS_H`.

**Dependencies**
- Relies entirely on common Integrity platform header for low-level platform macros/types.
- No device-local overrides in this file.

**Integration role**
- Satisfies Qt mkspec expected file layout while reusing common Integrity behavior.
- Keeps device profile aligned with shared platform ABI/config definitions.

**Risks / watch points**
- Relative include path coupling to tree structure.
- If DRIVE CX needs board-specific platform macro differences, this file currently provides none.

**Study notes**
- Inspect `../../common/integrity/qplatformdefs.h` for actual syscall/CRT/IO macro mappings.
- Compare with other device `qplatformdefs.h` files to identify where board-specific overrides are typically introduced.

