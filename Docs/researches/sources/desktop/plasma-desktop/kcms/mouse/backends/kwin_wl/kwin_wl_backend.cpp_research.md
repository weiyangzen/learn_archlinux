# Research: sources/desktop/plasma-desktop/kcms/mouse/backends/kwin_wl/kwin_wl_backend.cpp

Source group: `group-011894-ccb87630c99f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/mouse/backends/kwin_wl/kwin_wl_backend.cpp`
- **Purpose**: Implements the Wayland/KWin mouse backend orchestration for the KCM: device discovery, hotplug handling, button-rebind persistence, and save/load/default lifecycle.
- **Important symbols/config**:
  - `KWinWaylandBackend::findDevices()` bootstraps `m_devices` from `KWinDevices::DevicesModel`.
  - `forAllDevices(bool (KWinWaylandDevice::*)())` applies `init/save/defaults` across devices without short-circuiting.
  - `mouseButtonRebindsConfigGroup()` uses `kcminputrc -> ButtonRebinds -> Mouse`.
  - `save()` writes `ExtraButtonN = ["Key", <portable-sequence>]` entries; deletes empty mappings.
  - `load()` reads `ExtraButton1..24`, validates `"Key"` format, converts via `QKeySequence::PortableText`.
  - Hotplug slots: `onDeviceRowsInserted`, `onDeviceRowsAboutToBeRemoved`.
- **Dependencies**:
  - Qt model/signals (`QAbstractItemModel`, `QModelIndex`, signal/slot wiring).
  - KDE config/i18n (`KSharedConfig`, `KConfigGroup`, `i18n`).
  - KWin device wrapper (`KWinWaylandDevice`) and discovery model (`KWinDevices::DevicesModel`).
- **Integration role**: This is the backend boundary between UI-facing `InputBackend` and per-device D-Bus operations in `KWinWaylandDevice`.
- **Risks**:
  - `load()` calls `forAllDevices(&KWinWaylandDevice::init)` (re-init, not “load from config”), which may overwrite in-memory edits if called unexpectedly.
  - Device removal save-state aggregation uses `deviceNeededSave &= dev->isSaveNeeded()` with initial `true`; semantics are “all removed needed save” rather than “any removed needed save”.
  - No explicit duplicate `sysName` guard when appending devices.
- **Study notes**:
  - Track signal chain: device `needsSaveChanged` -> backend `needsSaveChanged`.
  - Button mapping is backend-level config, distinct from per-device D-Bus properties.

## `sources/desktop/plasma-desktop/kcms/mouse/backends/kwin_wl/kwin_wl_backend.h`
- **Purpose**: Declares `KWinWaylandBackend` as an `InputBackend` implementation for KWin Wayland.
- **Important symbols/config**:
  - Overrides: `save/load/defaults/isSaveNeeded/errorString/deviceCount/inputDevices/buttonMapping/setButtonMapping`.
  - State: `m_devicesModel`, `m_devices` (`vector<unique_ptr<KWinWaylandDevice>>`), `m_buttonMapping`, `m_loadedButtonMapping`, `m_errorString`.
  - Private helpers: `findDevices`, `forAllDevices`, hotplug handlers, static config-group accessor.
- **Dependencies**:
  - Inherits cross-backend contract from `inputbackend.h`.
  - Requires `kwin_wl_device.h` and `KConfigGroup`.
- **Integration role**: Defines API surface used by KCM controller/view models while isolating Wayland/KWin specifics internally.
- **Risks**:
  - Raw pointer `m_devicesModel` relies on QObject parent ownership; safe if parenting is preserved.
  - Backend API mixes global mapping state and per-device state; callers must handle both save domains.
- **Study notes**:
  - Header comment on `forAllDevices` clarifies non-short-circuit behavior, useful for understanding full-batch save semantics.

## `sources/desktop/plasma-desktop/kcms/mouse/backends/kwin_wl/kwin_wl_device.cpp`
- **Purpose**: Implements per-device D-Bus property synchronization with KWin (`GetAll` on init, `Set` on save), plus defaults/reset logic and dirty-state checks.
- **Important symbols/config**:
  - `init()` calls `org.freedesktop.DBus.Properties.GetAll("org.kde.KWin.InputDevice")` on `/org/kde/KWin/InputDevice/<dbusName>`.
  - `valueLoader<T>` populates `Prop<T>` from `QVariantMap`; specialized `valueLoaderPart<Qt::MouseButtons>`.
  - `save()` writes only dirty props via `valueWriter`.
  - `defaults()` resets mutable properties to hardcoded/default-provided values.
  - `isSaveNeeded()` OR-reduces mutable property dirty flags.
- **Dependencies**:
  - Qt D-Bus (`QDBusMessage`, `QDBusReply`, `QDBusConnection`, `QDBusVariant`).
  - Logging category `KCM_MOUSE`.
  - Property container mechanics from header `Prop<T>`.
- **Integration role**: Leaf adapter translating KCM state mutations into concrete KWin D-Bus property writes.
- **Risks**:
  - `init()` requires many properties; missing one marks failure and logs critical, which can make backend brittle across KWin property schema drift.
  - `valueWriter` reports D-Bus errors but does not retry/rollback partial saves.
  - `defaults()` sets `m_leftHanded` to `false` rather than `leftHandedEnabledByDefault`; intentional or policy assumption.
- **Study notes**:
  - `success &= ...` pattern intentionally continues loading all properties to capture maximal state and diagnostics before returning.

## `sources/desktop/plasma-desktop/kcms/mouse/backends/kwin_wl/kwin_wl_device.h`
- **Purpose**: Declares `KWinWaylandDevice` and its strongly-typed property model (`Prop<T>`) for device capabilities, defaults, current values, change signals, and save tracking.
- **Important symbols/config**:
  - `Prop<T>` fields: `dbus`, `avail`, `old`, `val`, `changedSignalFunction`, `device`.
  - `Prop<T>::set(...)` emits property-specific signal plus `needsSaveChanged` when `avail` and value changed.
  - D-Bus property name mapping is centralized in member initializers (`u"pointerAcceleration"_s`, etc.).
  - Public API mirrors `InputDevice` feature set: enable/left-handed/middle emulation/acceleration profiles/natural scroll/scroll factor/scroll-on-button.
- **Dependencies**:
  - Inherits from `InputDevice` (signal contract and virtual API).
  - Uses Qt types (`QString`, `qreal`, `Qt::MouseButtons`) and `Qt::StringLiterals`.
- **Integration role**: Provides the typed in-memory state model consumed by backend/UI and serialized to KWin D-Bus by cpp implementation.
- **Risks**:
  - `Prop::set` ignores updates when `avail == false`; protects unsupported props but can hide logic errors if availability is unexpected.
  - Dual `set(const T&)` and `set(const Prop<T>&)` can obscure intent; only value copy semantics are used.
  - Availability and old/current comparison depend on successful `init`; failed init leaves partial/unsupported state.
- **Study notes**:
  - Good file to trace property-to-D-Bus key mapping quickly; each member initializer is effectively schema documentation.

