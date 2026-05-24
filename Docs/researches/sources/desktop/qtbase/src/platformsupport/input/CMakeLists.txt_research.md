# Research: sources/desktop/qtbase/src/platformsupport/input/CMakeLists.txt

Source group: `group-014503-e448eaeb8e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/platformsupport/input/CMakeLists.txt`

### Purpose
Defines the internal Qt module `InputSupportPrivate` for platform input handling backends, and conditionally composes sources/libs based on Qt feature flags (evdev, libinput, tslib, VxWorks evdev, Integrity HID, etc.).

### Important Symbols / Configuration
- `qt_internal_add_module(InputSupportPrivate ...)`
  - `STATIC`, `INTERNAL_MODULE`, `CONFIG_MODULE_NAME input_support`
  - Public deps: `Qt::CorePrivate`, `Qt::DeviceDiscoverySupportPrivate`, `Qt::GuiPrivate`
  - `QT_NO_CAST_FROM_ASCII`, PCH set, no generated cpp exports.
- Package discovery:
  - `qt_find_package(Libinput MODULE)`, `XKB`, `Tslib`, `Mtdev`.
- Feature-gated composition via many `qt_internal_extend_target(...)` blocks:
  - `QT_FEATURE_evdev`: keyboard/mouse/touch evdev handlers/managers.
  - `QT_FEATURE_evdev && QT_FEATURE_tabletevent`: evdev tablet support.
  - `QT_FEATURE_evdev && QT_FEATURE_libudev`: links `PkgConfig::Libudev`.
  - `QT_FEATURE_evdev && QT_FEATURE_mtdev`: links `PkgConfig::Mtdev`.
  - `QT_FEATURE_vxworksevdev`: VxWorks keyboard/mouse/touch implementation.
  - `QT_FEATURE_tslib`: adds tslib adapter, links `PkgConfig::Tslib`.
  - `QT_FEATURE_libinput`: libinput handlers + `Libinput::Libinput` + `PkgConfig::Libudev`.
  - `QT_FEATURE_libinput && QT_FEATURE_xkbcommon`: adds `XKB::XKB`.
  - Shared helper sources enabled when any of `evdev/libinput/vxworksevdev` is on.
  - `QT_FEATURE_integrityhid`: adds Integrity HID manager and `integrityhid` lib.

### Dependencies
- Internal Qt private modules: Core, GUI, device discovery.
- External/system libs (conditional): `libinput`, `libudev`, `xkbcommon`, `tslib`, `mtdev`, `integrityhid`.

### Integration Role
Acts as the build-time switchboard for Qt platform input support: selects backend-specific source trees and links required system libraries so higher-level platform plugins can use a unified private input-support module.

### Risks / Observations
- Repeated `Libudev` linkage conditions (both `evdev+tabletevent+libudev` and `evdev+libudev`) may be intentional redundancy but is easy to misread/duplicate further.
- Heavy feature-flag matrix increases risk of untested build combinations.
- Uses private/internal module APIs, so refactors in private Qt internals can break this target.
- External pkg-config/CMake package naming consistency is critical (`PkgConfig::...` vs imported targets like `Libinput::Libinput`, `XKB::XKB`).

### Study Notes
- To understand runtime behavior, follow source groups referenced here:
  - `evdev*`, `libinput*`, `vx*`, `shared/*`, `tslib/*`, `integrityhid/*`.
- For platform bring-up/debugging, map enabled `QT_FEATURE_*` flags to which handlers/managers are compiled in.
- Shared utilities (`shared/qevdevutil*`, `qfdcontainer*`, `qoutputmapping*`, etc.) are likely common abstraction points across backends.

