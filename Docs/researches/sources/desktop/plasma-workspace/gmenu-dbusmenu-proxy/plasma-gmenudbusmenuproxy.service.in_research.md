# Research: sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/plasma-gmenudbusmenuproxy.service.in

Source group: `group-012541-ed338a530d46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/CMakeLists.txt`
- Purpose: Builds and installs `gmenudbusmenuproxy`, generates Qt DBus bindings/adaptors for GTK menu/action interfaces, and registers logging category metadata.
- Important symbols/config: `GMENU_DBUSMENU_PROXY_SRCS`; `qt_add_dbus_adaptor` for `com.canonical.dbusmenu.xml`; `qt_add_dbus_interface` for `org.gtk.Actions.xml` and `org.gtk.Menus.xml`; `ecm_qt_declare_logging_category` (`kde.dbusmenuproxy`).
- Dependencies: Qt Core/DBus/GuiPrivate, KF6 CoreAddons/ConfigCore/DBusAddons/WindowSystem/Crash, XCB. `AppMenuGtkModule` found as runtime package; XCB is required.
- Integration role: Connects proxy sources with shared `libdbusmenuqt` type code and installs autostart `.desktop` + user systemd unit.
- Risks: Uses private Qt API (`Qt::GuiPrivate`), which can be ABI-sensitive across Qt versions.
- Study notes: Cross-check generated interfaces (`gtkactions_interface`, `gtkmenus_interface`) with XML signatures when debugging DBus type issues.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/actions.cpp`
- Purpose: Runtime wrapper over `org.gtk.Actions` DBus interface: load all actions, trigger actions, track incremental action changes.
- Important symbols/config: `Actions::load()`, `trigger()`, `onActionsChanged()`; signals `loaded`, `failedToLoad`, `actionsChanged`.
- Dependencies: `OrgGtkActionsInterface` (generated), Qt DBus async machinery (`QDBusPendingCallWatcher`), `GMenuActionMap` types.
- Integration role: Supplies action state/enabled metadata to `Window` and emits dirty action names for menu property refresh.
- Risks: No retry/backoff on DBus errors; state-change logic assumes first state element is authoritative; noisy info logs for benign mismatch events.
- Study notes: Trace `platform_data` startup ID logic (`_TIME<timestamp>`) when action activation integration differs across GTK apps.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/actions.h`
- Purpose: Declares action cache/DBus bridge object.
- Important symbols/config: `QScopedPointer<OrgGtkActionsInterface, QScopedPointerDeleteLater> m_interface`, `GMenuActionMap m_actions`.
- Dependencies: Generated interface header and local `gdbusmenutypes_p.h`.
- Integration role: API consumed by `Window` (`get`, `getAll`, `trigger`, change signals).
- Risks: `isValid()` equates validity to non-empty cache (empty-but-reachable service appears invalid).
- Study notes: Consider whether “loaded but empty” should be distinguishable from failure.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/gdbusmenutypes_p.cpp`
- Purpose: Serializers/deserializers and DBus metatype registration for GTK menu/action custom structs.
- Important symbols/config: `operator<<`/`operator>>` for `GMenuItem`, `GMenuSection`, `GMenuChange`, `GMenuAction`, `GMenuActionsChange`; `GDBusMenuTypes_register()`.
- Dependencies: Qt DBus argument/metatype system.
- Integration role: Enables generated DBus stubs to marshal GTK DBus payloads into C++ structs.
- Risks: Serialization order must exactly match DBus signatures; mismatch causes silent decode failures.
- Study notes: Keep this file and XML signatures in lockstep.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/gdbusmenutypes_p.h`
- Purpose: Defines local GTK DBus payload types and aliases.
- Important symbols/config: `GMenuItem`, `GMenuSection`, `GMenuChange`, `GMenuAction`, `GMenuActionsChange`, plus list/map aliases.
- Dependencies: Qt containers/variant/signature and DBus argument forward declaration.
- Integration role: Shared type contract between generated interfaces, `Menu`, `Actions`, and `Window`.
- Risks: Packing IDs into plain `uint/int` everywhere can hide overflow/format assumptions.
- Study notes: `GMenuAction.state` is `QVariantList` even when updates often provide single value.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/gmenudbusmenuproxy.desktop`
- Purpose: KDE autostart entry for the proxy process.
- Important symbols/config: `Exec=gmenudbusmenuproxy`, `OnlyShowIn=KDE`, `NoDisplay=true`, `X-KDE-autostart-phase=1`, `X-systemd-skip=true`.
- Dependencies: KDE session autostart environment.
- Integration role: Starts proxy during Plasma session startup (desktop-file path).
- Risks: Dual startup paths (desktop + systemd unit) require coordination to avoid duplicates.
- Study notes: Check session behavior alongside installed systemd user service template.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/icons.cpp`
- Purpose: Heuristic mapping from diverse GTK/LibreOffice/GIMP action IDs to KDE icon names.
- Important symbols/config: `Icons::actionIcon`; large static mapping table; normalization passes for prefixes (`unity`, `.uno:`, `dup:1:`), query stripping, lowercase fallback.
- Dependencies: Qt `QHash`, `QRegularExpression`.
- Integration role: Used in `Window::gMenuToDBusMenuProperties` to set `icon-name` for DBusMenu consumers.
- Risks: Hardcoded map can drift; duplicate keys exist; heuristic rewrites may mis-map uncommon actions.
- Study notes: Best debug path is logging original action ID + each normalization step.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/icons.h`
- Purpose: Declares icon mapping helper namespace function.
- Important symbols/config: `QString actionIcon(const QString &actionName);`
- Dependencies: Qt `QString`.
- Integration role: Small utility API consumed by `Window`.
- Risks: None notable beyond mapping quality.
- Study notes: Keep interface minimal; behavior entirely in `.cpp`.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/main.cpp`
- Purpose: Process entrypoint; sets XCB platform, initializes KDE app metadata/crash handling, and runs `MenuProxy`.
- Important symbols/config: forces `QT_QPA_PLATFORM=xcb`; aborts if not X11 (`KWindowSystem::isPlatformX11()`); unique DBus service via `KDBusService`.
- Dependencies: Qt GUI app loop, KF6 `KCrash`, `KAboutData`, `KWindowSystem`.
- Integration role: Boots long-running background proxy daemon.
- Risks: Hard X11 gate means unusable on Wayland by design.
- Study notes: If startup issues occur, validate environment variable override timing and platform detection path.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/menu.cpp`
- Purpose: Maintains subscribed GTK menu trees (`org.gtk.Menus`), updates internal menu model on `Changed` signals, emits dirty menu/item IDs.
- Important symbols/config: `start`, `stop`, `onMenuChanged`, `actionsChanged`, `m_subscriptions`, `m_menus`.
- Dependencies: Generated `OrgGtkMenusInterface`, DBus async watchers, `Utils` ID packing helpers.
- Integration role: Core menu state source feeding `Window` layout/property DBus responses.
- Risks: `stop()` subscription removal predicate appears incorrect (likely removes too much/all); limited bounds checks (`removeAt` TODO); some update paths rely on assumptions about GTK sender behavior.
- Study notes: Verify subscription lifecycle carefully; it affects delayed `GetLayout` fulfillment and menu disappearance signaling.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/menu.h`
- Purpose: Declares menu subscription/state manager class.
- Important symbols/config: signals `itemsChanged`, `menusChanged`, `subscribed`, `failedToSubscribe`; slot `actionsChanged`.
- Dependencies: local GTK DBus types + libdbusmenuqt types + generated menu interface.
- Integration role: Adapter between raw GTK menu DBus stream and higher-level `Window` DBusMenu proxy logic.
- Risks: Declared but unclear/unused private methods (`init`, `initMenu`, `menuChanged`) may indicate stale API surface.
- Study notes: Header suggests evolving design; reconcile with implementation to spot dead declarations.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/menuproxy.cpp`
- Purpose: Top-level orchestrator: watches global menu registrar availability, manages GTK settings toggles, tracks X11 windows, spawns `Window` proxies, writes `_KDE_NET_WM_APPMENU_*` properties.
- Important symbols/config: service names/constants (`org.kde.plasma.gmenu_dbusmenu_proxy`, `com.canonical.AppMenu.Registrar`), GTK property atoms, GTK module key `appmenu-gtk-module`.
- Dependencies: Qt DBus, KX11Extras/KWindowSystem/KWindowInfo, KConfig/KDirWatch, XCB atom/property APIs.
- Integration role: Bridges X11 window metadata + GTK DBus endpoints into per-window DBusMenu-exporting `Window` objects.
- Risks: Manual file rewrite for `~/.gtkrc-2.0` may conflict with other writers; X11 atom/property assumptions; no deep recovery path if per-window initialization partly fails.
- Study notes: Critical integration seam is window-property discovery (`_GTK_*`) and registrar availability timing.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/menuproxy.h`
- Purpose: Declares proxy daemon controller.
- Important symbols/config: window add/remove slots, GTK settings writers, atom helper methods, `m_windows` ownership map.
- Dependencies: XCB atom type, Qt/KDE forward declarations.
- Integration role: Publicly minimal, privately owns full orchestration state.
- Risks: Raw pointer map (`QHash<WId, Window*>`) requires disciplined lifecycle (currently handled via `qDeleteAll`/`take`).
- Study notes: Useful entry header when tracing ownership and shutdown paths.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/org.gtk.Actions.xml`
- Purpose: DBus introspection contract for GTK actions interface.
- Important symbols/config: methods `List`, `Describe`, `DescribeAll`, `Activate`, `SetState`; signal `Changed`; Qt type annotations mapping DBus signatures to C++ aliases (`GMenuAction`, `GMenuActionMap`, `StringBoolMap`).
- Dependencies: Qt DBus codegen.
- Integration role: Source of generated `OrgGtkActionsInterface` used by `Actions`.
- Risks: Annotation/signature mismatches would break generated marshalling at runtime.
- Study notes: `Changed` carries incremental delta pieces (removals, enabled/state changes, additions).

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/org.gtk.Menus.xml`
- Purpose: DBus introspection contract for GTK menus interface.
- Important symbols/config: methods `Start`, `End`; signal `Changed`; type annotations for `QList<uint>` and `GMenuItemList/GMenuChangeList`.
- Dependencies: Qt DBus codegen.
- Integration role: Source of generated `OrgGtkMenusInterface` used by `Menu`.
- Risks: `Start` semantics (which groups become subscribed) are assumed in code comments and may vary by app behavior.
- Study notes: Compare `Changed` tuple layout with `GMenuChange` serializer ordering.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/plasma-gmenudbusmenuproxy.service.in`
- Purpose: systemd user service template for proxy daemon.
- Important symbols/config: `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/gmenudbusmenuproxy`, `Restart=on-failure`, `PartOf=graphical-session.target`, `After=plasma-core.target`.
- Dependencies: systemd user session + CMake configured path substitution.
- Integration role: Alternative/primary session startup path in Plasma.
- Risks: Startup ordering assumptions with global menu registrar/service readiness.
- Study notes: Combined with desktop autostart metadata, this controls actual process lifecycle behavior in session.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/utils.cpp`
- Purpose: Small helpers for ID packing/unpacking and action-name extraction from menu items.
- Important symbols/config: `treeStructureToInt`, `intToTreeStructure`, `itemActionName`.
- Dependencies: Qt variant map/string.
- Integration role: Shared utility between `Menu` and `Window` for DBusMenu integer ID protocol.
- Risks: Decimal packing (`*1000000`, `*1000`) imposes implicit bounds (section/index < 1000) and can collide if exceeded.
- Study notes: If weird ID routing appears, inspect this first.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/utils.h`
- Purpose: Declares helper functions in `Utils` namespace.
- Important symbols/config: conversion APIs and action-name accessor.
- Dependencies: Qt `QString`/`QVariantMap`.
- Integration role: Common glue across menu/action translation code.
- Risks: Contract is undocumented beyond names; callers must know index starts at 1 for items.
- Study notes: Good candidate for explicit invariant comments if future refactor happens.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/window.cpp`
- Purpose: Per-window bridge that exposes DBusMenu API, merges GTK menu/action sources, translates GTK menu item fields to DBusMenu properties, and forwards activation events.
- Important symbols/config: action prefixes (`app.`, `unity.`, `win.`); DBus adaptor registration (`/MenuBar/<n>`); `GetLayout`, `Event`, `gMenuToDBusMenuProperties`.
- Dependencies: `Menu`, `Actions`, generated DBus adaptor/types, icon and shortcut conversion helpers, Qt DBus context.
- Integration role: Core protocol translator between GTK GMenu/action model and consumers expecting Canonical DBusMenu-style interface.
- Risks: Complex alias/submenu resolution in `GetLayout` (partial recursion handling, TODO/FIXME markers); ignores requested recursion depth; potential property overwrite bug (`icon` from source replaced unconditionally by action-derived icon).
- Study notes: Most behavior bugs likely live here; focus on `GetLayout` delayed-reply flow and property mapping correctness.

## FILE: `sources/desktop/plasma-workspace/gmenu-dbusmenu-proxy/window.h`
- Purpose: Declares per-window proxy class and exported DBusMenu methods/signals.
- Important symbols/config: DBus properties `Status`, `Version`; methods `GetLayout`, `Event`, `AboutToShow`; internal pointers to two menus and three action sets.
- Dependencies: Qt DBus context, libdbusmenuqt types, local gmenu types.
- Integration role: Public DBus-facing contract implementation and per-window state container.
- Risks: Many mutable pointers/state fields; correctness depends on signal ordering between menus/actions.
- Study notes: Header is the fastest map of end-to-end flow: discovery -> init -> DBus export -> live updates.

