# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/qeglfsmaliintegration.cpp

Source group: `group-014571-efc595fbe70b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/CMakeLists.txt`
- **Purpose**: Defines the `QEglFSMaliIntegrationPlugin` build target for Qt’s EGLFS device integration layer, producing plugin `qeglfs-mali-integration`.
- **Important configuration/symbols**:
  - `PLUGIN_TYPE egldeviceintegrations` wires it into EGLFS device integration discovery.
  - `DEFINES QT_EGL_NO_X11` enforces non-X11 EGL path.
  - `INCLUDE_DIRECTORIES ../../api` pulls shared eglfs integration API headers.
- **Dependencies**:
  - Public/private Qt modules: `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::EglFSDeviceIntegrationPrivate`.
- **Integration role**: Build-system registration point that makes runtime plugin loading possible.
- **Risks**:
  - Heavy reliance on private Qt APIs (`*Private`) increases churn risk across Qt internals.
  - Hardcoded compile define may limit portability if X11-backed variants are needed.
- **Study notes**:
  - For plugin loading/debugging, this file is the first place to verify output name/type alignment with runtime key metadata.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/eglfs_mali.json`
- **Purpose**: Provides plugin key metadata.
- **Important configuration/symbols**:
  - `"Keys": ["eglfs_mali"]` is the runtime selector token.
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "eglfs_mali.json")` in plugin entrypoint.
- **Integration role**: Connects runtime key lookup to this plugin implementation.
- **Risks**:
  - Key mismatch with expected platform selection would make plugin undiscoverable.
- **Study notes**:
  - Cross-check key usage against EGLFS selection mechanism and environment/config conventions.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/qeglfsmaliintegration.cpp`
- **Purpose**: Implements Mali-specific EGLFS integration behavior for init and native window lifecycle.
- **Important symbols/configuration**:
  - `QEglFSMaliIntegration::platformInit()`:
    - Calls base `QEglFSDeviceIntegration::platformInit()`.
    - Opens `/dev/fb0`, reads `fb_var_screeninfo` (`FBIOGET_VSCREENINFO`), then forces 32-bit ARGB channel layout and writes back (`FBIOPUT_VSCREENINFO`).
  - `shadow_fbdev_window` struct with `width/height` used as `EGLNativeWindowType` payload.
  - `createNativeWindow(...)` allocates and fills `shadow_fbdev_window`.
  - `destroyNativeWindow(...)` frees allocated native window memory.
- **Dependencies**:
  - Linux framebuffer/ioctl APIs: `<linux/fb.h>`, `ioctl`, `/dev/fb0`.
  - Qt Unix safety wrappers: `qt_safe_open`, `qt_safe_close` from `<private/qcore_unix_p.h>`.
  - EGLFS base class contract from `QEglFSDeviceIntegration`.
- **Integration role**: Device-specific low-level bridge between Qt EGLFS and Mali/fbdev-style native window expectations.
- **Risks**:
  - If `qt_safe_open` fails, code still issues `ioctl(fd, ...)` with `fd == -1` (warning logged but no early return).
  - Framebuffer mode forcing is global/system-level and may conflict with other display assumptions.
  - Uses `malloc/free` and C-style casts; correctness depends on strict create/destroy pairing.
  - Comment “double buffer mode” warning text is misleading vs. actual ARGB mode write.
- **Study notes**:
  - Confirm expected EGL native window type for target Mali stack; this lightweight struct pattern is platform-convention dependent.
  - Investigate whether modern DRM/KMS paths supersede this fbdev behavior in current deployments.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/qeglfsmaliintegration.h`
- **Purpose**: Declares `QEglFSMaliIntegration` as a `QEglFSDeviceIntegration` subclass.
- **Important symbols**:
  - Overrides: `platformInit()`, `createNativeWindow(...)`, `destroyNativeWindow(...)`.
- **Dependencies**:
  - Private header `private/qeglfsdeviceintegration_p.h`.
- **Integration role**: Contract declaration used by plugin factory and EGLFS runtime.
- **Risks**:
  - Private API inheritance ties ABI/source compatibility to Qt internals.
- **Study notes**:
  - Minimal header; behavior is entirely in `.cpp`, so review override expectations in base class docs/source.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_mali/qeglfsmalimain.cpp`
- **Purpose**: Plugin entrypoint registering Mali integration with Qt plugin system.
- **Important symbols/configuration**:
  - `QEglFSMaliIntegrationPlugin : QEglFSDeviceIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(IID QEglFSDeviceIntegrationFactoryInterface_iid FILE "eglfs_mali.json")`.
  - `create()` returns `new QEglFSMaliIntegration`.
- **Dependencies**:
  - Qt plugin macros (`Q_OBJECT`, `Q_PLUGIN_METADATA`), factory interface from private EGLFS integration headers.
  - JSON metadata file key.
- **Integration role**: Runtime factory that instantiates the integration when `eglfs_mali` key is selected.
- **Risks**:
  - Any IID/metadata mismatch breaks plugin loading silently except for runtime diagnostics.
- **Study notes**:
  - Plugin bootstrap is straightforward; most behavioral debugging should focus on integration implementation and key selection path.

