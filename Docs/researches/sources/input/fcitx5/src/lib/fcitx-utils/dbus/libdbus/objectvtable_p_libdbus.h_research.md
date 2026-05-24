# Research: sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/objectvtable_p_libdbus.h

Source group: `group-022576-52350618cf72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/bus.cpp`
- **Purpose:** Main libdbus-backed `Bus` implementation: connection setup, event-loop attachment, message dispatch/filter/match routing, object-path registration, and standard introspection/properties handling.
- **Important symbols/config:**
  - `BusWatches`: bridges `DBusWatch` fd events into `EventLoop` IO events.
  - `DBusMessageCallback`: global filter path for incoming messages and match-rule callbacks.
  - `BusPrivate::objectVTableCallback`: serves `Introspect`, `Properties.Get/Set/GetAll`, and method dispatch.
  - Address resolution helpers: `sessionBusAddress()`, `addressByType(BusType)`, env vars `DBUS_SESSION_BUS_ADDRESS`, `XDG_RUNTIME_DIR`, `DBUS_SYSTEM_BUS_ADDRESS`, `DBUS_STARTER_*`.
  - Event hooks: `DBusAddWatch/Remove/Toggle`, `DBusAddTimeout/Remove/Toggle`, `DBusDispatchStatusCallback`.
- **Dependencies:** libdbus C API, fcitx event loop (`EventSourceIO/Time/Defer`), message/object vtable abstractions, `ServiceNameCache`.
- **Integration role:** Core adapter between fcitx dbus abstractions (`Bus`, `Message`, `ObjectVTableBase`) and libdbus runtime callbacks.
- **Risks:**
  - `Bus::addObject` appears to invert success check (`dbus_connection_register_object_path` nonzero usually means success) and returns `nullptr` on success path.
  - `Properties.Set`: when variant decoding fails (`if (message)` false), no explicit error reply is sent.
  - `attached_` is set true in `attachEventLoop()` but not reset in `detachEventLoop()` (potential stale state if used elsewhere).
- **Study notes:** Verify `addObject` behavior against libdbus docs/tests first; then trace lifecycle of `Slot` ownership and unregister behavior under success/failure.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/bus_p.h`
- **Purpose:** Private bus internals and helper types for libdbus backend.
- **Important symbols/config:**
  - `ScopedDBusError`: RAII init/free for `DBusError`.
  - `BusPrivate`: connection holder, dispatch loop, handler tables, watch/timeout registries, object registration, defer event.
  - `DBusObjectVTableSlot`, `DBusObjectSlot`, `DBusMatchSlot`, `DBusFilterSlot`, `DBusAsyncCallSlot`: lifetime-managed registration/callback carriers.
  - `FCITX_LIBDBUS_DEBUG()` logging macro.
- **Dependencies:** `TrackableObject`, `HandlerTable`/`MultiHandlerTable`, libdbus headers, `ServiceNameCache`.
- **Integration role:** Defines all state shared across `bus.cpp`, `message.cpp`, and object-vtable glue.
- **Risks:**
  - `BusPrivate::dispatch()` loops until no remaining data; if upstream flooding occurs, can monopolize loop time.
  - `DBusAsyncCallSlot` destructor cancels notify/unrefs pending call; correctness depends on libdbus thread/callback ordering assumptions.
- **Study notes:** Map each table (`matchRuleSet_`, `matchHandlers_`, `objectRegistration_`) to its add/remove call sites to confirm no leaked registrations.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/message.cpp`
- **Purpose:** `Message` API implementation for libdbus-backed marshaling/unmarshaling, sync/async calls, and send/reply/error construction.
- **Important symbols/config:**
  - `toDBusType(Container::Type)`, container open/close operators.
  - `convertTimeout(uint64_t usec)` converts microseconds to libdbus milliseconds.
  - `Message::call()` and `Message::callAsync()` (`DBusAsyncCallSlot` notify path).
  - Stream operators for basic types, `ObjectPath`, `Signature`, `UnixFD`, `Variant`.
- **Dependencies:** libdbus message iterator API, `MessagePrivate`, `BusPrivate`, variant type registry (`lookupVariantType`).
- **Integration role:** Serialization boundary used by bus filters, object method handlers, properties, and service calls.
- **Risks:**
  - `operator>>(ObjectPath&)` checks `DBUS_TYPE_STRING` instead of `DBUS_TYPE_OBJECT_PATH` (likely type-check bug).
  - `operator<<(bool)` stores raw append return while other operators store inverted error semantics; failure tracking may be inconsistent.
  - `convertTimeout` truncates to `int` milliseconds; very large `usec` can overflow.
- **Study notes:** Add focused unit tests for type checks (`ObjectPath`, `Variant`, nested containers) and failure propagation via `lastError_`.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/message_p.h`
- **Purpose:** Private message state and iterator-stack mechanics.
- **Important symbols/config:**
  - `MessagePrivate::fromDBusMessage()` / `fromDBusError()`.
  - `iterators_` stack (`std::list<DBusMessageIter>`) with `pushReadIterator`, `pushWriteIterator`, `pop`.
  - `write_` mode switch and `lastError_` state.
- **Dependencies:** libdbus iterator APIs, `TrackableObjectReference<BusPrivate>`.
- **Integration role:** Shared low-level engine behind all `Message` operators and call paths.
- **Risks:**
  - `pop()` asserts `iterators_.size() >= 2`; malformed container usage can hard-assert in debug builds.
  - XML/error-only messages (`fromDBusError`) have no `msg_`; callers must respect `MessageType::Error` fallback fields.
- **Study notes:** Understand iterator lifetime invariants first; most marshaling bugs will come from push/pop mismatch.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/objectvtable_libdbus.cpp`
- **Purpose:** libdbus-side implementation of `ObjectVTableBase` and introspection XML generation.
- **Important symbols/config:**
  - `ObjectVTablePrivate` (`hasXml_`, cached `xml_`).
  - `ObjectVTableBasePrivate::getXml()`: emits `<method>`, `<signal>`, `<property>` elements from registered metadata.
  - `ObjectVTableBase::setSlot/releaseSlot/bus/isRegistered/currentMessage`.
- **Dependencies:** object-vtable public API, `splitDBusSignature`, string helpers, slot type from `bus_p.h`.
- **Integration role:** Supplies introspection/property schema used in `BusPrivate::objectVTableCallback`.
- **Risks:**
  - XML cache invalidation: `addMethod/addSignal/addProperty` do not clear `hasXml_`; runtime additions after first `getXml()` can produce stale introspection data.
- **Study notes:** Confirm expected lifecycle (likely “register all members before bus registration”) to judge whether stale-cache risk is practical or theoretical.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/objectvtable_p_libdbus.h`
- **Purpose:** Private storage layout for object vtables in libdbus backend.
- **Important symbols/config:**
  - Maps: `methods_`, `properties_`, `sigs_`.
  - `slot_` ownership (`std::unique_ptr<DBusObjectVTableSlot>`).
  - `msg_` pointer for current invocation context.
- **Dependencies:** `objectvtable.h`, forward declaration of `DBusObjectVTableSlot`.
- **Integration role:** Data model consumed by `objectvtable_libdbus.cpp` and bus object dispatch logic.
- **Risks:** Raw pointer maps assume member objects outlive registration; misuse can lead to dangling pointers.
- **Study notes:** Track construction/ownership of `ObjectVTableMethod/Property/Signal` in callers to validate lifetime guarantees.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/servicenamecache.cpp`
- **Purpose:** Caches well-known-service -> unique-owner mappings using `ServiceWatcher`, with reference-counted watch registration.
- **Important symbols/config:**
  - `watcher_` (`ServiceWatcher` instance).
  - `nameMap_`: cached owner map.
  - `watcherMap_`: `{refcount, subscription-slot}` per service.
  - `addWatch/removeWatch/owner`.
- **Dependencies:** `ServiceWatcher`, handler slot abstraction, bus logging macro.
- **Integration role:** Used by match dispatch to compare signal sender via dynamic owner resolution.
- **Risks:**
  - Callback erases `nameMap_.erase(newName)` when `newName.empty()`; likely intended `erase(service)` (current code won’t remove stale entry correctly).
  - Duplicate `find` in `addWatch` is minor inefficiency.
- **Study notes:** Validate owner-change callback contract from `ServiceWatcher` (`service, oldName, newName`) to confirm the erase-key bug.

### FILE: `sources/input/fcitx5/src/lib/fcitx-utils/dbus/libdbus/servicenamecache.h`
- **Purpose:** Declaration of service owner cache helper.
- **Important symbols/config:**
  - Public API: `owner`, `addWatch`, `removeWatch`.
  - Internal state: watcher, owner map, refcounted watcher map.
- **Dependencies:** `HandlerTableEntryBase`, forward declarations of `Bus` and `ServiceWatcher`.
- **Integration role:** Lightweight dependency for `BusPrivate::nameCache()` in match-rule management.
- **Risks:** No synchronization primitives; assumes single-threaded/event-loop use.
- **Study notes:** Check thread model for fcitx dbus usage before adding locks; current design appears intentionally event-thread confined.

