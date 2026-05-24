# Research: sources/desktop/plasma-desktop/kcms/libkwindevices/devicesmodel.cpp

Source group: `group-011891-f5e787568931`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/kcms/libkwindevices/CMakeLists.txt`
- **Purpose**: Builds `libkwindevices` as a static helper library for KCMs that manage KWin input devices.
- **Important symbols/config**:
  - `ecm_qt_declare_logging_category(...)` defines `LIBKWINDEVICES` logging category and generated header `kwindevices-logging.h`.
  - `qt_add_dbus_interface(... "${KWIN_INPUTDEVICE_INTERFACE}" InputDevice_interface)` generates Qt DBus proxy code from an interface XML path provided by `KWIN_INPUTDEVICE_INTERFACE`.
  - `add_library(kwindevices STATIC ...)` + `POSITION_INDEPENDENT_CODE ON` allows linking static code into shared modules.
- **Dependencies**: `Qt::Core`, `Qt::DBus`, `Qt::Gui`, ECM macro support, DBus XML interface input.
- **Integration role**: Produces the core model/device abstraction reused by Plasma KCM code rather than exposing a standalone shared ABI.
- **Risks**:
  - Build depends on externally defined `KWIN_INPUTDEVICE_INTERFACE`; missing/wrong value breaks interface generation.
  - Static library means symbols are bundled per consumer; ABI/versioning handled at consumer level.
- **Study notes**: Track where `KWIN_INPUTDEVICE_INTERFACE` is set (parent CMake) to understand generated DBus API surface.

---

### FILE: `sources/desktop/plasma-desktop/kcms/libkwindevices/devicesmodel.cpp`
- **Purpose**: Implements `DevicesModel` (`QAbstractListModel`) that discovers and tracks KWin input devices over session DBus, filtered by type and optional property constraints.
- **Important symbols/config**:
  - DBus constants: service `org.kde.KWin`, manager path `/org/kde/KWin/InputDevice`, interface `org.kde.KWin.InputDeviceManager`.
  - Constructor selects one of `ListPointers`, `ListKeyboards`, `ListTouch` based on `Kind`.
  - Live updates via DBus signals: `deviceAdded(QString)` / `deviceRemoved(QString)`.
  - Roles: `Qt::DisplayRole` (name), `DeviceRole` (QObject*), `SysNameRole`.
  - `errorString` captures initial list-call failure text.
- **Dependencies**: `InputDevice_interface` proxy class, local `InputDevice`, Qt DBus, Qt model/view framework, logging category.
- **Integration role**: Acts as the bridge between KWin’s runtime device inventory and QML/UI consumers needing per-device objects and save/default/load orchestration.
- **Risks**:
  - Startup only stores error text; no retry/reconnect logic if KWin/DBus unavailable initially.
  - Filtering uses dynamic DBus property reads by key (`property(qUtf8Printable(key))`), so typoed keys silently exclude devices.
  - `deviceAdded` type checks are runtime DBus calls; transient DBus failures may drop additions.
- **Study notes**:
  - Model keeps a parallel `m_deviceSysNames` for lookup/removal stability.
  - `needsSaveChanged` is re-emitted from child devices, enabling aggregate dirty-state handling in UI.

---

### FILE: `sources/desktop/plasma-desktop/kcms/libkwindevices/devicesmodel.h`
- **Purpose**: Declares the list model API for device collections (pointers/keyboards/touch) with optional filter map and model roles for UI binding.
- **Important symbols/config**:
  - `enum Roles`: `DeviceRole`, `SysNameRole`.
  - `enum class Kind`: `Pointers`, `Keyboards`, `Touch`.
  - Public workflow methods: `load()`, `save()`, `defaults()`, `isSaveNeeded()`, `isDefaults()`, `errorString()`.
  - `Q_SCRIPTABLE InputDevice *deviceAt(int row)` exposes row lookup to script/QML consumers.
- **Dependencies**: `QAbstractListModel`, `QVariantMap`, `QStringList`, forward-declared `InputDevice`, STL `unique_ptr` vector.
- **Integration role**: Stable interface for KCM/QML layers to render device lists and drive batch apply/reset behavior.
- **Risks**:
  - `addDevice` declaration uses parameter name `sysname` while implementation uses `sysName` (cosmetic, not functional).
  - `deviceAt` relies on caller row validity except explicit `-1` guard.
- **Study notes**: Role names and `Kind` are `Q_ENUM`, so both are introspectable from QML/metatype system.

---

### FILE: `sources/desktop/plasma-desktop/kcms/libkwindevices/inputdevice.cpp`
- **Purpose**: Implements mutable device state wrapper that caches DBus-backed properties, tracks unsaved edits, and commits/reset/loads configuration.
- **Important symbols/config**:
  - Constructs `OrgKdeKWinInputDeviceInterface` at `/org/kde/KWin/InputDevice/<dbusName>`.
  - Connects many property-changed signals to `needsSaveChanged`; also forwards `currentModesChanged` from DBus interface.
  - State lifecycle:
    - `load()` => reset in-memory values from saved/current DBus values.
    - `defaults()` => reset editable fields to default values.
    - `save()` => write changed values via property wrappers.
  - Matrix helpers serialize/deserialize calibration matrices as 16 comma-separated floats.
- **Dependencies**: Generated DBus interface class, Qt containers/types (`QList`, `QMatrix4x4`, `QRectF`), C++ ranges algorithms.
- **Integration role**: Per-device domain object consumed by `DevicesModel` and UI for editing and applying hardware settings.
- **Risks**:
  - `isSaveNeeded()` checks `m_mapToWorkspace.changed()` twice (redundant; low risk but indicates maintenance drift).
  - `deserializeMatrix()` accepts malformed floats via `toFloat()` defaulting behavior; invalid tokens may become 0 silently.
  - `setCalibrationMatrix()` and `resetCalibrationMatrix()` save immediately, unlike most other setters (behavioral asymmetry).
- **Study notes**: Good spot to validate consistency of “deferred save” semantics across all properties.

---

### FILE: `sources/desktop/plasma-desktop/kcms/libkwindevices/inputdevice.h`
- **Purpose**: Defines `InputDevice` QObject API and a generic internal `Prop<T>` abstraction for DBus property read/cache/default/supported/save behavior.
- **Important symbols/config**:
  - Extensive `Q_PROPERTY` surface for UI: identity (`sysName`, `name`), booleans/features, areas, pressure ranges, tablet pad mode data, virtual-device flag.
  - `Prop<T>` template encapsulates:
    - lazy value fetch from DBus meta-property,
    - support gating (`supports...` function pointers),
    - default retrieval,
    - changed tracking vs `m_configValue`,
    - `save()` through `QMetaProperty::write`.
  - Uses DBus property names directly (e.g., `"orientationDBus"`, `"tabletToolIsRelative"`, `"deviceGroupId"`), tying behavior to interface schema.
- **Dependencies**: Generated `InputDevice_interface.h`, Qt meta-object/property system, optional caching (`std::optional`), logging category.
- **Integration role**: Central abstraction layer that keeps KCM logic mostly declarative while delegating transport details to generic property wrappers.
- **Risks**:
  - Strong runtime coupling to DBus meta-property names; rename/removal in interface can assert-fail (`Q_ASSERT(idx >= 0)`).
  - `Prop::set()` asserts `isSupported()`; misuse on unsupported properties could crash in debug builds.
  - File starts with a BOM character before comment; usually harmless but can cause tooling edge cases.
- **Study notes**:
  - `Prop<T>` is the key mechanism to understand for behavior changes.
  - Compare which properties have support/default callbacks vs plain properties to identify editable vs read-only semantics.

