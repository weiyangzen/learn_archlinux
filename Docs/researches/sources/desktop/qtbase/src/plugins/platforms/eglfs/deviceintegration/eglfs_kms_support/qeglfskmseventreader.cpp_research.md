# Research: sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmseventreader.cpp

Source group: `group-014569-e77799fc7e42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/CMakeLists.txt`
- **Purpose:** Defines internal Qt module `EglFsKmsSupportPrivate` for EGLFS+KMS platform support.
- **Important symbols/configuration:**  
  - `qt_internal_add_module(...)` with `CONFIG_MODULE_NAME eglfs_kms_support` and `INTERNAL_MODULE`.  
  - `DEFINES QT_EGL_NO_X11` hard-disables X11 assumptions.  
  - `NO_GENERATE_CPP_EXPORTS` indicates private/internal linkage style.
- **Dependencies:** `Libdrm::Libdrm`, `Qt::Core`, `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::KmsSupportPrivate`, `Qt::EglFSDeviceIntegrationPrivate`.
- **Integration role:** Build-time wiring for the whole KMS device integration layer used by EGLFS backends.
- **Risks:** Tight coupling to Qt private modules and libdrm ABI; private module APIs may change between Qt versions.
- **Study notes:** This file is the dependency map for all runtime behavior in the rest of this group.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsdevice.cpp`
- **Purpose:** Implements `QKmsDevice` hooks for registering/updating/removing KMS-backed screens in Qt’s window system.
- **Important symbols/configuration:**  
  - `registerScreen`, `unregisterScreen`, `updateScreen`, `updateScreenOutput`.  
  - Uses `QWindowSystemInterface::handleScreenAdded/Removed/GeometryChange`.
- **Dependencies:** `QEglFSKmsScreen`, Qt GUI private platform internals, base `QKmsDevice`.
- **Integration role:** Bridge between low-level KMS output state changes and Qt’s high-level screen topology events.
- **Risks:** Heavy `static_cast` assumptions (`QPlatformScreen*` must really be `QEglFSKmsScreen*`); sibling cleanup and geometry notifications rely on correct call order.
- **Study notes:** Geometry change emission is conditional (`before != after`), so downstream updates depend on accurate `rawGeometry()` behavior.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsdevice_p.h`
- **Purpose:** Private class declaration for `QEglFSKmsDevice`.
- **Important symbols/configuration:** Overrides four lifecycle methods from `QKmsDevice` related to screen management.
- **Dependencies:** `qeglfsglobal_p.h`, `QtKmsSupport/private/qkmsdevice_p.h`.
- **Integration role:** Defines the interface contract fulfilled in `qeglfskmsdevice.cpp`.
- **Risks:** Private header (`not part of Qt API`) means source compatibility is not guaranteed.
- **Study notes:** Useful anchor for understanding which responsibilities are delegated to device subclasses vs. base KMS support.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmseventreader.cpp`
- **Purpose:** Implements DRM event-thread handling for page-flip completion and wait/wake synchronization.
- **Important symbols/configuration:**  
  - `pageFlipHandler(...)` callback passed to `drmHandleEvent`.  
  - `QEglFSKmsEventHost` arrays: `completedFlips[MAX_FLIPS]`, `pendingFlipWaits[MAX_FLIPS]` (`MAX_FLIPS=32`).  
  - Custom event `RegisterWaitFlipEvent` for thread-safe registration via `postEvent`.
- **Dependencies:** Qt threading/events (`QThread`, `QSocketNotifier`, `QCoreApplication`, `QMutex`, `QWaitCondition`), libdrm event API, `QEglFSKmsScreen`.
- **Integration role:** Decouples DRM fd read loop from rendering/control threads and provides wait-for-flip signaling plumbing.
- **Risks:**  
  - Fixed-size tracking arrays can overflow under high screen count or misuse; warns then degrades behavior.  
  - Lifetime sensitivity around `user_data` pointer; mitigated by `isScreenKnown()` check but still fragile.  
  - Possible lost/late wakeups if registration/completion ordering is mishandled outside this unit.
- **Study notes:** Key concurrency mechanism: completion is recorded first, then `updateStatus()` matches against pending waits.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmseventreader_p.h`
- **Purpose:** Declares event host, reader thread, and manager wrapper for KMS page-flip event processing.
- **Important symbols/configuration:**  
  - `QEglFSKmsEventHost::MAX_FLIPS = 32`.  
  - `QEglFSKmsEventReaderThread(int fd)` owns fd-bound event loop thread.  
  - `QEglFSKmsEventReader` lifecycle: `create/destroy/startWaitFlip`.
- **Dependencies:** Qt object/thread primitives.
- **Integration role:** Public-private boundary for consumers needing page-flip wait registration without handling DRM directly.
- **Risks:** Raw pointers to mutex/condition/key require strict external ownership discipline.
- **Study notes:** Struct-style host + manual arrays indicate performance/simplicity bias over dynamic containers.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmshelpers_p.h`
- **Purpose:** Small utility for converting DRM FourCC integer to 4-character string.
- **Important symbols/configuration:** `inline QString q_fourccToString(uint code)`.
- **Dependencies:** `QString`.
- **Integration role:** Diagnostic/helper utility likely used for logging pixel format identifiers.
- **Risks:** Assumes byte-oriented ASCII-like interpretation; non-printable bytes can produce unclear output.
- **Study notes:** Pure header-inline helper, no state or side effects.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsintegration.cpp`
- **Purpose:** Core EGLFS KMS device integration implementation (`QEglFSDeviceIntegration` subclass).
- **Important symbols/configuration:**  
  - Logging category `qLcEglfsKmsDebug`.  
  - Lifecycle: `platformInit()` creates screen config + opens DRM device, `platformDestroy()` closes/cleans.  
  - GL format policy in `surfaceFormatFor(...)`: GLES + double buffer + RGB888.  
  - `nativeResourceForIntegration`: `"dri_fd"`, optional `"dri_atomic_request"` under `QT_CONFIG(drm_atomic)`.  
  - `nativeResourceForScreen`: `"dri_crtcid"`, `"dri_connectorid"`.
- **Dependencies:** Qt platform integration interfaces, `QKmsDevice`, `QKmsScreenConfig`, libdrm headers, screen class.
- **Integration role:** Main adapter tying Qt platform abstraction to DRM/KMS device/screen primitives.
- **Risks:**  
  - `qFatal` on DRM open failure (hard process abort).  
  - Pointer/integer casts for native resources are ABI-sensitive patterns.  
  - `waitForVSync` assumes valid `QWindow->screen()->handle()` chain and correct type.
- **Study notes:** `usesDefaultScreen() == false` indicates explicit multi-screen management by KMS device logic.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsintegration_p.h`
- **Purpose:** Private declaration of abstract KMS integration base used by concrete EGLFS KMS backends.
- **Important symbols/configuration:**  
  - Pure virtual `createDevice()`; overridable `createScreenConfig()`.  
  - Stores `m_device` and `m_screenConfig`.  
  - Declares exported logging category.
- **Dependencies:** `QEglFSDeviceIntegration`, Qt Core types/logging.
- **Integration role:** Defines extension points for backend-specific KMS device construction while centralizing common behavior.
- **Risks:** Abstract contract requires subclasses to honor initialization/destruction sequencing.
- **Study notes:** Good entry point for mapping subclass responsibilities in other directories.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsscreen.cpp`
- **Purpose:** Implements KMS-backed `QEglFSScreen` behavior: geometry, modes, EDID metadata, power state, and VT-interrupt restore handling.
- **Important symbols/configuration:**  
  - Global screen registry with mutex: `s_screens` + `isScreenKnown()` for callback safety.  
  - `QEglFSKmsInterruptHandler` listens to `QFbVtHandler::interrupted/aboutToSuspend` and calls `restoreMode()`.  
  - `rawGeometry()` supports headless mode using `screenConfig()->headlessSize()`.  
  - Pixel format mapping from DRM FourCC to `QImage::Format`.  
  - `refreshRate()` fallback to 60 Hz.
- **Dependencies:** `QEglFSKmsDevice`, `QKmsOutput`, Qt GUI/private integration classes, FB VT handler, DRM mode structs.
- **Integration role:** Per-output representation consumed by Qt screen system and device/integration layers.
- **Risks:**  
  - `waitForFlip()` and `pageFlipped()` are empty in base class; behavior relies on subclass overrides for timing-sensitive flows.  
  - Format mapping is intentionally approximate per comment.  
  - Global registry correctness depends on constructor/destructor always running on expected paths.
- **Study notes:** EDID parsing is debug-level only on failure, suggesting non-fatal metadata robustness philosophy.

---

### `sources/desktop/qtbase/src/plugins/platforms/eglfs/deviceintegration/eglfs_kms_support/qeglfskmsscreen_p.h`
- **Purpose:** Private declaration of KMS screen class and its overridable/extended behavior.
- **Important symbols/configuration:**  
  - Virtual hooks: `waitForFlip()`, `pageFlipped(...)`.  
  - State holders: `QKmsOutput m_output`, `QEdidParser m_edid`, sibling list, `PowerState`, headless flag.
- **Dependencies:** `qeglfsscreen_p.h`, `qkmsdevice_p.h`, `qedidparser_p.h`, Qt Core/GUI types.
- **Integration role:** Interface between KMS output state and Qt screen abstraction, with extension points for backend-specific sync behavior.
- **Risks:** Extensive mutable state and raw pointer members (`m_device`, `m_interruptHandler`) require careful lifecycle management.
- **Study notes:** Header clarifies which screen properties are computed (`rawGeometry`, `format`, DPI/orientation) vs. delegated to output/device.

