# Research: sources/desktop/qtbase/src/3rdparty/dbus-ifaces/com.canonical.AppMenu.Registrar.xml

Source group: `group-013888-b8883870a644`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/dbus-ifaces/REUSE.toml`
- **Purpose**: Declares REUSE/SPDX metadata for all files in this `dbus-ifaces` subtree.
- **Important symbols/config**:
  - `version = 1` (REUSE schema version).
  - One `[[annotations]]` block with `path = ["*"]` and `precedence = "override"` applies to every file here.
  - SPDX fields set to `Copyright © 2011-2018 The KDE community` and `BSD-3-Clause`.
  - Comment explicitly says license/copyright still needs to be made “proper,” and cites upstream source URLs.
- **Dependencies**: REUSE tooling expectations plus SPDX-compatible scanners.
- **Integration role**: Keeps vendored D-Bus XML interface files license-auditable inside Qt’s 3rdparty area.
- **Risks**:
  - “Need to get the proper copyright and license” suggests metadata may be provisional.
  - Blanket override can hide per-file licensing differences if upstream files diverge.
- **Study notes**:
  - Verify each referenced upstream XML’s current license headers.
  - Confirm whether per-file annotations are now required instead of a wildcard override.

## `sources/desktop/qtbase/src/3rdparty/dbus-ifaces/com.canonical.AppMenu.Registrar.xml`
- **Purpose**: D-Bus introspection spec for `com.canonical.AppMenu.Registrar`, mapping application window IDs to exported menu objects.
- **Important symbols/config**:
  - Interface: `com.canonical.AppMenu.Registrar`.
  - Methods:
    - `RegisterWindow(windowId:u, menuObjectPath:o)`
    - `UnregisterWindow(windowId:u)`
    - `GetMenuForWindow(windowId:u) -> (service:s, menuObjectPath:o)`
  - Documentation references `com.canonical.dbusmenu` as the menu transport protocol.
- **Dependencies**:
  - Freedesktop D-Bus introspection format.
  - X11-style `windowId` (`u`) semantics.
  - External `dbusmenu` interface/provider.
- **Integration role**: Provides contract data for code that discovers/exports global menubars over D-Bus (historically Unity/Ayatana/KDE interop paths).
- **Risks**:
  - XWindow ID coupling limits portability outside X11-centric flows.
  - Doc note warns multi-connection D-Bus clients can mis-register if wrong bus connection is used.
  - Upstream protocol drift may break compatibility if this vendored XML is stale.
- **Study notes**:
  - Check where this XML is consumed in Qt (generated adaptors/interfaces vs runtime parsing).
  - Validate current compatibility with modern desktop stacks (Wayland paths often differ).

## `sources/desktop/qtbase/src/3rdparty/dbus-ifaces/org.freedesktop.Notifications.xml`
- **Purpose**: Introspection definition of the standard desktop notifications interface.
- **Important symbols/config**:
  - Interface: `org.freedesktop.Notifications`.
  - Signals:
    - `NotificationClosed(id:u, reason:u)`
    - `ActionInvoked(id:u, action_key:s)`
  - Methods:
    - `Notify(...) -> id:u`
    - `CloseNotification(id:u)`
    - `GetCapabilities() -> caps:as`
    - `GetServerInformation() -> name/vendor/version/spec_version`
  - Qt-specific annotation on `Notify` arg 6: `org.qtproject.QtDBus.QtTypeName.In6 = QVariantMap` for `hints` (`a{sv}`).
- **Dependencies**:
  - Freedesktop notification spec over session D-Bus.
  - QtDBus type mapping for variant dictionary handling.
- **Integration role**: Canonical interface contract for Qt-side notification clients/bridges.
- **Risks**:
  - Argument ordering in `Notify` is strict; mismatch causes silent interoperability issues.
  - `reason` values and capabilities are convention-driven; inconsistent server implementations are common.
- **Study notes**:
  - Compare with current Freedesktop spec revision for added/changed hints.
  - Audit Qt call sites for correct `actions` pair formatting and timeout semantics.

## `sources/desktop/qtbase/src/3rdparty/dbus-ifaces/org.kde.StatusNotifierItem.xml`
- **Purpose**: D-Bus interface for status notifier/system tray items (`org.kde.StatusNotifierItem`).
- **Important symbols/config**:
  - Read-only properties for identity/state (`Category`, `Id`, `Title`, `Status`, `WindowId`) and UI assets (`IconName`, `IconPixmap`, overlays, attention icons, `ToolTip`, `Menu`, `ItemIsMenu`).
  - Methods for host-driven interaction: `ContextMenu`, `Activate`, `SecondaryActivate`, `Scroll`.
  - Change notification signals: `NewTitle`, `NewIcon`, `NewAttentionIcon`, `NewOverlayIcon`, `NewMenu`, `NewToolTip`, `NewStatus(status:s)`.
  - QtDBus annotations map complex signatures:
    - `a(iiay)` -> `QXdgDBusImageVector`
    - `(sa(iiay)ss)` -> `QXdgDBusToolTipStruct`
- **Dependencies**:
  - KDE/StatusNotifier protocol ecosystem and watcher/host counterparts.
  - Custom Qt DBus marshalling types for image/tooltip structs.
- **Integration role**: Defines how Qt apps expose tray item metadata/actions to desktop hosts.
- **Risks**:
  - Custom type marshalling (`QXdgDBus*`) is a compatibility hotspot if struct packing differs.
  - Protocol behavior varies across desktop environments; partial signal/property support is common.
  - `WindowId`/menu interaction can be fragile across X11/Wayland boundaries.
- **Study notes**:
  - Locate definitions/registration of `QXdgDBusImageVector` and `QXdgDBusToolTipStruct`.
  - Cross-check against StatusNotifierWatcher/Host interfaces to understand full handshake lifecycle.

