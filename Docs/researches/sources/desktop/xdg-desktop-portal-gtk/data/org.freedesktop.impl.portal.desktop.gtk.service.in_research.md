# Research: sources/desktop/xdg-desktop-portal-gtk/data/org.freedesktop.impl.portal.desktop.gtk.service.in

Source group: `group-017670-6316065a4866`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gtk/data/gtk.portal.in`
- **Purpose:** Template for the portal registration file consumed by `xdg-desktop-portal` to discover this backend.
- **Important symbols/config:**
  - `DBusName=org.freedesktop.impl.portal.desktop.gtk`
  - `Interfaces=...` semicolon-separated impl interfaces, with Meson-substituted optional fragments (`@appchooser_iface@`, `@lockdown_iface@`, `@settings_iface@`, `@wallpaper_iface@`).
  - `UseIn=gnome` restricts backend selection context.
- **Dependencies:** Filled by Meson `configure_file`; depends on build options deciding which interfaces are advertised.
- **Integration role:** Acts as the runtime capability manifest matching what the service actually implements.
- **Risks:** If interface list and compiled features diverge, callers may see missing-method failures or hidden features.
- **Study notes:** Verify optional interface flags line up with compiled source modules and install path `xdg-desktop-portal/portals`.

## `sources/desktop/xdg-desktop-portal-gtk/data/meson.build`
- **Purpose:** Build/install orchestration for D-Bus metadata, service units, and desktop entry in `data/`.
- **Important symbols/config:**
  - `portal_dbus_interfaces` baseline impl XML list.
  - Feature gates: `wallpaper`, `settings`, `appchooser`, `lockdown` with `.allowed()`.
  - `gtk_portal` substitutions for `gtk.portal.in`.
  - Installs:
    - `gtk.portal` → `datadir/xdg-desktop-portal/portals`
    - D-Bus service file → `dbus_service_dir`
    - systemd user unit → `systemd_userunit_dir`
    - desktop file via `i18n.merge_file` → `datadir/applications`
- **Dependencies:** Meson, i18n module, external `desktop_portal_interfaces_dir`, runtime systemd + D-Bus conventions.
- **Integration role:** Single point ensuring advertised interfaces, D-Bus activation, systemd user activation, and desktop metadata are coherent.
- **Risks:** Option-dependent drift (enabled XML/interface string without implementation, or vice versa); install-dir mismatches can break activation.
- **Study notes:** Cross-check Meson options definitions and CI matrix coverage for all feature combinations.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.freedesktop.Accounts.User.xml`
- **Purpose:** Introspection spec for `org.freedesktop.Accounts.User` interface (per-user account object).
- **Important symbols/config:**
  - Mutating methods (`SetUserName`, `SetRealName`, `SetEmail`, `SetHomeDirectory`, `SetPassword`, etc.).
  - Read-only properties (`Uid`, `UserName`, `AccountType`, `LoginHistory`, `AutomaticLogin`, etc.).
  - `Changed` signal for user object updates.
  - Extensive PolicyKit authorization annotations in docs (not executable policy by itself).
- **Dependencies:** AccountsService daemon behavior, PolicyKit policy definitions, consumers parsing these types/enums.
- **Integration role:** Likely vendored interface contract used by portal GTK account-related codegen/proxying.
- **Risks:** Integer-encoded enums and side effects (password changes unlocking account, home move cost) are easy to mishandle; doc text includes copy/paste inconsistencies in some permission definitions.
- **Study notes:** Confirm which subset the portal backend actually calls; map enum values to concrete client-side constants.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.freedesktop.Accounts.xml`
- **Purpose:** Introspection spec for `org.freedesktop.Accounts` manager interface.
- **Important symbols/config:**
  - Discovery/query methods: `ListCachedUsers`, `FindUserById`, `FindUserByName`.
  - Admin lifecycle methods: `CreateUser`, `DeleteUser`, `CacheUser`, `UncacheUser`.
  - Signals: `UserAdded`, `UserDeleted`.
  - Property: `DaemonVersion`.
- **Dependencies:** AccountsService + PolicyKit; user object paths tie into `org.freedesktop.Accounts.User`.
- **Integration role:** Defines manager-level contract for account lookup/management that backend code may consume.
- **Risks:** `CreateUser` argument ordering in XML is non-intuitive (includes out arg before `accountType` in listing); callers must rely on introspection-generated bindings, not assumptions.
- **Study notes:** Check real AccountsService XML/version for compatibility with shipped copy.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.freedesktop.ScreenSaver.xml`
- **Purpose:** Introspection spec for freedesktop screensaver interface.
- **Important symbols/config:**
  - Lock/state methods: `Lock`, `GetActive`, `GetActiveTime`, `GetSessionIdleTime`, `SetActive`.
  - Inhibition flow: `Inhibit`/`UnInhibit`, `Throttle`/`UnThrottle` with cookie handles.
  - `ActiveChanged` signal.
- **Dependencies:** Session/locker service implementing this bus API.
- **Integration role:** Compatibility target for idle/lock/inhibit behavior in portal backend logic.
- **Risks:** Minimal schema docs; `SetActive` argument order in XML is unusual (`out` then `in`) and could be binding-sensitive.
- **Study notes:** Verify which implementation (GNOME/KDE/etc.) is actually called at runtime and whether method signatures match exactly.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.freedesktop.impl.portal.desktop.gtk.service.in`
- **Purpose:** D-Bus activation service template for the GTK portal backend.
- **Important symbols/config:**
  - `Name=org.freedesktop.impl.portal.desktop.gtk`
  - `Exec=@libexecdir@/xdg-desktop-portal-gtk`
  - `SystemdService=xdg-desktop-portal-gtk.service`
- **Dependencies:** D-Bus session service discovery, systemd user service, Meson substitution of `libexecdir`.
- **Integration role:** Bridges D-Bus name activation to systemd-managed process startup.
- **Risks:** Name or path mismatch breaks activation; dual D-Bus/systemd wiring must stay consistent with unit file.
- **Study notes:** Validate installed `.service` content in packaging outputs.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.gnome.ScreenSaver.xml`
- **Purpose:** Introspection spec for GNOME screensaver/lock API.
- **Important symbols/config:**
  - Methods: `Lock`, `GetActive`, `SetActive`, `GetActiveTime`.
  - Signal: `ActiveChanged`.
- **Dependencies:** GNOME session/lock components providing `org.gnome.ScreenSaver`.
- **Integration role:** GNOME-specific fallback/primary API surface for lock-state operations.
- **Risks:** Smaller surface than freedesktop variant; backend must handle API capability differences.
- **Study notes:** Compare call sites to ensure graceful fallback between GNOME and freedesktop APIs.

## `sources/desktop/xdg-desktop-portal-gtk/data/org.gnome.SessionManager.xml`
- **Purpose:** Full introspection contract for GNOME Session Manager.
- **Important symbols/config:**
  - Session env/init methods (`Setenv`, `GetLocale`, `InitializationError`).
  - Client lifecycle (`RegisterClient`, `UnregisterClient`, `GetClients`).
  - Inhibition model (`Inhibit`, `Uninhibit`, `IsInhibited`, `GetInhibitors`) with bitmask flags.
  - Session control (`Shutdown`, `Reboot`, `Logout`, `CanShutdown`, `IsSessionRunning`) and related signals/properties.
- **Dependencies:** GNOME session daemon semantics; cookie/flag protocol for inhibitor handling.
- **Integration role:** Likely used to implement portal `Inhibit` behavior by mapping portal requests to GNOME session inhibitors.
- **Risks:** Bitmask misuse or cookie leaks can leave stale inhibitors; force-logout semantics and user-override behavior need careful handling.
- **Study notes:** Trace how portal `Inhibit` categories map onto GNOME flag values (1/2/4/8/16).

## `sources/desktop/xdg-desktop-portal-gtk/data/xdg-desktop-portal-gtk.desktop.in.in`
- **Purpose:** Desktop entry template for the portal backend binary (hidden app entry).
- **Important symbols/config:**
  - `Type=Application`, `Name=Portal`, symbolic icon, `Exec=@libexecdir@/xdg-desktop-portal-gtk`, `NoDisplay=true`.
- **Dependencies:** Meson configure + i18n merge pipeline.
- **Integration role:** Provides desktop metadata primarily for session/app infrastructure rather than user launch.
- **Risks:** Wrong exec path can affect launch integration/debug tooling; hidden entry may reduce discoverability for manual diagnostics.
- **Study notes:** Confirm whether desktop file is required by any GNOME/session component or just packaging convention.

## `sources/desktop/xdg-desktop-portal-gtk/data/xdg-desktop-portal-gtk.service.in`
- **Purpose:** systemd user service template for the GTK portal backend.
- **Important symbols/config:**
  - Unit tied to graphical session: `PartOf=graphical-session.target`, `After=graphical-session.target`.
  - Service: `Type=dbus`, `BusName=org.freedesktop.impl.portal.desktop.gtk`, `ExecStart=@libexecdir@/xdg-desktop-portal-gtk`.
- **Dependencies:** systemd user instance, D-Bus name ownership, Meson `libexecdir`.
- **Integration role:** Runtime supervisor for backend process, coordinated with D-Bus activation.
- **Risks:** If `BusName` or exec differs from D-Bus `.service` file, activation/startup races or failures occur.
- **Study notes:** Check journald startup behavior and restart semantics in downstream packaging (no explicit `Restart=` here).

