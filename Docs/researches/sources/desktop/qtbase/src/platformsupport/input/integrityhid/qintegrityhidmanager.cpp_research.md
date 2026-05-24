# Research: sources/desktop/qtbase/src/platformsupport/input/integrityhid/qintegrityhidmanager.cpp

Source group: `group-014508-d8f904edd5bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/platformsupport/input/integrityhid/qintegrityhidmanager.cpp`

- **Purpose**
  - Implements an INTEGRITY OS HID event loop that discovers HID drivers/devices and forwards HID mouse-like input into Qt via `QWindowSystemInterface::handleMouseEvent(...)`.

- **Important symbols / configuration**
  - `IntNotifier`: base wrapper around INTEGRITY activity objects (`CreateActivity`, `CloseActivity`), with pure virtual `process_event()` and `async_wait()`.
  - `HIDDriverHandler`: one per `HIDDriver*`; tracks `QHash<Value, HIDDeviceHandler*> devices`, enumerates and opens devices, arms driver-level “new device” wait.
  - `HIDDeviceHandler`: one per `HIDHandle`; converts HID axis/button/sync events into Qt pointer state (`QPoint currentPos`, `Qt::MouseButtons buttons`).
  - `ActivityPriority = 2`: fixed priority for notifier activities.
  - Enumeration fallback path when `gh_hid_enum_devices` returns `OperationNotImplemented`: assumes legacy contiguous device IDs starting at 0.

- **Dependencies**
  - INTEGRITY/Green Hills HID API: `gh_hid_enum_drivers`, `gh_hid_enum_devices`, `gh_hid_init_device`, `gh_hid_get_event`, `gh_hid_async_wait_for_event`, `gh_hid_wait_for_new_device`, etc.
  - Qt GUI internals/private APIs:
    - `QWindowSystemInterface` for event injection
    - `QGuiApplicationPrivate::inputDeviceManager()` + `QInputDeviceManagerPrivate::setDeviceCount(...)`
    - `QThread` lifecycle (`run`, `start`, `terminate`)

- **Integration role**
  - Backend platform-support bridge from low-level HID stream to Qt’s platform abstraction (QPA), specifically mouse/pointer input handling on INTEGRITY.
  - Runs in its own thread (`QIntegrityHIDManager`), with a blocking activity wait loop (`WaitForActivity`).

- **Risks / caveats**
  - `QIntegrityHIDManager::~QIntegrityHIDManager()` uses `terminate()`: abrupt thread stop can skip cleanup and race with active handlers.
  - `HID_TYPE_DISCONNECT` is marked `/* FIXME */`; disconnect handling is incomplete.
  - `deviceCount` is local in `find_devices()` and incremented only for newly found devices in that call; may not reflect total persistent pointer devices over time.
  - Legacy fallback path does not update `QInputDeviceManager` count (unlike primary path), causing potential count inconsistency.
  - No bounds/clamping/validation for absolute/relative coordinates before emitting mouse events.

- **Study notes**
  - Trace event model: HID axis/button accumulate state; `HID_TYPE_SYNC` triggers single Qt mouse event flush.
  - Review INTEGRITY activity semantics for `WaitForActivity((Value*)&notifier)` and pointer payload correctness.
  - Compare with other Qt platform HID backends for disconnect/reconnect and thread shutdown patterns.

---

### FILE: `sources/desktop/qtbase/src/platformsupport/input/integrityhid/qintegrityhidmanager.h`

- **Purpose**
  - Declares `QIntegrityHIDManager`, a `QThread`-based manager for INTEGRITY HID driver/device setup and event loop execution.

- **Important symbols / configuration**
  - `QIntegrityHIDManager(const QString &key, const QString &specification, QObject *parent = nullptr);`
  - `void run() override;`
  - `void open_devices();`
  - Members:
    - `QString m_spec;`
    - `QList<HIDDriverHandler *> m_drivers;`

- **Dependencies**
  - Qt Core types: `QObject`, `QList`, `QThread`.
  - Forward declaration of `HIDDriverHandler` (implementation in `.cpp`).

- **Integration role**
  - Threaded façade class used by platform input plugin code to spin up HID polling/notification logic and own driver-handler lifetimes.

- **Risks / caveats**
  - Constructor signature carries `key`/`specification`, but implementation currently does not use `key` and does not assign `m_spec`; potential dead config path or incomplete parsing hookup.
  - Raw pointer ownership in `m_drivers` requires strict shutdown ordering (paired with `.cpp` destructor behavior).

- **Study notes**
  - Check call sites to confirm whether `specification` is intended for runtime filtering/config.
  - Confirm whether modern Qt versions replaced `terminate()`-style shutdown with cooperative stop for this manager.

