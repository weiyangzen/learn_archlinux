# Research: sources/desktop/kwin/src/backends/libinput/libinput_logging.cpp

Source group: `group-011243-5c41ebef3c2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/backends/libinput/CMakeLists.txt`
- **Purpose:** Build wiring for KWin’s libinput backend module.
- **Important symbols/config:** `qt_generate_dbus_interface(device.h org.kde.kwin.InputDevice.xml OPTIONS -A)`, custom target `KWinInputDBusInterfaces`, install to `${KDE_INSTALL_DBUSINTERFACEDIR}`, `target_sources(kwin ...)`, `target_link_libraries(... Libinput::Libinput)`.
- **Dependencies:** Qt DBus codegen, Libinput CMake target, KDE install dirs.
- **Integration role:** Ensures DBus interface XML for `Device` is generated, built every time, and installed for external consumers.
- **Risks:** Manual DBus manager adaptor in code and generated device XML can drift (interface/schema mismatch risk).
- **Study notes:** Confirm where `org.kde.kwin.InputDevice.xml` is consumed at runtime/tests.

## FILE: `sources/desktop/kwin/src/backends/libinput/connection.cpp`
- **Purpose:** Central event pump and device manager between libinput `Context` and KWin input signals.
- **Important symbols/config:** `ConnectionAdaptor` (`org.kde.KWin.InputDeviceManager` DBus), `Connection::create/setup/doSetup/handleEvent/processEvents`, `applyDeviceConfig`, `applyScreenToDevice`, `slotKGlobalSettingsNotifyChange`, `tabletToolPosition`, `devicePointToGlobalPosition`.
- **Dependencies:** `Context`, `Device`, `Event` hierarchy, `Session`, output/workspace classes (`BackendOutput`, `workspace()`, `kwinApp()`), DBus, KConfig, libinput C API.
- **Integration role:** Reads libinput fd via `QSocketNotifier`, queues events under mutex, emits typed per-device Qt signals (keyboard/pointer/touch/gestures/tablet/switch), applies per-device config and output mapping.
- **Risks:**
  - DBus unregister path differs from register path (`/org/kde/KWin/InputDevice` vs `/org/kde/KWin/InputDeviceManager`) and may leave stale object registration.
  - Output assignment fallback uses `outputs.front()`; unsafe if no outputs.
  - Uses magic constants in `slotKGlobalSettingsNotifyChange` (`type==3`, `arg==0`), brittle.
  - Event queue can grow if producer outpaces `processEvents`.
- **Study notes:** Verify threading model with `LibinputBackend` (where `processEvents()` is actually executed) and check output-empty behavior.

## FILE: `sources/desktop/kwin/src/backends/libinput/connection.h`
- **Purpose:** Public/control surface for libinput connection object.
- **Important symbols/config:** lifecycle (`create`, `setup`, `deactivate`), processing (`processEvents`), device queries (`devices`, `ListPointers/Keyboards/Touch`), signals (`deviceAdded`, `deviceRemoved`, `eventsRead`), mutexed queue.
- **Dependencies:** Qt object/threading primitives, `KSharedConfig`, `Context/Event/Device/TabletTool`, libinput tool handle.
- **Integration role:** Contract used by `LibinputBackend` to initialize, route events, and keep device list in sync.
- **Risks:** `m_udev` member appears unused in this class (possible leftover state/confusion).
- **Study notes:** Map ownership/thread affinity guarantees for `m_devices` and `m_tools`.

## FILE: `sources/desktop/kwin/src/backends/libinput/context.cpp`
- **Purpose:** Thin RAII wrapper around `libinput` context creation, seat assignment, fd access, restricted device open/close callbacks, suspend/resume.
- **Important symbols/config:** `libinputLogHandler`, `Context::initialize`, `s_interface`, `openRestricted/closeRestricted`, `HAVE_LIBINPUT_PLUGINS`, env var `KWIN_LIBINPUT_NO_PLUGINS`.
- **Dependencies:** libinput C API, KWin `Session` restricted-fd API, `Udev`, POSIX `open/fcntl/close`.
- **Integration role:** Supplies configured libinput context to `Connection`; delegates privileged fd handling to session backend (e.g., logind).
- **Risks:** `resume()`/`suspend()` ignore libinput return status; failure paths are mostly silent beyond open/fcntl errors.
- **Study notes:** Check whether plugin loading affects reproducibility/security hardening in deployments.

## FILE: `sources/desktop/kwin/src/backends/libinput/context.h`
- **Purpose:** Interface declaration for libinput context wrapper.
- **Important symbols/config:** conversion operators to `libinput*`, event retrieval API, static callback hooks, `m_nonRestrictedFds` tracking.
- **Dependencies:** libinput headers, `FileDescriptor` utility, `Session`, `Udev`.
- **Integration role:** Encapsulates libinput internals while exposing just enough for dispatcher layer.
- **Risks:** implicit `operator libinput*` increases convenience but also accidental raw API coupling.
- **Study notes:** Audit call sites for reliance on implicit conversion vs explicit methods.

## FILE: `sources/desktop/kwin/src/backends/libinput/device.cpp`
- **Purpose:** Implements `Device`/`TabletTool` behavior, capability detection, runtime setting application, config persistence, and per-device DBus object export.
- **Important symbols/config:** `ConfigKey`, `ConfigData` templates/specializations, `s_configData` map, calibration helpers (`setOrientedCalibrationMatrix`), pressure-curve serialization, output mapping setters, tablet mode tracking.
- **Dependencies:** libinput device config APIs, udev properties, KConfig, Qt DBus, KWin output/workspace/main app APIs.
- **Integration role:** Converts libinput device capabilities and controls into KWin `InputDevice` API + DBus properties/signals; persists user choices.
- **Risks:**
  - Very broad constructor side effects (hardware queries, DBus registration, config normalization) make lifecycle sensitive.
  - `writeEntry()` syncs each change, potentially high config I/O churn.
  - Mixed UUID/name output assignment logic can race with hotplug/reconfiguration if outputs change quickly.
  - `defaultPointerAccelerationToString()` returns current `m_pointerAcceleration` (not obvious “default” semantics).
- **Study notes:** Track which config keys are user-facing vs internal, and validate tablet pressure/input-area paths across libinput versions.

## FILE: `sources/desktop/kwin/src/backends/libinput/device.h`
- **Purpose:** Large public API + DBus property surface for input devices.
- **Important symbols/config:** extensive `Q_PROPERTY` declarations, capability queries, setters for libinput options, config load/save hooks, tablet/output/rotation/pressure APIs, many inline default-value adapters.
- **Dependencies:** `InputDevice` base, `BackendOutput`, libinput enums/types, KConfig, Qt meta-object/DBus system.
- **Integration role:** Main abstraction consumed by rest of KWin and external DBus clients for inspecting/configuring devices.
- **Risks:** Very large API surface increases regression risk; many enum casts from integers rely on caller correctness.
- **Study notes:** Keep a compatibility matrix of properties vs actual capability checks to avoid exposing unsupported controls.

## FILE: `sources/desktop/kwin/src/backends/libinput/events.cpp`
- **Purpose:** Event wrapper implementation translating raw libinput events into typed C++ objects.
- **Important symbols/config:** `Event::create` factory switch, typed wrappers (`KeyEvent`, `PointerEvent`, `TouchEvent`, gestures, tablet, switch), `Device::get()` lazy binding.
- **Dependencies:** libinput event APIs, `Device`, Qt types (`QPointF`, `QSize`).
- **Integration role:** Normalization layer consumed by `Connection::processEvents()` for type-safe handling/emission.
- **Risks:** Unknown/new libinput event types fall back to base `Event` and can be silently ignored downstream.
- **Study notes:** Compare handled event set with current libinput release to catch missing cases.

## FILE: `sources/desktop/kwin/src/backends/libinput/events.h`
- **Purpose:** Declarations for the libinput event wrapper hierarchy.
- **Important symbols/config:** base `Event` ownership model, per-type accessor APIs, inline conversions to libinput structs, tablet pad/tool helper accessors.
- **Dependencies:** `input.h` enums/types, libinput headers.
- **Integration role:** Defines the strongly-typed event contract used by connection processing logic.
- **Risks:** Multiple inline methods assume matching `type()` and depend on upstream `Q_ASSERT` correctness in callers.
- **Study notes:** Review whether additional explicit runtime guards are needed for release builds.

## FILE: `sources/desktop/kwin/src/backends/libinput/libinput_logging.cpp`
- **Purpose:** Defines logging category.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(KWIN_LIBINPUT, "kwin_libinput", QtWarningMsg)`.
- **Dependencies:** Qt logging framework.
- **Integration role:** Shared category used across context/connection/device for filtered diagnostics.
- **Risks:** Default threshold at warning may hide useful info unless category rules are adjusted.
- **Study notes:** Document recommended logging rules for debugging input issues.

## FILE: `sources/desktop/kwin/src/backends/libinput/libinput_logging.h`
- **Purpose:** Logging category declaration header.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_LIBINPUT)`.
- **Dependencies:** `QDebug`, `QLoggingCategory`.
- **Integration role:** Included wherever libinput backend logging is needed.
- **Risks:** Minimal.
- **Study notes:** None beyond standard Qt logging usage.

## FILE: `sources/desktop/kwin/src/backends/libinput/libinputbackend.cpp`
- **Purpose:** Backend integration class bridging libinput connection with generic `InputBackend`.
- **Important symbols/config:** worker thread `m_thread`, `m_connection` creation/move, signal wiring for `eventsRead` and device add/remove, `initialize`, `updateScreens`, destructor cleanup order.
- **Dependencies:** `InputBackend`, `LibInput::Connection`, `Device`, Qt threading/signals.
- **Integration role:** Entry point used by KWin core to start libinput handling and forward device lifecycle events.
- **Risks:** `eventsRead` is connected to a lambda with `this` context and `Qt::QueuedConnection`; this can execute `m_connection->processEvents()` from the backend object’s thread rather than connection thread (thread-affinity subtlety worth validating).
- **Study notes:** Confirm intended threading semantics with runtime thread checks or existing tests.

## FILE: `sources/desktop/kwin/src/backends/libinput/libinputbackend.h`
- **Purpose:** Declaration of `LibinputBackend`.
- **Important symbols/config:** inherits `InputBackend`, owns `QThread m_thread` and `LibInput::Connection *m_connection`.
- **Dependencies:** core input backend API, Qt thread class.
- **Integration role:** Public backend type plugged into KWin backend selection.
- **Risks:** Raw pointer ownership relies on destructor sequence correctness.
- **Study notes:** Verify no shutdown races when session/backend teardown overlaps input hotplug.

