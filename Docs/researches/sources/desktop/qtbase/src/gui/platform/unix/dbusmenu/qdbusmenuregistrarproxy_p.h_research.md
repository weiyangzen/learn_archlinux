# Research: sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuregistrarproxy_p.h

Source group: `group-014387-2c7ee683b4b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuadaptor.cpp`
- **Purpose:** Runtime implementation of `com.canonical.dbusmenu` on top of `QDBusPlatformMenu`; converts incoming D-Bus calls/events into Qt menu signals/actions.
- **Important symbols/config:** `QDBusMenuAdaptor`, `AboutToShow*`, `Event*`, `GetLayout`, `GetGroupProperties`; hardcoded `version() == 4`, `status() == "normal"`, locale-derived `"rtl"/"ltr"`.
- **Dependencies:** `QDBusAbstractAdaptor`, `QDBusPlatformMenu`, `QDBusPlatformMenuItem::byId`, `QDBusMenuItem`, `QDBusMenuLayoutItem`.
- **Integration role:** Main server-side adaptor bound to a menu object; emits `aboutToShow/aboutToHide`, `hovered`, `trigger`, and exposes layout/properties to external menu consumers.
- **Risks:** `GetProperty()` is effectively unimplemented (always empty); `AboutToShow()` always returns `false` (no update hint); several `static_cast`/`const_cast` paths assume correct concrete types; unknown event IDs are silently ignored.
- **Study notes:** Event mapping is key (`clicked`, `hovered`, `closed`), and `id==0` is special-cased as top-level menu/root.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuadaptor_p.h`
- **Purpose:** Private adaptor declaration plus embedded D-Bus introspection XML for `com.canonical.dbusmenu`.
- **Important symbols/config:** `Q_CLASSINFO("D-Bus Interface", ...)`, properties (`Version`, `TextDirection`, `Status`), methods (`GetLayout`, `EventGroup`, etc.), signals (`ItemsPropertiesUpdated`, `LayoutUpdated`, `ItemActivationRequested`).
- **Dependencies:** `QDBusAbstractAdaptor`, `qdbusmenutypes` custom metatypes, `QDBusPlatformMenu`.
- **Integration role:** Defines ABI/shape of exported D-Bus contract and Qt slot/signal bindings used by the `.cpp` implementation.
- **Risks:** Contract drift risk if manual maintenance diverges from canonical DBusMenu expectations; private header explicitly unstable across Qt versions.
- **Study notes:** This file is the quickest way to see complete wire-level interface semantics.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenubar.cpp`
- **Purpose:** `QPlatformMenuBar` implementation that exposes a Qt menu bar over D-Bus and registers it with desktop menu registrars/services.
- **Important symbols/config:** `QDBusMenuBar`, registrar service/path constants, `registerMenuBar()/unregisterMenuBar()`, per-window object path `"/MenuBar/%1"`, `m_menuItems` tag→item cache.
- **Dependencies:** `QDBusPlatformMenu`, `QDBusMenuAdaptor`, `QDBusMenuRegistrarInterface`, `QGuiApplicationPrivate`, `QDesktopUnixServices`, session bus.
- **Integration role:** Bridges Qt platform menu APIs to D-Bus menu protocol; on X11/XCB registers with `com.canonical.AppMenu.Registrar`, and also informs Unix services.
- **Risks:** Uses blocking `waitForFinished()` on D-Bus registrar calls; `dynamic_cast<QDesktopUnixServices*>` result is used without null-check; lifetime/ownership of cached menu items must stay aligned with platform menu tags.
- **Study notes:** Signal wiring in constructor is central: platform menu updates propagate directly to adaptor D-Bus signals.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenubar_p.h`
- **Purpose:** Private class definition for D-Bus-backed platform menu bar.
- **Important symbols/config:** Overrides of `insertMenu/removeMenu/syncMenu/handleReparent/menuForTag/createMenu`; private helpers `menuItemForMenu`, `registerMenuBar`, `unregisterMenuBar`.
- **Dependencies:** `qdbusplatformmenu_p.h`, `qdbusmenuadaptor_p.h`, Qt GUI window/menu abstractions.
- **Integration role:** Declares the state model used by `.cpp` (`m_menu`, adaptor, object path, per-window tracking).
- **Risks:** Private API, no compatibility guarantees; correctness depends on stable tag mapping and proper unregister on reparent/destruction.
- **Study notes:** Read together with `.cpp`; header clarifies ownership and reparent lifecycle responsibilities.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuconnection.cpp`
- **Purpose:** Shared D-Bus connection utility for menu/tray infrastructure, especially StatusNotifier tray registration.
- **Important symbols/config:** constants `StatusNotifierWatcherService`, `StatusNotifierWatcherPath`, `StatusNotifierItemPath`, `MenuBarPath`; `m_connection`, `m_dbusWatcher`, tray registration helpers under `#ifndef QT_NO_SYSTEMTRAYICON`.
- **Dependencies:** QtDBus (`QDBusConnection`, `QDBusMessage`, service watcher), optional `QDBusTrayIcon`, `QDBusMenuAdaptor`/platform menu includes.
- **Integration role:** Creates/owns bus connection (session or named), registers tray icon objects and asks watcher to register status notifier item.
- **Risks:** Fixed object paths can conflict; watcher presence snapshot is constructor-time and may lag real-time state unless external signal handling is added; async callback error path only logs.
- **Study notes:** Menu and tray are coupled here via shared bus/object registration mechanics.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuconnection_p.h`
- **Purpose:** Private declaration for connection manager used by D-Bus menu/tray code.
- **Important symbols/config:** accessors `connection()`, `dbusWatcher()`, `isWatcherRegistered()`, tray API methods/signals under feature guard.
- **Dependencies:** QtDBus core types, `QDBusServiceWatcher`, optional `QDBusTrayIcon`.
- **Integration role:** Defines minimal service layer consumed by higher-level tray/menu components.
- **Risks:** Private/unstable API; behavior varies with `QT_NO_SYSTEMTRAYICON`.
- **Study notes:** Header makes feature-flag surface explicit, useful for build-variant analysis.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuregistrarproxy.cpp`
- **Purpose:** Thin implementation of generated-style proxy wrapper for `com.canonical.AppMenu.Registrar`.
- **Important symbols/config:** `QDBusMenuRegistrarInterface` constructor/destructor only.
- **Dependencies:** `QDBusAbstractInterface` base and header-declared methods.
- **Integration role:** Enables menu bar code to call registrar methods with typed Qt wrappers.
- **Risks:** Minimal logic here; real risk is interface mismatch with external service.
- **Study notes:** Mostly boilerplate; behavioral details are in `_p.h` inline methods.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenuregistrarproxy_p.h`
- **Purpose:** Private proxy class for canonical appmenu registrar D-Bus API.
- **Important symbols/config:** `staticInterfaceName()`, methods `GetMenuForWindow`, `RegisterWindow`, `UnregisterWindow`; mix of async (`QDBusPendingReply`) and blocking reply helper.
- **Dependencies:** QtDBus interface/reply/message types.
- **Integration role:** Called by `QDBusMenuBar` during window menu registration lifecycle.
- **Risks:** Blocking `GetMenuForWindow` overload may stall caller; assumes reply argument shape when unpacking object path.
- **Study notes:** Good reference for exact registrar method names/signatures expected by Qt.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenutypes.cpp`
- **Purpose:** Implements D-Bus serialization/deserialization and conversion helpers for DBusMenu-specific types and menu property payloads.
- **Important symbols/config:** streaming operators for `QDBusMenuItem`, `QDBusMenuItemKeys`, `QDBusMenuLayoutItem`, `QDBusMenuEvent`; `QDBusMenuLayoutItem::populate`; `QDBusMenuItem::registerDBusTypes`; property mapping (`label`, `children-display`, `toggle-*`, `icon-*`, `shortcut`, `visible`).
- **Dependencies:** QtDBus metatype system, `QDBusPlatformMenu*`, icons/pixmaps/buffer, optional shortcut internals (`QKeySequencePrivate`).
- **Integration role:** Core data-model bridge between in-memory platform menu objects and D-Bus wire structures used by adaptor/menubar clients.
- **Risks:** `propertyNames` argument is currently ignored in item/layout population (potential over-fetch/spec mismatch); icon rasterization forces `16x16 PNG`; key-sequence token conversion may diverge from consumer expectations.
- **Study notes:** `id==0` layout root semantics and recursive `depth` behavior are essential for understanding `GetLayout`.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusmenutypes_p.h`
- **Purpose:** Private type declarations and metatype exports for DBusMenu protocol payload classes.
- **Important symbols/config:** `QDBusMenuItem`, `QDBusMenuItemKeys`, `QDBusMenuLayoutItem`, `QDBusMenuEvent`, list typedefs, `QT_DECL_METATYPE_EXTERN(...)`.
- **Dependencies:** QtDBus argument/object-path/variant types and forward declarations of platform menu classes.
- **Integration role:** Shared contract used by adaptor, menu, and proxy code for compile-time typing and runtime metaobject registration.
- **Risks:** Private API; any field/layout change impacts D-Bus serialization compatibility.
- **Study notes:** Pair with `.cpp` to map each field to wire representation and population logic.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusplatformmenu.cpp`
- **Purpose:** Concrete `QPlatformMenu`/`QPlatformMenuItem` implementation backing the D-Bus menu subsystem.
- **Important symbols/config:** global `nextDBusID`, `menuItemsByID`; `QDBusPlatformMenuItem::byId/byIds`; menu mutation methods (`insertMenuItem`, `removeMenuItem`, `syncMenuItem`); change signals (`updated`, `propertiesUpdated`, `popupRequested`); revision counter.
- **Dependencies:** Qt GUI platform menu abstractions, `qdbusmenutypes` conversion, logging category `qt.qpa.menu`.
- **Integration role:** Authoritative local menu model; adaptor/types query this model to answer D-Bus clients and to emit updates.
- **Risks:** `m_dbusID` stored as 16-bit `short` while source ID counter is `int` (overflow/wrap risk over long process lifetime); `showPopup()` dereferences `m_containingMenuItem` without null-check; global ID map is process-global state.
- **Study notes:** Submenu signal forwarding (`syncSubMenu`) explains how only top-level adaptor still receives nested updates.

### FILE: `sources/desktop/qtbase/src/gui/platform/unix/dbusmenu/qdbusplatformmenu_p.h`
- **Purpose:** Private declarations for D-Bus-specific platform menu/item implementations.
- **Important symbols/config:** item state fields (text/icon/submenu/check/visibility/shortcut/dbusID), menu state fields (revision, tag map, item list, containing item), signals and factory methods.
- **Dependencies:** `qpa/qplatformmenu.h`, `QLoggingCategory`, `qdbusmenutypes_p.h`.
- **Integration role:** Defines core in-memory structures used by adaptor, menu bar, and type converters.
- **Risks:** `short m_dbusID : 16` encodes ID-size constraint; many virtual overrides intentionally no-op (`setFont`, `dismiss`, etc.), so behavior differs from native menu backends.
- **Study notes:** Header reveals which `QPlatformMenu` features are intentionally unsupported vs. actively propagated to D-Bus.

