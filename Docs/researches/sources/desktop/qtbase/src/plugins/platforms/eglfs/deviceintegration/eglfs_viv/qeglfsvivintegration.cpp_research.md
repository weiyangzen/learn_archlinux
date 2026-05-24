# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/qeglfsvivintegration.cpp

Source group: `group-014574-8244767701a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/CMakeLists.txt`
- **Purpose**: Builds the `QEglFSVivIntegrationPlugin`, an EGLFS device-integration plugin targeting Vivante/EGL framebuffer paths.
- **Important symbols/config**
  - `qt_internal_add_plugin(...)` with `OUTPUT_NAME qeglfs-viv-integration`
  - `PLUGIN_TYPE egldeviceintegrations` (registers into EGLFS device integration plugin class)
  - Compile defs: `EGL_API_FB=1`, `LINUX=1` (enables Vivante framebuffer API expectations)
  - Includes `../../api` (shared EGLFS device-integration API headers)
- **Dependencies**
  - Private Qt internals: `Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::EglFSDeviceIntegrationPrivate`
  - Public Qt libs: `Qt::Core`, `Qt::Gui`
- **Integration role**: Wires source files into a loadable backend selected by EGLFS plugin infrastructure.
- **Risks**
  - Private Qt modules imply ABI/upgrade sensitivity.
  - Platform-specific compile defines may misfit non-Linux or unexpected Vivante stacks.
- **Study notes**
  - Confirm where `EGL_API_FB` gates code in Vivante headers/libs.
  - Track how plugin discovery maps output name vs JSON key at runtime.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/eglfs_viv.json`
- **Purpose**: Plugin metadata key registration.
- **Important symbols/config**
  - `"Keys": ["eglfs_viv"]`
- **Dependencies**: Consumed by `Q_PLUGIN_METADATA(... FILE "eglfs_viv.json")` in plugin entrypoint.
- **Integration role**: Runtime selection token for EGLFS device integration factory.
- **Risks**
  - Key mismatch with runtime config/env selection would make backend undiscoverable.
- **Study notes**
  - Locate where `eglfs_viv` is requested (env var, platform args, or config) in EGLFS loader code.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/qeglfsvivintegration.cpp`
- **Purpose**: Implements Vivante-specific EGLFS device integration lifecycle: init display, geometry query, native window create/destroy.
- **Important symbols/config**
  - `QEglFSVivIntegration::platformInit()`:
    - Calls base `QEglFSDeviceIntegration::platformInit()`.
    - Auto-sets `FB_MULTI_BUFFER=2` unless already set and unless `QT_EGLFS_IMX6_NO_FB_MULTI_BUFFER` disables it.
    - Uses `fbGetDisplay()` on Integrity; otherwise `fbGetDisplayByIndex(framebufferIndex())`.
    - Queries geometry via `fbGetDisplayGeometry(...)` into `mScreenSize`.
  - `platformDisplay()` returns cached `mNativeDisplay`.
  - `createNativeWindow(...)` uses `fbCreateWindow(...)`.
  - `destroyNativeWindow(...)` uses `fbDestroyWindow(...)`.
- **Dependencies**
  - Vivante EGL header/API: `<EGL/eglvivante.h>` (`fbGetDisplay*`, `fbCreateWindow`, etc.)
  - Qt EGLFS private base class and `framebufferIndex()`.
  - Integrity-specific external `VivanteInit()`.
- **Integration role**: Concrete backend binding Qt EGLFS abstractions to Vivante framebuffer-native handles.
- **Risks**
  - Environment mutation at runtime (`FB_MULTI_BUFFER`) can cause surprising global behavior.
  - No visible error handling around display/window API failures.
  - `mNativeDisplay` initialization depends on successful Vivante API calls; robustness unclear.
  - Platform branching (`Q_OS_INTEGRITY`) requires external symbol availability.
- **Study notes**
  - Audit callsites for failure propagation when `fbGetDisplay*`/`fbCreateWindow` returns invalid handles.
  - Verify threading expectations for framebuffer API and window lifecycle.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/qeglfsvivintegration.h`
- **Purpose**: Declares the Vivante EGLFS integration class implementing required device-integration overrides.
- **Important symbols/config**
  - Class `QEglFSVivIntegration : public QEglFSDeviceIntegration`
  - Overrides: `platformInit`, `screenSize`, `createNativeWindow`, `destroyNativeWindow`, `platformDisplay`
  - State: `QSize mScreenSize`, `EGLNativeDisplayType mNativeDisplay`
- **Dependencies**
  - `private/qeglfsdeviceintegration_p.h` (private Qt API)
  - EGL native type aliases (`EGLNativeDisplayType`, `EGLNativeWindowType`)
- **Integration role**: Contract surface between EGLFS plugin factory and Vivante-specific implementation.
- **Risks**
  - `mNativeDisplay` has no explicit in-class initialization; correctness relies on `platformInit()` ordering.
- **Study notes**
  - Check whether base class guarantees `platformInit()` before display/window usage in all flows.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_viv/qeglfsvivmain.cpp`
- **Purpose**: Plugin entrypoint that registers and instantiates the Vivante integration.
- **Important symbols/config**
  - `class QEglFSVivIntegrationPlugin : public QEglFSDeviceIntegrationPlugin`
  - `Q_PLUGIN_METADATA(IID QEglFSDeviceIntegrationFactoryInterface_iid FILE "eglfs_viv.json")`
  - `create()` returns `new QEglFSVivIntegration`
  - Includes generated MOC tail: `#include "qeglfsvivmain.moc"`
- **Dependencies**
  - Qt plugin system (`Q_OBJECT`, metadata IID)
  - EGLFS device integration plugin interface/private header
- **Integration role**: Factory bridge from Qt plugin loader to concrete backend object.
- **Risks**
  - Metadata/IID/JSON inconsistencies would break plugin load.
- **Study notes**
  - Cross-check IID string definition and loader expectations in EGLFS factory path.

