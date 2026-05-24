# Research: sources/desktop/qtbase/src/platformsupport/kmsconvenience/qkmsdevice_p.h

Source group: `group-014515-7b7d3fc316b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/platformsupport/kmsconvenience/CMakeLists.txt`

- **Purpose**: Defines internal static Qt module `KmsSupportPrivate` (config name `kms_support`) that packages KMS/DRM convenience code for platform backends.
- **Important symbols/config**:
  - `qt_find_package(Libdrm MODULE)` makes libdrm a required dependency.
  - `qt_internal_add_module(KmsSupportPrivate ... INTERNAL_MODULE STATIC ...)`.
  - Sources are limited to `qkmsdevice.cpp` + `qkmsdevice_p.h`.
  - `QT_NO_CAST_FROM_ASCII` enforced in this module.
  - `NO_GENERATE_CPP_EXPORTS` indicates private/internal usage only.
- **Dependencies**:
  - `Libdrm::Libdrm`
  - `Qt::CorePrivate`, `Qt::GuiPrivate`
- **Integration role**: Build-time glue for Qt platform plugins/backends (e.g., eglfs/kms paths) to share common KMS device/screen orchestration code without exposing public API.
- **Risks**:
  - Private module API can change across Qt versions; downstream/private consumers must track internal changes.
  - Hard dependency on libdrm availability and compatible headers.
- **Study notes**:
  - Entry point for understanding compile/link boundary: everything in this folder is intentionally private infrastructure, not stable app-facing API.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/kmsconvenience/qkmsdevice.cpp`

- **Purpose**: Implements DRM/KMS device orchestration:
  - Connector/CRTC/mode selection
  - Plane discovery/assignment
  - Screen creation/update/hotplug flow
  - KMS JSON config/env parsing
  - Atomic request helpers (when enabled)
- **Important symbols/configuration**:
  - Core classes implemented: `QKmsDevice`, `QKmsScreenConfig`, `QKmsOutput`.
  - Key methods:
    - `createScreens()`, `checkConnectedScreens()`, `updateScreens()`, `registerScreens()`
    - `createScreenInfoForConnector(...)` (mode/pixel-format/plane selection heart)
    - `discoverPlanes()`, `enumerateProperties(...)`
    - Atomic: `threadLocalAtomicRequest/Commit/Reset`
  - Mode config parsing supports: `off|preferred|current|skip|WxH|WxH@R|modeline`.
  - JSON config loaded from env file path:
    - `QT_QPA_EGLFS_KMS_CONFIG` or fallback `QT_QPA_KMS_CONFIG`.
    - Parses `headless`, `headlessSize`, `hwcursor`, `pbuffers`, `device`, `separateScreens`, `virtualDesktopLayout`, `outputs[]`.
  - Runtime env knobs include:
    - Physical size overrides: `QT_QPA_EGLFS_PHYSICAL_WIDTH/HEIGHT`, `QT_QPA_PHYSICAL_WIDTH/HEIGHT`
    - Connector/plane forcing: `QT_QPA_EGLFS_KMS_CONNECTOR_INDEX`, `QT_QPA_EGLFS_KMS_PLANE_INDEX`, `QT_QPA_EGLFS_KMS_PLANES_FOR_CRTCS`
    - Atomic toggle: `QT_QPA_EGLFS_KMS_ATOMIC`
    - Hotplug startup headless fallback: `QT_QPA_EGLFS_HOTPLUG_ENABLED`
- **Dependencies**:
  - libdrm C API (`drmMode*`, plane/object properties, atomic commit).
  - QtCore/QtGui internals (`QPlatformScreen`, `QCursor`, JSON, env APIs, logging).
  - Compile-time gate: `QT_CONFIG(drm_atomic)`.
- **Integration role**:
  - Serves as reusable base logic for backend-specific subclasses that implement platform hooks:
    - Open/close DRM fd, native display, concrete `createScreen()`, register/unregister/update screens.
  - Manages lifecycle continuity during hotplug/layout changes (including temporary headless screen to avoid zero-screen state).
- **Risks**:
  - **Resource ownership complexity**: many raw DRM pointers; leaks/double-free risk if subclass contracts are violated.
  - **Global env-driven behavior** can create non-obvious runtime differences.
  - **CRTC/plane assignment heuristics** are intentionally simple; multi-display edge cases may mis-pick without explicit config.
  - **Config parse tolerance** falls back silently in some invalid cases (warnings only), which can hide misconfiguration.
  - **Hotplug/update transitions** mutate allocator/plane state temporarily; failure paths are subtle.
- **Study notes**:
  - Read `createScreenInfoForConnector()` first, then `registerScreens()`, then hotplug paths.
  - Track three state maps carefully: `m_crtc_allocator`, `m_planes[*].activeCrtcId`, `m_registeredScreens`.
  - Understand how `saved_crtc` preservation is handled across updates to avoid mode-restore regressions.

---

## FILE: `sources/desktop/qtbase/src/platformsupport/kmsconvenience/qkmsdevice_p.h`

- **Purpose**: Private header declaring KMS convenience data structures and abstract device contract for Qt platform backends.
- **Important symbols/configuration**:
  - `QKmsScreenConfig`: parsed configuration state and output map.
  - `QKmsPlane`: DRM plane metadata + property IDs (rotation, src/crtc coords, zpos, blend, etc.).
  - `QKmsOutput`: per-output state (connector/crtc ids, modes, saved CRTC, format, cloning, atomic property ids, plane link).
  - `QKmsDevice`:
    - Abstract ops: `open()`, `close()`, `nativeDisplay()`, `createScreen()`, `registerScreen(...)`.
    - Shared orchestration methods declared for implementation in `.cpp`.
    - Internal state: fd/path/atomic capability, CRTC allocation bitmask, discovered planes, registered screens, optional headless screen.
  - Compatibility macros define missing DRM constants for older headers.
- **Dependencies**:
  - Qt private GUI headers + QPA screen API.
  - libdrm headers (`xf86drm.h`, `xf86drmMode.h`, `drm_fourcc.h`).
  - `QThreadStorage` for per-thread atomic request caching.
- **Integration role**:
  - Contract boundary between generic KMS logic and backend-specific subclasses.
  - Encapsulates enough DRM metadata for both legacy and atomic modesetting paths.
- **Risks**:
  - Private API warning applies: not stable across Qt releases.
  - Several structs hold raw DRM pointers; lifecycle discipline is required.
  - `QKmsOutput::available_planes` stores copies while `eglfs_plane` is pointer to shared `m_planes` entry; easy to misuse if refactoring.
- **Study notes**:
  - Treat this as the schema for `.cpp` behavior; field-level understanding is necessary before modifying hotplug, cloning, or atomic property flows.


