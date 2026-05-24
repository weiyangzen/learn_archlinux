# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_rcar/qeglfsrcarintegration.cpp

Source group: `group-014573-088e3f98a711`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_rcar/eglfs_rcar.json`
- **Purpose**: Qt plugin metadata declaring the EGLFS device integration key.
- **Important symbols/config**: `"Keys": ["eglfs_rcar"]` is the lookup token used by Qt’s EGLFS integration factory.
- **Dependencies**: Consumed by Qt plugin loader via `Q_PLUGIN_METADATA(... FILE "eglfs_rcar.json")`.
- **Integration role**: Binds runtime key selection (`eglfs_rcar`) to the plugin class implemented in `qeglfsrcarmain.cpp`.
- **Risks**: Key mismatch would make the backend undiscoverable.
- **Study notes**: This file is purely declarative; behavior is fully in C++ integration classes.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_rcar/qeglfsrcarintegration.cpp`
- **Purpose**: Implements Renesas R-Car specific EGLFS device integration lifecycle and native window setup.
- **Important symbols/config**:
  - `RCAR_DEFAULT_DISPLAY=1`, `RCAR_DEFAULT_WM_LAYER=2`.
  - `platformInit()` initializes base EGLFS, calls `PVRGrfxServerInit()`, reads framebuffer size, initializes WM device/screen.
  - Env vars: `QT_QPA_WM_DISP_ID` (display id), `QT_QPA_WM_LAYER` (Z layer).
  - `getWMColorFormat(const QSurfaceFormat&)` maps Qt buffer sizes to `r_wm_WinColorFmt_t`.
  - `createNativeWindow(...)` allocates `EGLNativeWindowTypeREL`, fills geometry/buffer/surface fields, creates/enables WM window, registers VBLANK.
  - `destroyNativeWindow(...)` disables/deletes window, deinitializes device, frees memory.
- **Dependencies**:
  - Qt internals: `QEglFSDeviceIntegration`, `q_screenSizeFromFb`, `QSurfaceFormat`, `QPlatformWindow`.
  - EGL: `EGL/egl.h`.
  - Platform/vendor APIs from `INTEGRITY.h` and `EGL/eglext_REL.h`: `R_WM_*`, `EGLNativeWindowTypeREL`, `PVRGrfxServerInit`.
  - C runtime: `malloc/free/memset/usleep`.
- **Integration role**: Core backend logic that translates Qt EGLFS abstractions into R-Car WM device/window operations.
- **Risks**:
  - Heavy `qFatal` usage: unsupported formats or WM failures hard-abort process.
  - `destroyNativeWindow(EGLNativeWindowType window)` ignores `window` parameter and uses `mNativeWindow`.
  - Single `mNativeWindow` member suggests no multi-window safety.
  - Repeated `R_WM_DevDeinit` during window destruction may couple device lifetime to one window.
  - `usleep(100000)` timing dependency is fragile.
  - `malloc` result not checked for null.
- **Study notes**:
  - Buffer count behavior is unusual: default swap maps to triple buffering (`BufNum=3`), else uses enum value directly.
  - Color format support is strict and limited to specific RGBA layouts.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_rcar/qeglfsrcarintegration.h`
- **Purpose**: Declares `QEglFSRcarIntegration` class interface for the R-Car EGLFS backend.
- **Important symbols/config**:
  - Overrides: `platformInit`, `screenSize`, `createNativeWindow`, `destroyNativeWindow`, `platformDisplay`.
  - State: `mScreenSize`, `mNativeDisplay`, `mNativeWindow`, `mNativeDisplayID`.
- **Dependencies**:
  - Qt private EGLFS interface: `private/qeglfsdeviceintegration_p.h`.
  - Vendor EGL extension type: `EGL/eglext_REL.h`.
- **Integration role**: Contract layer between Qt’s plugin factory and backend implementation.
- **Risks**:
  - Include guard name (`QEGLFSVIVINTEGRATION_H`) appears copy-pasted/misnamed, which is maintainability noise and could conflict if duplicated elsewhere.
  - Raw pointer ownership (`EGLNativeWindowTypeREL *mNativeWindow`) requires careful lifecycle handling.
- **Study notes**: Minimal class surface; most behavior is in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_rcar/qeglfsrcarmain.cpp`
- **Purpose**: Registers the R-Car integration as a Qt plugin and instantiates it.
- **Important symbols/config**:
  - `QEglFSRcarIntegrationPlugin` inherits `QEglFSDeviceIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(... FILE "eglfs_rcar.json")` links plugin to metadata key.
  - `create()` returns `new QEglFSRcarIntegration`.
- **Dependencies**:
  - Qt plugin system/macros (`Q_OBJECT`, `Q_PLUGIN_METADATA`).
  - `INTEGRITY.h` and EGLFS private plugin interface.
- **Integration role**: Entry point that makes backend loadable by Qt at runtime.
- **Risks**:
  - Depends on private Qt headers (`private/qeglfsdeviceintegration_p.h`), so ABI/API stability is limited across Qt versions.
- **Study notes**: Very thin factory wrapper; no custom logic beyond object creation.

