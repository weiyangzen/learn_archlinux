# Research: sources/desktop/qtbase/src/plugins/generic/bsdmouse/bsdmouse.json

Source group: `group-014520-caf9214f02c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdmouse/bsdmouse.json`
**Purpose**
- Declares plugin key metadata for Qt’s generic plugin loader.

**Important symbols/config**
- `Keys: ["BsdMouse"]`: runtime lookup string used to instantiate this plugin.

**Dependencies**
- Consumed by `Q_PLUGIN_METADATA(... FILE "bsdmouse.json")` in `main.cpp`.

**Integration role**
- Enables key-based factory resolution so Qt can request `"BsdMouse"` and receive a handler object.

**Risks**
- Key mismatch between JSON and factory logic would make plugin undiscoverable.

**Study notes**
- Treat this as part of Qt plugin ABI contract; key strings are effectively public integration points.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdmouse/main.cpp`
**Purpose**
- Implements Qt generic plugin entry point and object factory for BSD mouse handling.

**Important symbols/config**
- `QBsdMousePlugin : QGenericPlugin`
- `Q_PLUGIN_METADATA(IID "...QGenericPluginFactoryInterface" FILE "bsdmouse.json")`
- `create(const QString &key, const QString &specification)`
- Case-insensitive key check for `"BsdMouse"`; returns `new QBsdMouseHandler(...)` or `nullptr`.

**Dependencies**
- Qt plugin framework (`QGenericPlugin`, metadata macros).
- Local handler class `qbsdmouse.h`.

**Integration role**
- Bridge between Qt platform plugin loading and runtime creation of the concrete mouse device handler.

**Risks**
- Only one key path; any alternate expected key won’t resolve.
- Returns raw pointer (Qt ownership conventions apply externally).

**Study notes**
- Factory is intentionally minimal; most behavior is delegated to `QBsdMouseHandler`.

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdmouse/qbsdmouse.cpp`
**Purpose**
- Implements BSD sysmouse device open/init, packet parsing, pointer state tracking, and event injection into Qt.

**Important symbols/config**
- Mouse levels: `PsmLevelBasic=0`, `PsmLevelExtended=1`, `PsmLevelNative=2` (native unsupported here).
- Device selection: spec path if starts with `/dev/`, else default `/dev/sysmouse`.
- IO setup: `QT_OPEN(..., O_RDONLY)`, `ioctl(..., MOUSE_GETLEVEL, ...)`, `fcntl(..., O_NONBLOCK)`.
- Packet sizes: basic `5`, extended `8`.
- Async read: `QSocketNotifier` on fd readable.
- Parsing loop: accumulates relative deltas from packet bytes; extracts button status bits.
- Dispatch: `QWindowSystemInterface::handleMouseEvent(...)`.
- Device registration: sets pointer count to `1` via `QInputDeviceManagerPrivate`.

**Dependencies**
- Qt GUI internals/private APIs (`QWindowSystemInterface`, `QGuiApplicationPrivate`, input device manager private headers).
- Unix/BSD APIs (`sys/mouse.h`, `ioctl`, `fcntl`, `read`, `close`).
- Requires event loop (socket notifier callback model).

**Integration role**
- Acts as platform input backend translating BSD kernel mouse packets into Qt pointer events and button states.

**Risks**
- Hard dependency on BSD `sysmouse` semantics and `mouse(4)` packet format.
- Unsupported operation levels are hard-failed.
- Uses `primaryScreen()->virtualGeometry()` for clamping; multi-screen/nonstandard setups may have edge behavior.
- No wheel/extra-button handling shown; likely limited to standard 3 buttons.
- Uses private Qt headers, increasing fragility across Qt internal changes.

**Study notes**
- Core path: constructor initialization gates (`open`/`ioctl`/`fcntl`) determine plugin viability.
- Event math uses accumulated relative motion with optional offsets (`m_xOffset/m_yOffset` currently zero-initialized and not updated here).

---

### FILE: `sources/desktop/qtbase/src/plugins/generic/bsdmouse/qbsdmouse.h`
**Purpose**
- Declares `QBsdMouseHandler` QObject-based class and internal state for fd-driven mouse event handling.

**Important symbols/config**
- Constructor: `QBsdMouseHandler(const QString &key, const QString &specification)`.
- Private slot-like method: `readMouseData()`.
- State: notifier, device fd, packet size, accumulated coords, offsets, button mask.

**Dependencies**
- Qt Core/GUI types: `QObject`, `QScopedPointer`, `QSocketNotifier`, `Qt::MouseButtons`.

**Integration role**
- Defines handler interface used by plugin factory and lifecycle managed via QObject ownership.

**Risks**
- Internal-only API shape; no explicit public reconfiguration hooks.
- Offset fields exist but are not externally exposed in this header.

**Study notes**
- Header is intentionally narrow: all behavior is encapsulated in `.cpp`, matching plugin-private implementation style.

