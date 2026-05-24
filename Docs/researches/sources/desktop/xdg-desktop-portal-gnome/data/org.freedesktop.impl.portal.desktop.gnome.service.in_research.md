# Research: sources/desktop/xdg-desktop-portal-gnome/data/org.freedesktop.impl.portal.desktop.gnome.service.in

Source group: `group-017657-d747841e57c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/data/gnome.portal.in`
- **Purpose:** Template for the portal descriptor consumed by `xdg-desktop-portal` to discover the GNOME backend.
- **Important symbols/config:** `DBusName=org.freedesktop.impl.portal.desktop.gnome`, `Interfaces=@PORTALS@;`, `UseIn=gnome`.
- **Dependencies:** `@PORTALS@` is injected at build time from Meson.
- **Integration role:** Declares which portal interfaces this backend implements and restricts selection to GNOME sessions.
- **Risks/study notes:** Interface list drift vs real implementation can cause runtime capability mismatches.

## `sources/desktop/xdg-desktop-portal-gnome/data/meson.build`
- **Purpose:** Build/install wiring for portal metadata, D-Bus service files, systemd user unit, and desktop entry localization.
- **Important symbols/config:** `gnome_portal_interfaces` list, `gnome_portal_conf.set('PORTALS', ';'.join(...))`, `libexecdir_conf`, `portal_dir`, `dbus_service_dir`, `systemduserunitdir`.
- **Dependencies:** Meson `i18n` module, template files (`*.in`), gettext `po/`, install directories from top-level Meson options.
- **Integration role:** Produces installed artifacts that activate backend via D-Bus/systemd and advertise supported portal interfaces.
- **Risks/study notes:** Missing interface names or wrong install dirs silently break portal discovery/activation; `systemduserunitdir` conditional means behavior differs by distro setup.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.freedesktop.Accounts.User.xml`
- **Purpose:** Introspection spec for `org.freedesktop.Accounts.User` methods/properties/signals (per-user account management).
- **Important symbols/config:** Mutating methods (`SetUserName`, `SetPassword`, `SetAutomaticLogin`, etc.), read-only properties (`Uid`, `AccountType`, `Locked`, etc.), `Changed` signal, PolicyKit auth docs.
- **Dependencies:** AccountsService daemon semantics, PolicyKit authorization IDs, GLib D-Bus tooling annotations.
- **Integration role:** Likely used by GNOME portal/account UI paths to understand and call account operations safely.
- **Risks/study notes:** Highly privileged operations; some methods have side effects (unlocking account, moving homedir). Callers must handle permission and `Failed` errors explicitly.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.freedesktop.Accounts.xml`
- **Purpose:** Introspection spec for top-level `org.freedesktop.Accounts` daemon APIs.
- **Important symbols/config:** User lifecycle methods (`CreateUser`, `DeleteUser`, `CacheUser`, `UncacheUser`), lookup methods, signals (`UserAdded`, `UserDeleted`), `DaemonVersion`.
- **Dependencies:** AccountsService + PolicyKit auth (`org.freedesktop.accounts.user-administration` etc.).
- **Integration role:** Entry-point APIs to enumerate/find/manage users and receive account lifecycle notifications.
- **Risks/study notes:** Not an exhaustive user list (`ListCachedUsers` caveat); admin authorization required for destructive calls.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.freedesktop.impl.portal.desktop.gnome.service.in`
- **Purpose:** D-Bus service activation file template for GNOME portal backend.
- **Important symbols/config:** `Name=org.freedesktop.impl.portal.desktop.gnome`, `Exec=@libexecdir@/xdg-desktop-portal-gnome`, `SystemdService=xdg-desktop-portal-gnome.service`.
- **Dependencies:** D-Bus session bus, systemd user service, Meson `@libexecdir@` substitution.
- **Integration role:** Enables on-demand activation of backend process when bus name is requested.
- **Risks/study notes:** Wrong executable path or service name causes activation failure and portal requests timing out.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.GlobalShortcutsProvider.xml`
- **Purpose:** Interface for UI-driven global shortcut binding workflow.
- **Important symbols/config:** `BindShortcuts(app_id, parent_window, shortcuts) -> results` with tuple/vardict schema (`description`, `preferred_trigger`, returned `shortcut`).
- **Dependencies:** GNOME Settings-side UI, GlobalShortcuts portal data model (`a(sa{sv})`).
- **Integration role:** Collects user consent/choices and persists shortcut preferences.
- **Risks/study notes:** Vardict schema is flexible but brittle; mismatched key types or malformed arrays can break client interoperability.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.GlobalShortcutsRebind.xml`
- **Purpose:** Interface to propagate shortcut rebind requests to compositor/clients.
- **Important symbols/config:** `RebindShortcuts(app_id, shortcuts)` using `a(sa{sv})` with optional `description` and `shortcuts`.
- **Dependencies:** Consumers/producers must agree on shortcut tuple schema.
- **Integration role:** Runtime synchronization path after user-driven shortcut changes.
- **Risks/study notes:** No return payload means failures likely surface via D-Bus errors only; robust caller error handling is important.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Mutter.DisplayConfig.xml`
- **Purpose:** Large introspection API for monitor topology, modes, scaling, transforms, backlight, gamma, and monitor config apply flows.
- **Important symbols/config:** `GetResources`, `ApplyConfiguration`, `GetCurrentState`, `ApplyMonitorsConfig`, `PowerSaveMode`, `MonitorsChanged`; complex struct signatures.
- **Dependencies:** Mutter internals, display stack (KMS/XRandR concepts), strict serial-based optimistic concurrency.
- **Integration role:** Backend bridge for display-related portal features and monitor-aware UX.
- **Risks/study notes:** High complexity and many typed tuples create parsing/validation risk; stale `serial` leads to rejected writes; comments note private/evolving behavior.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Mutter.InputCapture.xml`
- **Purpose:** Private mutter API for input-capture sessions and trigger barriers.
- **Important symbols/config:** `CreateSession`, session methods (`GetZones`, `AddBarrier`, `Enable/Disable`, `Release`, `Close`), `ConnectToEIS` with Unix FD, capability bitmask.
- **Dependencies:** Mutter + EIS (libei path), D-Bus FD passing support.
- **Integration role:** Likely backing for InputCapture portal implementation in GNOME.
- **Risks/study notes:** Explicitly private/no compatibility guarantee; clients should minimize assumptions and gate by capability/protocol version where possible.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Mutter.RemoteDesktop.xml`
- **Purpose:** Private mutter API for remote desktop sessions, input injection, and clipboard sync.
- **Important symbols/config:** `CreateSession`, `SupportedDeviceTypes`, `Version`; session methods for keyboard/pointer/touch events, clipboard methods/signals, `ConnectToEIS` FD.
- **Dependencies:** Mutter, D-Bus FD passing, EIS, clipboard MIME negotiation.
- **Integration role:** Core compositor-side control plane for RemoteDesktop portal behavior.
- **Risks/study notes:** Security-sensitive surface (input injection/clipboard); stateful protocol (serials, enable/disable ownership) requires strict sequencing.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Mutter.ScreenCast.xml`
- **Purpose:** Private mutter API for screencast sessions and stream objects.
- **Important symbols/config:** `CreateSession(properties)`, session `RecordMonitor/Window/Area/Virtual`, stream signal `PipeWireStreamAdded(node_id)`, stream `Parameters`.
- **Dependencies:** Mutter screencast service, PipeWire node lifecycle, versioned optional properties (`cursor-mode`, `is-recording`, `disable-animations`, etc.).
- **Integration role:** Backend interface underpinning ScreenCast portal flows.
- **Risks/study notes:** Version-dependent property availability can cause compatibility bugs; stream setup is asynchronous and must wait for `PipeWireStreamAdded`.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Shell.Introspect.xml`
- **Purpose:** GNOME Shell state introspection API for running apps/windows and shell properties.
- **Important symbols/config:** `GetRunningApplications`, `GetWindows`, signals (`RunningApplicationsChanged`, `WindowsChanged`), properties (`AnimationsEnabled`, `ScreenSize`, `version`).
- **Dependencies:** GNOME Shell D-Bus service and its internal window/app model.
- **Integration role:** Read-side data source for portal logic that needs active app/window/screen context.
- **Risks/study notes:** Property/key dictionaries are semi-structured; callers must tolerate missing keys and evolving interface versions.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Shell.Screenshot.xml`
- **Purpose:** GNOME Shell screenshot capture API (interactive and programmatic).
- **Important symbols/config:** `InteractiveScreenshot`, `Screenshot`, `ScreenshotWindow`, `ScreenshotArea`, `FlashArea`, `SelectArea`, `PickColor`.
- **Dependencies:** Shell screenshot UI/implementation and filesystem/URI handling.
- **Integration role:** Likely used by Screenshot portal implementation to delegate capture to shell UX.
- **Risks/study notes:** Filename semantics vary (absolute vs basename fallback dirs); callers should treat returned `success` and resulting path as authoritative.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gnome.Shell.xml`
- **Purpose:** Core GNOME Shell control/introspection API subset.
- **Important symbols/config:** `Eval`, accelerator grab/ungrab APIs, UI control methods (`FocusSearch`, `ShowApplications`, `ShowOSD`), signals (`AcceleratorActivated/Deactivated`), properties (`Mode`, `OverviewActive`, `ShellVersion`).
- **Dependencies:** GNOME Shell service behavior and keybinding/action mode enums.
- **Integration role:** Potential control path for shortcuts and shell interaction used by portal backend components.
- **Risks/study notes:** `Eval` is especially sensitive; interfaces here are powerful and should be tightly permissioned in callers.

## `sources/desktop/xdg-desktop-portal-gnome/data/org.gtk.Notifications.xml`
- **Purpose:** D-Bus API for GTK notification add/remove and action callbacks.
- **Important symbols/config:** `AddNotification(app_id, id, notification)`, `RemoveNotification`, `ActionInvoked` signal payload (`action`, `parameter`, `platform_data`).
- **Dependencies:** GTK notification serialization format (`a{sv}`), app ID and notification ID stability.
- **Integration role:** Notification portal/backend interop path for desktop notifications.
- **Risks/study notes:** Vardict payload contract is not self-described here; interoperability depends on external format agreement.

## `sources/desktop/xdg-desktop-portal-gnome/data/xdg-desktop-portal-gnome.desktop.in.in`
- **Purpose:** Desktop entry template for the portal backend application.
- **Important symbols/config:** `Exec=@libexecdir@/xdg-desktop-portal-gnome`, `NoDisplay=true`, symbolic icon and translatable `Name`.
- **Dependencies:** Meson substitution + i18n merge.
- **Integration role:** Installs an application descriptor mainly for desktop ecosystem integration/metadata.
- **Risks/study notes:** Marked `NoDisplay=true`; primarily service metadata, not user-launch target.

## `sources/desktop/xdg-desktop-portal-gnome/data/xdg-desktop-portal-gnome.service.in`
- **Purpose:** systemd user unit template for GNOME portal backend.
- **Important symbols/config:** `Type=dbus`, `BusName=org.freedesktop.impl.portal.desktop.gnome`, `ExecStart=@libexecdir@/xdg-desktop-portal-gnome`, session target bindings.
- **Dependencies:** systemd user instance and graphical session target availability.
- **Integration role:** Manages backend lifecycle and D-Bus name ownership in user session.
- **Risks/study notes:** Startup ordering tied to `graphical-session.target`; behavior can vary across environments that do not fully provide this target.

