# Research: sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_vxworks_p.h

Source group: `group-014501-d4224f3e471e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/CMakeLists.txt`
- **Purpose:** Builds internal static module `DeviceDiscoverySupportPrivate` and selects one backend implementation at compile time.
- **Important symbols/config:** `qt_internal_add_module(...)`, `CONFIG_MODULE_NAME devicediscovery_support`, `INTERNAL_MODULE`, `QT_NO_CAST_FROM_ASCII`, `Qt::CorePrivate`.
- **Backend selection logic:**
  - `QT_FEATURE_libudev` -> udev backend (`qdevicediscovery_udev.*`) + `PkgConfig::Libudev`.
  - `QT_FEATURE_evdev && !QT_FEATURE_libudev` -> static evdev scan backend (`qdevicediscovery_static.*`).
  - `!QT_FEATURE_evdev && !QT_FEATURE_libudev && !QT_FEATURE_vxworksevdev` -> dummy backend.
  - `QT_FEATURE_vxworksevdev` -> VxWorks backend.
- **Dependencies:** Qt build-system feature flags; optional libudev pkg-config target.
- **Integration role:** Central dispatch point deciding which `QDeviceDiscovery::create()` implementation gets compiled in.
- **Risks/study notes:** Backend precedence matters (`libudev` wins over evdev). Behavior differences across backends are expected and should be tested per target platform.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_dummy.cpp`
- **Purpose:** Minimal fallback backend when no evdev/libudev/VxWorks evdev support exists.
- **Important symbols:** `QDeviceDiscovery::create(...)` returns `QDeviceDiscoveryDummy`; `scanConnectedDevices()` returns empty list.
- **Dependencies:** Only internal base class/header.
- **Integration role:** Guarantees API object creation even on unsupported platforms; no real discovery.
- **Risks/study notes:** Silent “no devices found” semantics can mask platform config issues unless higher layers log missing input devices.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_dummy_p.h`
- **Purpose:** Private class declaration for dummy backend.
- **Important symbols:** `class QDeviceDiscoveryDummy : public QDeviceDiscovery`, override of `scanConnectedDevices()`.
- **Dependencies:** `qdevicediscovery_p.h`, QObject/Q_OBJECT machinery.
- **Integration role:** Private implementation detail; not Qt public API.
- **Risks/study notes:** Standard private-header warning applies; ABI/API unstable by design.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_p.h`
- **Purpose:** Common private interface and type system for all discovery backends.
- **Important symbols/config:**
  - Device path/prefix macros: `QT_EVDEV_DEVICE_PATH`, `QT_DRM_DEVICE_PATH`, etc.
  - `QDeviceType` enum and `QDeviceTypes` flags (`Device_InputMask`, `Device_VideoMask`).
  - Factory: `static QDeviceDiscovery *create(...)`.
  - Contract: pure virtual `scanConnectedDevices()`.
  - Signals: `deviceDetected`, `deviceRemoved`, `deviceChanged`.
- **Dependencies:** QtCore (`QObject`, `QSocketNotifier`, `QStringList`, private `qglobal_p.h`).
- **Integration role:** Defines backend-independent contract used by platform/input subsystems.
- **Risks/study notes:** Macro-based path constants bake Linux-style device assumptions; backend-specific overrides compensate (e.g., VxWorks).

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_static.cpp`
- **Purpose:** Non-udev device discovery by scanning filesystem nodes and probing ioctl capabilities.
- **Important symbols/config:**
  - `QDeviceDiscovery::create(...)` -> `QDeviceDiscoveryStatic`.
  - `scanConnectedDevices()` scans `QT_EVDEV_DEVICE_PATH` and `QT_DRM_DEVICE_PATH` with `QDirListing`.
  - `checkDeviceType(...)` uses `EVIOCGBIT` over `EV_ABS/EV_KEY/EV_REL` bitfields.
  - Heuristics: `KEY_Q` for keyboard, `REL_X/REL_Y + BTN_MOUSE` for mouse, ABS/BTN combos for touch/tablet, joystick button/axis checks.
- **Dependencies:** Linux/FreeBSD input headers, Unix open/close helpers (`qcore_unix_p.h`), `ioctl`, `fcntl`.
- **Integration role:** Provides portable-ish fallback where udev is unavailable but evdev nodes are readable.
- **Risks/study notes:**
  - Heuristic classification may mis-detect edge hardware.
  - Requires readable device nodes; permission/open failures reduce detection.
  - Static scan only; no runtime hotplug signaling in this backend code.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_static_p.h`
- **Purpose:** Private declaration for static backend.
- **Important symbols:** `QDeviceDiscoveryStatic`, `scanConnectedDevices()`, private `checkDeviceType(...)`.
- **Dependencies:** Base private header.
- **Integration role:** Backend class interface paired with static implementation file.
- **Risks/study notes:** Small surface; correctness concentrated in `checkDeviceType()` heuristics.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_udev.cpp`
- **Purpose:** Primary Linux backend with libudev enumeration plus hotplug monitoring.
- **Important symbols/config:**
  - Factory creates `QDeviceDiscoveryUDev` only if `udev_new()` succeeds.
  - Constructor sets netlink monitor, filters subsystems `input` and `drm`, attaches `QSocketNotifier`.
  - `scanConnectedDevices()` uses `udev_enumerate_*` with property filters (`ID_INPUT_*`) and DRM handling; supports `Device_DRM_PrimaryGPU` via PCI `boot_vga`.
  - `handleUDevNotification()` maps `add/remove/change` actions to Qt signals.
  - `checkDeviceType(...)` validates properties and includes keyboard capability-key check.
- **Dependencies:** `libudev`, Linux/FreeBSD input headers, Qt event loop/socket notifier/logging.
- **Integration role:** Full-featured backend for both initial discovery and live device change propagation.
- **Risks/study notes:**
  - Relies on udev metadata quality (`ID_INPUT_*` properties).
  - Uses old-style `SIGNAL/SLOT` macros; type-safety lower than function-pointer connect syntax.
  - `startWatching()/stopWatching()` are declared in header but not implemented/used here (possible leftover API surface).

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_udev_p.h`
- **Purpose:** Private class declaration for udev backend.
- **Important symbols:** `QDeviceDiscoveryUDev`, `handleUDevNotification()` slot, raw pointers to `udev`, `udev_monitor`, `QSocketNotifier`.
- **Dependencies:** `libudev.h`, base private header, Qt object system.
- **Integration role:** Owns udev context/monitor lifecycle for runtime discovery events.
- **Risks/study notes:** Raw-pointer lifecycle is manual; destructor cleanup must remain consistent with constructor early-return paths.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_vxworks.cpp`
- **Purpose:** VxWorks-specific backend using VxWorks evdev capability ioctl.
- **Important symbols/config:**
  - Factory returns `QDeviceDiscoveryVxWorks`.
  - Scans `/input/` for input devices; returns fixed `/dev/dri/card0` for video mask.
  - `checkDeviceType(...)` probes `EV_DEV_IO_GET_CAP` and classifies via `EV_DEV_KEY/REL/ABS`.
- **Dependencies:** `evdevLib.h`, Unix open/close helpers, `fcntl`, Qt logging/core.
- **Integration role:** Platform-specific alternative to Linux evdev/udev backends.
- **Risks/study notes:**
  - Hardcoded DRM node (`/dev/dri/card0`) assumes a single known path.
  - Comment notes expected open failures during scan; behavior intentionally noisier at debug level.
  - Detection heuristics are simpler than Linux static backend and may miss nuanced device classes.

---

### `sources/desktop/qtbase/src/platformsupport/devicediscovery/qdevicediscovery_vxworks_p.h`
- **Purpose:** Private declaration for VxWorks backend.
- **Important symbols:** `QDeviceDiscoveryVxWorks`, `scanConnectedDevices()`, private `checkDeviceType(...)`.
- **Dependencies:** Base private header.
- **Integration role:** Class interface for VxWorks implementation.
- **Risks/study notes:** Include guard/name comments still use `STATIC` wording, suggesting copy/adapted header lineage; low functional risk but maintenance clarity issue.

