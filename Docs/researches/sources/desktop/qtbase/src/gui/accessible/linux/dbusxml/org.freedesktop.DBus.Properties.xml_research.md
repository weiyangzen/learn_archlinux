# Research: sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/org.freedesktop.DBus.Properties.xml

Source group: `group-014284-e61b05472262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/Bus.xml`

- **Purpose**: Declares D-Bus introspection for accessibility bus bootstrap/status interfaces: `org.a11y.Status` and `org.a11y.Bus`.
- **Important symbols/config**
  - `org.a11y.Status` properties:
    - `IsEnabled` (`b`, readwrite)
    - `ScreenReaderEnabled` (`b`, readwrite)
  - `org.a11y.Bus.GetAddress()` returns `address` (`s`).
  - Includes standard D-Bus introspection DTD.
- **Dependencies**: D-Bus type system (`b`, `s`) and consumers that query these well-known interface names.
- **Integration role**: Entry-point contract for discovering whether accessibility is active and how to reach the a11y bus endpoint.
- **Risks**
  - Property mutability (`readwrite`) implies state-change semantics that must match runtime behavior.
  - Any interface/name mismatch breaks interoperability with AT-SPI/a11y clients.
- **Study notes**: Check where these XML files are consumed (Qt DBus adaptor/interface generation) and how `GetAddress` is wired to actual bus routing.

---

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/Cache.xml`

- **Purpose**: Defines AT-SPI cache interface `org.a11y.atspi.Cache` for bulk retrieval and incremental updates of accessible objects.
- **Important symbols/config**
  - `GetItems` → `nodes` type `a((so)(so)a(so)assusau)`.
  - Signals:
    - `AddAccessible` with `((so)(so)a(so)assusau)`
    - `RemoveAccessible` with `(so)`
  - Qt type annotations map DBus signatures to Qt types:
    - `QSpiAccessibleCacheArray`, `QSpiAccessibleCacheItem`, `QSpiObjectReference`.
- **Dependencies**: Custom Qt-side AT-SPI marshalling types plus DBus signal/method plumbing.
- **Integration role**: Synchronization channel between accessibility provider and clients (initial snapshot + add/remove delta events).
- **Risks**
  - Complex tuple signatures are error-prone; minor ordering/type mistakes can silently corrupt cache interpretation.
  - Signal ordering/race conditions can desync client-side caches.
- **Study notes**: Verify corresponding C++ metatype registrations and serializers for each annotated Qt type.

---

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/DeviceEventController.xml`

- **Purpose**: Declares device-event notification interface `org.a11y.atspi.DeviceEventController`.
- **Important symbols/config**
  - Active methods:
    - `NotifyListenersSync(event: (uinnisb)) -> b`
    - `NotifyListenersAsync(event: (uinnisb))`
  - Annotation binds input tuple to `QSpiDeviceEvent`.
  - Multiple legacy/extended methods exist but are commented out (listener registration, event generation).
- **Dependencies**: Qt DBus custom type handling for `QSpiDeviceEvent`; AT-SPI event dispatch layer.
- **Integration role**: Runtime path for forwarding input/device events to registered accessibility listeners, with sync/async variants.
- **Risks**
  - Commented-out API suggests partial or intentionally reduced surface; consumers expecting full interface may fail.
  - Sync path can block if listeners are slow/unresponsive.
- **Study notes**: Trace why registration/generation methods are disabled and where listener lifecycle is handled instead.

---

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/Socket.xml`

- **Purpose**: Defines embedding contract for accessible object socket/plug composition via `org.a11y.atspi.Socket`.
- **Important symbols/config**
  - `Embed(plug: (so)) -> socket: (so)`
  - `Unembed(plug: (so))`
  - `Available(socket: (so))` signal
  - `(so)` is annotated as `QSpiObjectReference` for both in/out arguments.
- **Dependencies**: Consistent object-reference marshalling (`service`, `object path`) and lifecycle management across peers.
- **Integration role**: Enables cross-process accessible tree embedding/disconnection and socket availability notification.
- **Risks**
  - Object-reference validity/lifetime issues can leave dangling embedded relationships.
  - Embed/unembed ordering bugs can leak stale structure in assistive tech clients.
- **Study notes**: Confirm how `Available` is emitted relative to successful `Embed`, and how failures are represented (no explicit error args in XML).

---

### FILE: `sources/desktop/qtbase/src/gui/accessible/linux/dbusxml/org.freedesktop.DBus.Properties.xml`

- **Purpose**: Standard D-Bus properties interface declaration used for generic property introspection and change notification.
- **Important symbols/config**
  - Methods: `Get`, `GetAll`, `Set`.
  - Signal: `PropertiesChanged(interface_name, changed_properties, invalidated_properties)`.
  - Uses `v` (`QVariant`-style) and `a{sv}` maps; Qt annotation maps `a{sv}` to `QVariantMap`.
- **Dependencies**: Standard `org.freedesktop.DBus.Properties` semantics and Qt variant/map marshalling.
- **Integration role**: Common substrate for property reads/writes and reactive updates across interfaces in this accessibility DBus layer.
- **Risks**
  - Variant type ambiguity requires strict runtime type checks by both producer and consumer.
  - Incorrect `PropertiesChanged` invalidation handling can cause stale client state.
- **Study notes**: Ensure emitted property names/types match declared interface properties (e.g., in `org.a11y.Status`) and verify Qt adaptor auto-generation respects these annotations.

