# Research: sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.desktop.kde.desktop.in

Source group: `group-017678-e35ffde704ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-kde/data/CMakeLists.txt`
- Purpose: Build/install wiring for KDE portal metadata and activation artifacts.
- Important symbols/config: `configure_file(... @ONLY)` generates runtime `.desktop` and `.service` from templates; `ecm_install_configured_files` installs a configured systemd user unit.
- Dependencies: CMake, KDE ECM macros, install dir vars like `KDE_INSTALL_DBUSSERVICEDIR`, `KDE_INSTALL_APPDIR`, `KDE_INSTALL_SYSTEMDUSERUNITDIR`.
- Integration role: Publishes portal descriptor (`kde.portal`), D-Bus activation service, desktop entry, and systemd user unit so `xdg-desktop-portal` can discover and activate KDE backend.
- Risks: Mis-set install dir variables or missing ECM macro support will break discovery/activation; template substitutions must match actual installed binary path.
- Study notes: The file is the packaging nexus for runtime activation behavior, not feature logic.

## `sources/desktop/xdg-desktop-portal-kde/data/kde.portal`
- Purpose: Declares KDE backend capabilities to portal dispatcher.
- Important symbols/config: `DBusName=org.freedesktop.impl.portal.desktop.kde`; long `Interfaces=` list (Access, FileChooser, ScreenCast, RemoteDesktop, Settings, Usb, etc.); `UseIn=KDE`.
- Dependencies: xdg-desktop-portal portal selection mechanism; backend must actually implement listed interfaces on the declared bus name.
- Integration role: Capability manifest used by xdg-desktop-portal to route portal API calls to KDE implementation.
- Risks: Interface list drift (declared vs implemented) can cause runtime method failures or misrouting.
- Study notes: This is authoritative for advertised surface area in KDE sessions.

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.Accounts.User.xml`
- Purpose: D-Bus introspection for user identity fields from AccountsService user object.
- Important symbols/config: Read-only properties `UserName`, `RealName`, `IconFile`; signal `Changed`.
- Dependencies: `org.freedesktop.Accounts.User` provider on system/session D-Bus (typically AccountsService).
- Integration role: Gives typed contract for codegen or client-side DBus bindings in portal/account flows.
- Risks: Assumes property availability and semantics from external service; limited fields may constrain profile richness.
- Study notes: Pure interface contract, no KDE-specific behavior inside this XML.

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.Application.xml`
- Purpose: Introspection for standard application activation API.
- Important symbols/config: Methods `Activate`, `Open`, `ActivateAction`; `platform_data` typed as `a{sv}` with Qt annotations mapping to `QVariantMap`.
- Dependencies: D-Bus clients/servers implementing `org.freedesktop.Application`; QtDBus annotation consumer.
- Integration role: Enables typed invocation for launching/activating apps and actions from portal backend flows.
- Risks: Variant payload schema is loosely enforced; interop issues if callers disagree on `platform_data` keys.
- Study notes: Qt-specific annotations indicate this file likely feeds generated Qt DBus adaptors/interfaces.

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.PermissionStore.xml`
- Purpose: Full DBus contract for portal permission database operations (versioned API).
- Important symbols/config: Property `version`; CRUD-like methods (`Lookup`, `Set`, `Delete`, `SetValue`, `SetPermission`, `DeletePermission`, `GetPermission`, `List`); signal `Changed`; map type `a{sas}` annotated as `AppIdPermissionsMap`.
- Dependencies: Permission store service implementation; QtDBus type mapping for custom map alias; consumers expecting v2 semantics.
- Integration role: Central persistence interface for remembering app/resource permissions across portal features.
- Risks: Free-form table/id/app strings can create inconsistent schemas across portals; race/order concerns around `Changed`; variant `data` type requires strict caller discipline.
- Study notes: Comments are rich and define expected behavior clearly, including delete semantics and v2 addition (`DeletePermission`).

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.desktop.kde.cmake.in`
- Purpose: Template for D-Bus service activation file.
- Important symbols/config: `Name=org.freedesktop.impl.portal.desktop.kde`; `Exec=@CMAKE_INSTALL_FULL_LIBEXECDIR@/xdg-desktop-portal-kde`; `SystemdService=plasma-xdg-desktop-portal-kde.service`.
- Dependencies: CMake substitution; D-Bus service loader; systemd user manager.
- Integration role: Bridges D-Bus activation to either direct exec and named systemd user unit.
- Risks: Wrong substituted `Exec` path or mismatched `SystemdService` name breaks activation.
- Study notes: This is a generated artifact source, coupled tightly with the systemd unit template.

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.desktop.kde.desktop.in`
- Purpose: Hidden desktop entry for portal backend process metadata and KDE-specific interface declarations.
- Important symbols/config: `Exec` to backend binary; `NoDisplay=true`; extensive localized `Name[...]`; `X-KDE-Wayland-Interfaces` and `X-KDE-DBUS-Restricted-Interfaces`; `Icon=kde`.
- Dependencies: KDE/Plasma launcher metadata handling; Wayland/KWin protocol availability (`zkde_screencast_unstable_v1`, fake input, window management).
- Integration role: Advertises runtime requirements/permissions and executable identity in desktop ecosystem.
- Risks: Wayland interface declarations are environment-sensitive; missing protocol support can limit screencast/remote-desktop behavior.
- Study notes: File mixes i18n label data with security/capability hints relevant to compositor and D-Bus restrictions.

## `sources/desktop/xdg-desktop-portal-kde/data/org.freedesktop.portal.Documents.xml`
- Purpose: Minimal introspection for document portal access helpers.
- Important symbols/config: `GetMountPoint` and `Info`; both return `path` as byte array (`ay`), `Info` takes `doc_id`.
- Dependencies: Documents portal service implementing `org.freedesktop.portal.Documents`.
- Integration role: Lets KDE portal backend resolve document IDs/mount points for sandbox file mediation.
- Risks: Using `ay` for paths requires careful encoding/decoding discipline; minimal API means callers need extra logic elsewhere.
- Study notes: Contract is intentionally small, likely for lookup rather than management.

## `sources/desktop/xdg-desktop-portal-kde/data/org.kde.KIOFuse.VFS.xml`
- Purpose: Introspection for KIOFuse virtual filesystem path/url translation.
- Important symbols/config: Methods `remoteUrl(localPath)->string` and `mountUrl(remoteUrl)->string`.
- Dependencies: `org.kde.KIOFuse.VFS` service availability.
- Integration role: Enables portal/backend code to map between local fuse mount paths and remote URLs.
- Risks: Runtime dependency on KIOFuse; mount availability/state can affect method success.
- Study notes: Straightforward two-method bridge, useful in file chooser/document flows involving remote resources.

## `sources/desktop/xdg-desktop-portal-kde/data/plasma-xdg-desktop-portal-kde.service.in`
- Purpose: systemd user unit template for KDE portal backend process.
- Important symbols/config: `PartOf=graphical-session.target`, `After=plasma-core.target`, `ExecStart` path template, `BusName=org.freedesktop.impl.portal.desktop.kde`, `Restart=no`.
- Dependencies: systemd user session, Plasma session targets, CMake path substitution.
- Integration role: Session-scoped lifecycle and D-Bus name ownership configuration for portal backend.
- Risks: Ordering assumptions (`After=plasma-core.target`) can impact startup timing; `Restart=no` means failures rely on D-Bus reactivation rather than automatic restart loop.
- Study notes: Complements D-Bus service file; together they define activation and process supervision model.

