# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdintegration.cpp

Source group: `group-014572-62d072a0c34e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/CMakeLists.txt)
- Purpose: Declares the `QEglFSOpenWFDIntegrationPlugin` build target for Qt’s EGLFS device integration plugin set.
- Important symbols/config: `OUTPUT_NAME qeglfs-openwfd-integration`, `PLUGIN_TYPE egldeviceintegrations`, sources (`qeglfsopenwfdintegration.*`, `qeglfsopenwfdmain.cpp`), include path `../../api`.
- Dependencies: Links `Qt::Core`, `Qt::Gui`, and private Qt internals (`Qt::CorePrivate`, `Qt::GuiPrivate`, `Qt::EglFSDeviceIntegrationPrivate`), indicating tight coupling to Qt platform internals.
- Integration role: Produces a loadable EGLFS backend plugin discoverable via Qt’s plugin system.
- Risks: Use of private Qt libs means higher ABI/churn risk across Qt versions.
- Study notes: Good entry point for understanding plugin packaging and where runtime registration hooks into code (`qeglfsopenwfdmain.cpp`).

### [sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/eglfs_openwfd.json](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/eglfs_openwfd.json)
- Purpose: Plugin metadata key declaration.
- Important symbols/config: `"Keys": ["eglfs_openwfd"]`.
- Dependencies: Consumed by `Q_PLUGIN_METADATA(... FILE "eglfs_openwfd.json")` in plugin main.
- Integration role: Key used by Qt’s EGLFS device integration factory selection.
- Risks: Key mismatch would make plugin undiscoverable/unused.
- Study notes: Validate runtime selection path by tracing where EGLFS reads integration keys.

### [sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdintegration.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdintegration.cpp)
- Purpose: Implements OpenWFD-backed EGLFS device integration lifecycle: init display/device/port, create native window resources, and teardown.
- Important symbols/config:
  - Hard limits: `MAX_NUM_OF_WFD_*` constants for devices/pipelines/ports/modes/buffers.
  - Internal structs: `wfd_buffer_t`, `wfd_window_t` used as native window payload.
  - Env vars: `QT_OPENWFD_CLIENT_ID` (parsed base-16), `QT_OPENWFD_PIPELINE_ID` (parsed base-10).
  - Format forcing: `surfaceFormatFor()` sets RGBA 8:8:8:8.
- Dependencies:
  - OpenWFD APIs from `wfd.h`/`wfdext2.h` (`wfdCreateDevice`, `wfdCreatePort`, `wfdCreatePipeline`, `wfdCreateWFDEGLImages`, `wfdDeviceCommit`, etc.).
  - Qt EGLFS base (`QEglFSDeviceIntegration`) and Qt platform types (`QPlatformWindow`, `QSurfaceFormat`).
- Integration role:
  - `platformInit()` establishes device + first port/mode and powers on the port.
  - `createNativeWindow()` builds pipeline, enables alpha/transparency, allocates triple-buffered WFD EGL images/sources, commits port, returns opaque native window pointer.
  - `destroyNativeWindow()` destroys pipeline and frees native window struct.
  - `platformDestroy()` destroys port/device.
- Risks:
  - Array bounds risk: enumerated counts (`numPorts`, `numPipelines`, `numPortModes`, `numDevs`) are not clamped to corresponding `MAX_*` array sizes before writes.
  - Selection assumptions: always uses first port/mode/pipeline fallback; no capability validation.
  - Resource lifecycle: no explicit destruction of per-buffer `WFDSource`/EGL image handles visible here; potential leak unless driver/device teardown implicitly cleans up.
  - Error handling strategy is fail-fast (`qFatal`) for many runtime failures.
  - `size` argument to `createNativeWindow()` is unused; actual size fixed to selected port mode.
- Study notes: Most behavior is hardware-policy in this file; for display mode/pipeline selection flexibility, this is the main extension point.

### [sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdintegration.h](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdintegration.h)
- Purpose: Declares `QEglFSOpenWFDIntegration` class interface over `QEglFSDeviceIntegration`.
- Important symbols/config:
  - Overrides lifecycle and native window hooks (`platformInit`, `platformDestroy`, `createNativeWindow`, `destroyNativeWindow`, `platformDisplay`, `screenSize`).
  - `#define WFD_WFDEXT_PROTOTYPES` before including WFD headers (enables extension prototypes).
  - State fields: `mScreenSize`, `mNativeDisplay`, `mDevice`, `mPort`, `mPipeline`.
- Dependencies: Qt private EGLFS integration header + OpenWFD headers.
- Integration role: Defines the contract used by plugin factory and EGLFS runtime.
- Risks: Stores a single `mPipeline` member, so multi-window/multi-pipeline concurrency may be constrained by design.
- Study notes: Header confirms backend is tightly stateful and device-global rather than per-window isolated.

### [sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdmain.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_openwfd/qeglfsopenwfdmain.cpp)
- Purpose: Registers the OpenWFD EGLFS integration as a Qt plugin.
- Important symbols/config:
  - `QEglFSOpenWFDIntegrationPlugin : QEglFSDeviceIntegrationPlugin`.
  - `Q_PLUGIN_METADATA(IID QEglFSDeviceIntegrationFactoryInterface_iid FILE "eglfs_openwfd.json")`.
  - `create()` returns `new QEglFSOpenWFDIntegration`.
- Dependencies: Qt plugin/moc system and EGLFS device integration factory interface.
- Integration role: Entry point loaded by Qt plugin infrastructure; binds JSON key to concrete integration class.
- Risks: Minimal logic; primary failure mode is metadata/IID/key mismatch.
- Study notes: This file is factory wiring only; functional behavior is entirely in `qeglfsopenwfdintegration.cpp`.

