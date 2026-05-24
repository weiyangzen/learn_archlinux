# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmintegration.cpp

Source group: `group-014567-8e1085b491c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/CMakeLists.txt`
- Purpose: Builds the EGLFS KMS+GBM private support module and the `qeglfs-kms-integration` plugin.
- Important symbols/configuration: `qt_internal_add_module(EglFsKmsGbmSupportPrivate)`, `qt_internal_add_plugin(QEglFSKmsGbmIntegrationPlugin)`, `PLUGIN_TYPE egldeviceintegrations`, `QT_EGL_NO_X11`.
- Dependencies: `Libdrm`, `gbm`, Qt private modules (`CorePrivate`, `GuiPrivate`, `EglFS*Private`, `KmsSupportPrivate`).
- Integration role: Wires implementation units (cursor/device/integration/screen/window) into a loadable EGLFS device integration plugin.
- Risks: Heavy reliance on private Qt modules makes ABI/API churn likely across Qt versions.
- Study notes: Module split cleanly separates reusable support code from plugin entrypoint.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/eglfs_kms.json`
- Purpose: Plugin metadata key map.
- Important symbols/configuration: `"Keys": ["eglfs_kms"]`.
- Dependencies: Consumed by Qt plugin loader via `Q_PLUGIN_METADATA`.
- Integration role: Selects this backend when `eglfs_kms` device integration is requested.
- Risks: Key mismatch would silently prevent plugin selection.
- Study notes: Minimal manifest; all behavior is in C++ plugin class.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmcursor.cpp`
- Purpose: Hardware cursor implementation for KMS/GBM across virtual sibling screens.
- Important symbols/configuration: `QEglFSKmsGbmCursor`, state machine (`CursorDisabled/PendingHidden/...`), env vars `QT_QPA_EGLFS_HIDECURSOR`, `QT_QPA_EGLFS_CURSOR`; DRM caps `DRM_CAP_CURSOR_WIDTH/HEIGHT`.
- Dependencies: `gbm_bo_*`, `drmModeSetCursor/drmModeMoveCursor`, `QInputDeviceManager`, cursor atlas JSON+image loading.
- Integration role: Shared/global or per-screen cursor engine used by GBM screens; reacts to pointer device presence and pointer events.
- Risks: Runtime dependence on cursor atlas resource validity; cursor clipping when image > HW cursor size; multi-screen state transitions can fail per-CRTC with warnings only.
- Study notes: Good fallback behavior (disable cursor on atlas load failure) and explicit hide/show logic tied to device hotplug.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmcursor_p.h`
- Purpose: Private declarations for GBM cursor and pointer-device listener.
- Important symbols/configuration: `QEglFSKmsGbmCursorDeviceListener`, `QEglFSKmsGbmCursor`, `CursorAtlas`, `CursorState`, `reevaluateVisibilityForScreens()`.
- Dependencies: `QPlatformCursor`, `QInputDeviceManager`, `gbm`.
- Integration role: Defines cursor API consumed by device/screen classes.
- Risks: Private header contract only; binary/internal compatibility is not stable.
- Study notes: Encapsulates atlas metadata and hotspot list in one struct, simplifying runtime cursor shape mapping.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmdevice.cpp`
- Purpose: DRM device lifecycle, GBM device creation, event-reader setup, and global cursor ownership.
- Important symbols/configuration: `open()/close()`, `createGlobalCursor()/destroyGlobalCursor()`, `usesEventReader()`, env `QT_QPA_EGLFS_KMS_NO_EVENT_READER_THREAD`.
- Dependencies: `qt_safe_open/close`, `gbm_create_device`, `QEglFSKmsEventReader`, `QEglFSKmsGbmScreen`.
- Integration role: Central backend device object returned by integration; mediates screens and shared cursor behavior.
- Risks: Cursor lifetime tied to screen unregister order; delayed cursor creation workaround (`QTimer::singleShot(1)`) indicates platform timing sensitivity.
- Study notes: Handles headless transition by destroying global cursor; recreates cursor on sibling when source screen unregisters.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmdevice_p.h`
- Purpose: Private class definition for GBM-backed KMS device subclass.
- Important symbols/configuration: `QEglFSKmsGbmDevice : QEglFSKmsDevice`, `m_gbm_device`, `m_eventReader`, `m_globalCursor`.
- Dependencies: Base KMS device/event reader private headers, cursor private header, `gbm`.
- Integration role: Declares override points for screen creation/registration and native display exposure.
- Risks: Tight coupling to multiple private subsystems (device, cursor, event thread).
- Study notes: Makes event reader availability explicit via `usesEventReader()` and accessor.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmintegration.cpp`
- Purpose: EGLFS KMS+GBM integration implementation (display creation, device discovery, window/surface/cursor strategy, present path).
- Important symbols/configuration: `createDisplay()` with `eglGetPlatformDisplayEXT` fallback, `createDevice()`, `presentBuffer()`, env vars `QT_QPA_EGLFS_HOTPLUG_ENABLED`, `QT_QPA_EGLFS_KMS_CONFIG`, `QT_QPA_KMS_CONFIG`.
- Dependencies: EGL extension querying, `QDeviceDiscovery`, optional `QFileSystemWatcher`, `QEglFSKmsGbmDevice/Screen/Window`.
- Integration role: Top-level policy object used by plugin to instantiate and drive GBM/KMS runtime.
- Risks: Hotplug/config reload requires app-side window management; failures can be behavioral rather than hard errors.
- Study notes: Device path resolution prefers explicit config, else first discovered video node; offscreen native window uses 1x1 GBM surface.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmintegration_p.h`
- Purpose: Private interface declaration for GBM integration class.
- Important symbols/configuration: Overrides for display/offscreen window/cursor/present/window/device creation; members `m_deviceDiscovery`, optional `m_kmsConfigWatcher`.
- Dependencies: `QEglFSKmsIntegration` private base, optional filesystem watcher feature flag.
- Integration role: Declares the concrete integration used by plugin factory.
- Risks: Optional watcher path guarded by build-time feature; behavior differs by Qt config.
- Study notes: Small header; most operational complexity is in `.cpp`.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmmain.cpp`
- Purpose: Plugin entrypoint and factory binding.
- Important symbols/configuration: `QEglFSKmsGbmIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "eglfs_kms.json")`, `create() -> new QEglFSKmsGbmIntegration`.
- Dependencies: Qt plugin interface for EGLFS device integrations.
- Integration role: Registers the GBM backend with Qt’s plugin system.
- Risks: Metadata IID/JSON mismatch would break plugin discovery.
- Study notes: Pure factory shim; no runtime logic beyond object creation.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmscreen.cpp`
- Purpose: Per-screen GBM surface management, framebuffer mapping, mode setting, page flips, and clone synchronization.
- Important symbols/configuration: `createSurface()/resetSurface()`, `flip()/waitForFlip()/updateFlipStatus()`, `ensureModeSet()`, clone structures, env vars `QT_QPA_EGLFS_KMS_ZPOS`, `QT_QPA_EGLFS_KMS_BLEND_OP`.
- Dependencies: `gbm_surface_*`, `drmModeAddFB2`, `drmModeSetCrtc`, `drmModePageFlip`, optional atomic KMS path, event reader coordination.
- Integration role: Core render-present bridge from EGL buffers to KMS scanout, including multi-output clone handling.
- Risks: Documented broken atomic+cloning path; complex async flip state can deadlock/time out; reset logic intentionally keeps `m_gbm_bo_next` for busy-device mitigation (fragile lifecycle area).
- Study notes: Includes multiple fallback paths for surface creation (native visual, explicit format, modifiers), and strong diagnostics around flip/mode failures.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmscreen_p.h`
- Purpose: Private declaration of GBM screen subclass state and flip/cursor/cloning mechanisms.
- Important symbols/configuration: `m_gbm_surface`, current/next BO pointers, flip mutex/condvar, `FrameBuffer`, clone tracking, `needsNewModeSetForNextFb`.
- Dependencies: `QEglFSKmsScreen` private base, `gbm`, Qt sync primitives.
- Integration role: Defines storage and hooks for KMS present pipeline implementation.
- Risks: Stateful concurrency primitives require strict call ordering; errors likely subtle under multithreaded/multi-output loads.
- Study notes: `gbmFlags()` is virtual, enabling derived tuning of BO usage flags.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmwindow.cpp`
- Purpose: EGL window-surface creation tied to screen-owned GBM surface; teardown/reset path.
- Important symbols/configuration: `resetSurface()`, `invalidateSurface()`, `eglCreatePlatformWindowSurfaceEXT` fallback to `eglCreateWindowSurface`, optional protected content attribute.
- Dependencies: `QEglFSKmsGbmScreen::createSurface/resetSurface`, EGL extension lookup, `QEglFSDeviceIntegration::chooseConfig`.
- Integration role: Per-Qt-window wrapper that binds EGL surface creation to GBM screen resources.
- Risks: Extension-dependent behavior changes surface creation path; protected content silently downgraded if unsupported.
- Study notes: Enforces one fullscreen window per screen assumption via direct use of screen’s GBM surface.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms/qeglfskmsgbmwindow_p.h`
- Purpose: Private declaration of GBM-specific EGLFS window subclass.
- Important symbols/configuration: `QEglFSKmsGbmWindow`, held `m_integration` pointer, destructor calls `destroy()`.
- Dependencies: `QEglFSWindow` private base.
- Integration role: Minimal specialization point for surface lifecycle overrides.
- Risks: Lifetime correctness depends on inherited `QEglFSWindow::destroy()` semantics and screen/device ordering.
- Study notes: Lightweight wrapper; implementation complexity intentionally resides in `.cpp` and screen/integration classes.

