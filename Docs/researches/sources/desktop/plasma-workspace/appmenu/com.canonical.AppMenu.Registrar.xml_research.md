# Research: sources/desktop/plasma-workspace/appmenu/com.canonical.AppMenu.Registrar.xml

Source group: `group-012486-7695a039e72f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/appmenu/CMakeLists.txt`
- **Purpose:** Builds the `appmenu` KDED plugin, generates DBus adaptors, wires logging category, and installs DBus interface XMLs.
- **Important symbols/config:** `HAVE_QT_WAYLAND_SETLASTINPUTDEVICE_SURFACE` compile probe via `check_cxx_source_compiles`; `kcoreaddons_add_plugin(appmenu ... INSTALL_NAMESPACE "kf6/kded")`; optional `HAVE_X11` link branch.
- **Dependencies:** Qt DBus + Wayland private APIs (`Qt::WaylandClientPrivate`, `Qt::GuiPrivate`), KF6 DBusAddons/KIOCore/WindowSystem, Plasma KWaylandClient, Wayland client libs, `dbusmenuqt`, `xkbcommon`, optional XCB.
- **Integration role:** Central build-time gate for Wayland API signature differences; exports DBus interfaces (`com.canonical.AppMenu.Registrar.xml`, `org.kde.kappmenu.xml`) used by runtime IPC.
- **Risks:** Uses Qt private modules (ABI/API fragility across Qt updates); compile-time probe hides runtime divergence but still depends on private internals.
- **Study notes:** This file explains why `ensureSerial()` in runtime code has two call variants.

## `sources/desktop/plasma-workspace/appmenu/appmenu.cpp`
- **Purpose:** Main daemon module implementation (`AppMenuModule`) that brokers appmenu registration/show requests between DBus, menu importers, and compositor/windowing backends.
- **Important symbols/config:** `K_PLUGIN_FACTORY_WITH_JSON`, `slotShowMenu`, `slotWindowRegistered`, `ensureSerial`, `itemActivationRequested`; local `ToplevelWindow` for Wayland popup parenting; conditional Wayland serial path via `HAVE_QT_WAYLAND_SETLASTINPUTDEVICE_SURFACE`.
- **Dependencies:** `AppmenuDBus`, `MenuImporter`, `KDBusMenuImporter`, `VerticalMenu`, Qt DBus, Qt Wayland private classes, KWayland PlasmaShell, XCB/X11 (guarded), DBus menu protocol events.
- **Integration role:** Runtime orchestrator. It:
  - exposes/consumes `org.kde.kappmenu`,
  - listens for `com.canonical.dbusmenu.ItemActivationRequested`,
  - creates popup menus from remote DBus menu models,
  - sets legacy X11 window properties for compatibility.
- **Risks:** Heavy reliance on private Qt Wayland headers; asynchronous importer/menu lifecycle (`deleteLater`, watcher disconnects) can be brittle; dual X11 connection path may diverge from app-owned connection behavior; popup serial “hack” is backend-sensitive.
- **Study notes:** Critical flow is `showMenu` DBus call -> `slotShowMenu` -> `KDBusMenuImporter::menuUpdated` -> popup + `menuShown/menuHidden` signaling.

## `sources/desktop/plasma-workspace/appmenu/appmenu.h`
- **Purpose:** Declares `AppMenuModule` KDED service contract, signals, and backend state.
- **Important symbols/config:** Signals `showRequest/menuShown/menuHidden`; slots `slotWindowRegistered`, `slotShowMenu`, `reconfigure`, `itemActivationRequested`; members `m_menuImporter`, `m_appmenuDBus`, `m_menuViewWatcher`, `m_menu`, `m_xcbConn`, `m_plasmashell`.
- **Dependencies:** `KDEDModule`, `QDBusContext`, `MenuImporter`, optional XCB (`HAVE_X11`), Wayland PlasmaShell forward decl.
- **Integration role:** Public/private API boundary used by plugin factory and DBus adaptor generation.
- **Risks:** Declares private methods (`fakeUnityAboutToShow`, `getImporter`) not implemented in provided `.cpp`, suggesting legacy leftovers or incomplete refactor.
- **Study notes:** Header comments document compatibility intent: keep X11 property-based interop for DBusMenu clients.

## `sources/desktop/plasma-workspace/appmenu/appmenu.json`
- **Purpose:** KPlugin metadata and KDED loading policy.
- **Important symbols/config:** `X-KDE-Kded-autoload: true`, `X-KDE-Kded-load-on-demand: false`, `X-KDE-Kded-phase: 1`; plugin identity in `KPlugin` with localized `Name`/`Description`.
- **Dependencies:** Consumed by KDE plugin loader and `K_PLUGIN_FACTORY_WITH_JSON`.
- **Integration role:** Ensures daemon starts automatically early in KDED lifecycle.
- **Risks:** Always-on autoload increases baseline session footprint; phase ordering can affect startup interactions with menu consumers.
- **Study notes:** No behavioral logic, but operationally important for when appmenu infrastructure becomes available.

## `sources/desktop/plasma-workspace/appmenu/appmenu_dbus.cpp`
- **Purpose:** Implements DBus-facing object for `org.kde.kappmenu`.
- **Important symbols/config:** `connectToBus(service,path)`, `showMenu(...)`, `reconfigure()`; registers service/object and emits internal signals.
- **Dependencies:** Qt DBus session bus, generated `AppmenuAdaptor`.
- **Integration role:** Thin IPC shim translating DBus methods into Qt signals consumed by `AppMenuModule`.
- **Risks:** `registerService` failure short-circuits functionality with boolean return only; no retry/backoff strategy.
- **Study notes:** Service defaults to `org.kde.kappmenu`, object path defaults `/KAppMenu`.

## `sources/desktop/plasma-workspace/appmenu/appmenu_dbus.h`
- **Purpose:** Declares DBus bridge class and signal surface.
- **Important symbols/config:** Methods `showMenu`, `reconfigure`; signals `appShowMenu/reconfigured` and outward DBus signals `showRequest/menuShown/menuHidden`; `m_service`.
- **Dependencies:** `QDBusContext`, `QDBusObjectPath`, QObject.
- **Integration role:** Contract used by adaptor codegen and by `AppMenuModule` signal forwarding.
- **Risks:** Mixed internal/external signals in one class can obscure signal ownership semantics.
- **Study notes:** Separation is signal-based, not method-call-based; module connects bridge both directions.

## `sources/desktop/plasma-workspace/appmenu/com.canonical.AppMenu.Registrar.xml`
- **Purpose:** Introspection spec for Canonical registrar interface (`RegisterWindow`, `UnregisterWindow`, `GetMenuForWindow`).
- **Important symbols/config:** Interface name `com.canonical.AppMenu.Registrar`; key args `windowId`, `menuObjectPath`, and out `service`.
- **Dependencies:** Used by `qt_add_dbus_adaptor` to generate adaptor bindings in build.
- **Integration role:** Compatibility protocol for apps exporting DBusMenu menus keyed by window ID.
- **Risks:** Spec language is X11-centric (“XWindow ID”), so Wayland mapping depends on higher-level compatibility behavior.
- **Study notes:** Historical Ayatana/Canonical DBusMenu contract retained for cross-desktop appmenu interoperability.

## `sources/desktop/plasma-workspace/appmenu/kdbusimporter.h`
- **Purpose:** Small specialization of `DBusMenuImporter` for KDE behavior.
- **Important symbols/config:** Overrides `iconForName` to `QIcon::fromTheme`; overrides `createMenu` to produce `VerticalMenu`.
- **Dependencies:** `dbusmenuimporter.h`, Qt icon theme, local `VerticalMenu`.
- **Integration role:** Adapts generic DBusMenu importer output to KDE menu widget type + icon lookup policy.
- **Risks:** Header-only inline overrides are simple but tightly couple behavior to theme icon availability.
- **Study notes:** No extra state; behavior customization is deliberately minimal.

## `sources/desktop/plasma-workspace/appmenu/menuimporter.cpp`
- **Purpose:** Implements Canonical registrar service, storing window->(service,path) mappings and emitting registration lifecycle signals.
- **Important symbols/config:** Constants `DBUS_SERVICE` (`com.canonical.AppMenu.Registrar`) and `DBUS_OBJECT_PATH`; methods `RegisterWindow`, `UnregisterWindow`, `GetMenuForWindow`, `slotServiceUnregistered`.
- **Dependencies:** Qt DBus, generated `MenuImporterAdaptor`, `KWindowInfo/KWindowSystem` for X11 type filtering, private DBus menu meta type registration.
- **Integration role:** Source of truth for registered app menus; feeds `AppMenuModule::slotWindowRegistered`.
- **Risks:** Uses `m_menuServices.key(service)` on unregistration (first-match lookup) which can be ambiguous if multiple windows share one service; unconditional `unregisterService` in destructor may affect peers if ownership assumptions change.
- **Study notes:** X11-only filter excludes menu/popup windows from registration to avoid bogus entries (e.g., app context menus).

## `sources/desktop/plasma-workspace/appmenu/menuimporter.h`
- **Purpose:** Declares registrar object API and in-memory mapping helpers.
- **Important symbols/config:** Public helpers `serviceExist/serviceForWindow/pathExist/pathForWindow/ids`; DBus slots `RegisterWindow`, `UnregisterWindow`, `GetMenuForWindow`; hashes for services/paths/window classes.
- **Dependencies:** Qt DBus context/object path/argument, QWidget `WId`.
- **Integration role:** DBus method contract endpoint backed by hash maps and service watcher.
- **Risks:** Simple hash-based state has no explicit synchronization model (assumes Qt main-thread DBus handling).
- **Study notes:** Helper methods imply other module parts may query mappings directly, not only through DBus.

## `sources/desktop/plasma-workspace/appmenu/org.kde.kappmenu.xml`
- **Purpose:** Introspection spec for KDE appmenu control interface.
- **Important symbols/config:** Methods `showMenu(x,y,service,objectPath,actionId)` and `reconfigure`; signals `reconfigured`, `showRequest`, `menuShown`, `menuHidden`.
- **Dependencies:** Used for adaptor generation (`AppmenuAdaptor`) in CMake.
- **Integration role:** Defines control plane between clients/kwin/decorations and appmenu daemon.
- **Risks:** Coordinates (`x`,`y`) and `-1` sentinel semantics are convention-based and must match implementation exactly.
- **Study notes:** Signal set mirrors `AppMenuModule`/`AppmenuDBus` pass-through design.

## `sources/desktop/plasma-workspace/appmenu/verticalmenu.cpp`
- **Purpose:** Minimal constructor/destructor implementation for `VerticalMenu`.
- **Important symbols/config:** `VerticalMenu::VerticalMenu(QWidget*)`, trivial destructor; includes MOC output.
- **Dependencies:** Qt `QMenu` base.
- **Integration role:** Concrete menu type instantiated by `KDBusMenuImporter`.
- **Risks:** No custom event handling despite includes, so behavior depends entirely on `QMenu`; future intended overrides may be missing.
- **Study notes:** File is intentionally thin; metadata storage lives in header fields.

## `sources/desktop/plasma-workspace/appmenu/verticalmenu.h`
- **Purpose:** Extends `QMenu` with DBus identity metadata.
- **Important symbols/config:** Accessors/mutators for `m_serviceName` and `m_menuObjectPath`.
- **Dependencies:** `QMenu`, `QDBusObjectPath`.
- **Integration role:** Carries originating DBus service/path through menu lifetime so hide/show signals can reference the correct source.
- **Risks:** Metadata correctness relies on caller setting both fields before display.
- **Study notes:** This is a lightweight transport object, not a behavioral menu subclass.

