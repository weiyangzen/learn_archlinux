# Research: sources/desktop/plasma-workspace/xembed-sni-proxy/org.kde.StatusNotifierWatcher.xml

Source group: `group-013206-e027b71c6905`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/CMakeLists.txt`
- **Purpose:** Defines build, DBus codegen, linking, and install/autostart/systemd deployment for `xembedsniproxy`.
- **Important symbols/config:** `XEMBED_SNI_PROXY_SOURCES`, `XCB_LIBS`, `qt_add_dbus_adaptor(... org.kde.StatusNotifierItem.xml ...)`, `qt_add_dbus_interface(... org.kde.StatusNotifierWatcher.xml ...)`, logging category `kde.xembedsniproxy`.
- **Dependencies:** Qt (`Core`, `DBus`), KDE Frameworks (`DBusAddons`, `WindowSystem`, `CoreAddons`, `Crash`), XCB components (damage/composite/randr/shm/util/image/icccm), `X11::Xtst`.
- **Integration role:** Produces executable and installs desktop autostart entry plus user systemd unit template.
- **Risks:** Hard dependency surface is wide; missing XCB extension libs or Xtst breaks build/runtime capability.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/Readme.md`
- **Purpose:** High-level design and usage notes for bridging legacy XEmbed tray icons to SNI in Plasma.
- **Important content:** Pipeline summary (claim tray selection, offscreen composite render, send icon over DBus, map SNI interactions back to X events), portability aspiration to other SNI DEs.
- **Dependencies:** References freedesktop System Tray and StatusNotifier specs.
- **Integration role:** Developer/operator orientation doc; explains why binary should run even in Xwayland scenarios.
- **Risks:** Build instructions are legacy/simple (`cmake . && make`) and may omit modern out-of-tree or distro-specific requirements.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/fdoselectionmanager.cpp`
- **Purpose:** Owns system tray selection on X11, listens to native XCB events, docks/undocks client windows, and triggers icon refreshes.
- **Important symbols/config:** `SYSTEM_TRAY_REQUEST_DOCK`, `m_damageEventBase`, `addDamageWatch()`, `nativeEventFilter()`, `dock()/undock()`, `setSystemTrayVisual()`.
- **Dependencies:** `KSelectionOwner`, Qt native event filtering, XCB damage/composite/event APIs, global `Xcb::atoms`/`Xcb::trayVisual`, `SNIProxy`.
- **Integration role:** Core event-router between tray protocol events and per-window proxy lifecycle.
- **Risks:** Exits process on ownership loss or missing damage extension; event mask mutation is intentionally non-reverted and can have side effects with other components.
- **Study notes:** Tracks window disappearance robustly (`UNMAP`, `DESTROY`, XCB_WINDOW errors) and only resizes on `CONFIGURE_REQUEST` width/height changes.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/fdoselectionmanager.h`
- **Purpose:** Declares manager class combining `QObject` with `QAbstractNativeEventFilter`.
- **Important symbols/config:** Slot hooks for selection ownership state, `m_damageWatches` (`window -> damage id`), `m_proxies` (`window -> SNIProxy*`), `m_x11Interface`.
- **Dependencies:** Qt GUI/native interface types, XCB window ids, forward declarations for `KSelectionOwner` and `SNIProxy`.
- **Integration role:** Contract for initialization/event handling used by `main.cpp`.
- **Risks:** Raw pointer ownership (`m_selectionOwner`, stored proxy pointers) depends on QObject parenting and disciplined lifecycle.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/main.cpp`
- **Purpose:** Process bootstrap for XEmbed-SNI proxy daemon.
- **Important symbols/config:** Forces `QT_QPA_PLATFORM=xcb`, checks `KWindowSystem::isPlatformX11()`, registers DBus metatypes, initializes globals `Xcb::atoms` and `Xcb::trayVisual`, creates unique `KDBusService`.
- **Dependencies:** Qt GUI/DBus, KDE `KAboutData`, `KCrash`, `KDBusService`, `KWindowSystem`, local manager/dbus/xcb helpers.
- **Integration role:** Central composition root; starts event loop and wires global X11/XCB resources.
- **Risks:** Hard fail outside X11/XCB path; explicit global new/delete pattern can be fragile if init order changes.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/org.kde.StatusNotifierItem.xml`
- **Purpose:** DBus interface spec (trimmed) for each proxied tray item.
- **Important symbols/config:** Properties (`Category`, `Id`, `Title`, `Status`, `WindowId`, `ItemIsMenu`, `IconPixmap`), methods (`Activate`, `ContextMenu`, `SecondaryActivate`, `Scroll`), change signals (`NewIcon`, `NewStatus`, etc.).
- **Dependencies:** Qt DBus type annotation for `IconPixmap` as `KDbusImageVector`.
- **Integration role:** Input to Qt DBus adaptor generation and runtime SNI contract.
- **Risks:** “Minimally cut down” schema could miss optional fields some hosts/clients expect.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/org.kde.StatusNotifierWatcher.xml`
- **Purpose:** DBus interface spec for interacting with the watcher service.
- **Important symbols/config:** `RegisterStatusNotifierItem`, host registration, item list and protocol properties, registration/unregistration signals.
- **Dependencies:** Used by Qt DBus interface generator (`statusnotifierwatcher_interface`).
- **Integration role:** Allows each `SNIProxy` to register itself with `org.kde.StatusNotifierWatcher`.
- **Risks:** Assumes watcher behavior compatibility; registration lifecycle quirks are handled in code via re-register on watcher appearance.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/plasma-xembedsniproxy.service.in`
- **Purpose:** User systemd unit template for daemonized startup.
- **Important symbols/config:** `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/xembedsniproxy`, `PartOf=graphical-session.target`, `After=plasma-core.target`, `Restart=on-failure`, `Slice=background.slice`.
- **Dependencies:** CMake configure step substitutes install bindir.
- **Integration role:** Session-managed autostart/restart path outside legacy desktop autostart only.
- **Risks:** Tight timeout (`5s`) and simple service type may hide slow-start diagnostics.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/snidbus.cpp`
- **Purpose:** DBus serialization/deserialization for icon and tooltip payload structs used by SNI.
- **Important symbols/config:** `KDbusImageStruct(QImage)`, endian swap to big-endian, streaming operators for `KDbusImageStruct`, `KDbusImageVector`, `KDbusToolTipStruct`.
- **Dependencies:** Qt DBus, `QImage`, `QSysInfo`, endian helpers.
- **Integration role:** Enables typed DBus property payload (`IconPixmap`) to cross process boundaries correctly.
- **Risks:** Manual byte-order conversion and raw `QImage` memory usage require careful format assumptions (ARGB32 path).

### `sources/desktop/plasma-workspace/xembed-sni-proxy/snidbus.h`
- **Purpose:** Declares DBus payload structs and operator overloads.
- **Important symbols/config:** `KDbusImageStruct`, `KDbusImageVector` (`QList` alias), `KDbusToolTipStruct`, `operator<<`/`operator>>` signatures.
- **Dependencies:** Qt core/DBus/image headers.
- **Integration role:** Shared type contract between registration in `main.cpp` and property exposure in `SNIProxy`.
- **Risks:** Uses `typedef` aliasing and plain public fields; no invariants enforced.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/sniproxy.cpp`
- **Purpose:** Per-embedded-window proxy that captures icon pixels, exposes SNI DBus object, and injects user interactions back into X11 clients.
- **Important symbols/config:** `s_embedSize=32`, `InjectMode {Direct, XTest}`, `registerNotifierItem()`, `update()`, `getImageNonComposite()`, `sendClick()`, shape-based `calculateClickPoint()`.
- **Dependencies:** XCB (image/composite/shape/events), Xlib/XTest bridge, KDE window info/system, generated DBus adaptor/interface classes, `xtestsender`.
- **Integration role:** Main translation layer from XEmbed tray window semantics to SNI item semantics.
- **Risks:** Complex event/click injection hacks are toolkit/session-sensitive (GTK, Xwayland, libei path); transparency/frame glitches are worked around heuristically; fixed max icon size can distort nonstandard tray clients.
- **Study notes:** Uses separate DBus connection per item to avoid watcher lifecycle limitation; handles 30-bit visuals manually; toggles container input shape/stacking to satisfy click routing constraints.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/sniproxy.h`
- **Purpose:** Public Qt/DBus-facing declaration of one proxied item.
- **Important symbols/config:** `Q_PROPERTY` set matching StatusNotifierItem fields, interaction slots (`Activate`, `ContextMenu`, `Scroll`), notification signals (`NewIcon`, `NewToolTip`, etc.), private helper methods for imaging/input.
- **Dependencies:** Qt DBus/object types, XCB window/image types, local DBus payload types.
- **Integration role:** Interface consumed by generated `StatusNotifierItemAdaptor` and manager lifecycle.
- **Risks:** Stateful input-mode behavior (`m_injectMode`, timer) can be difficult to reason about under async X11/Wayland paths.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/xcbutils.h`
- **Purpose:** XCB utility layer for atom lookup, tray visual selection, and shared XEmbed constants.
- **Important symbols/config:** XEMBED message constants, `Xcb::Atom` lazy intern wrapper, `Xcb::Atoms` bundle (`_XEMBED`, tray selection/opcode/message/visual atoms), `Xcb::TrayVisual` 32-bit TrueColor selection and colormap creation.
- **Dependencies:** XCB core/extensions, Xlib screen helpers, Qt native X11 interface, `UniqueCPointer` helper.
- **Integration role:** Provides global low-level X identifiers and visual config used by manager/proxy.
- **Risks:** Global mutable singletons (`atoms`, `trayVisual`) and mixed XCB/Xlib calls increase init-order and lifetime sensitivity.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/xembedsniproxy.desktop`
- **Purpose:** Desktop autostart entry for KDE sessions.
- **Important symbols/config:** `Exec=xembedsniproxy`, `NoDisplay=true`, `OnlyShowIn=KDE`, `X-KDE-autostart-phase=0`, `X-systemd-skip=true`.
- **Dependencies:** Desktop environment autostart spec behavior.
- **Integration role:** Ensures proxy starts in Plasma, while signaling systemd-specific handling is separate.
- **Risks:** Dual startup mechanisms (desktop file + systemd unit) require packaging/session coordination to avoid duplicate or missing starts.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/xtestsender.cpp`
- **Purpose:** Tiny wrapper around XTest button event injection.
- **Important symbols/config:** `sendXTestPressed()`, `sendXTestReleased()`, both call `XTestFakeButtonEvent`.
- **Dependencies:** `X11/extensions/XTest.h`.
- **Integration role:** Isolates Xlib macro/keyword conflicts from Qt-heavy files.
- **Risks:** No explicit extension availability checks here; caller assumes usability and handles behavior fallback at higher layer.

### `sources/desktop/plasma-workspace/xembed-sni-proxy/xtestsender.h`
- **Purpose:** Forward declarations for XTest wrapper API.
- **Important symbols/config:** Opaque `Display` typedef forward and two function declarations.
- **Dependencies:** Consumed by `sniproxy.cpp`.
- **Integration role:** Minimal boundary keeping Xlib headers out of broader compilation units.
- **Risks:** Very thin abstraction; correctness fully depends on caller context and X server capabilities.

