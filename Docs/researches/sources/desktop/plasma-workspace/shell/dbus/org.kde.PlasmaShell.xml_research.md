# Research: sources/desktop/plasma-workspace/shell/dbus/org.kde.PlasmaShell.xml

Source group: `group-013140-be368761df77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/shell/dbus/org.kde.PlasmaShell.xml`

### Purpose
Defines the D-Bus introspection contract for the `org.kde.PlasmaShell` interface: external control and querying of Plasma Shell state, UI toggles, scripting, wallpaper management, shell switching, and change notifications.

### Important symbols / configuration
- Interface: `org.kde.PlasmaShell`
- Properties:
- `editMode` (`b`, readwrite): toggles shell edit mode.
- `shell` (`s`, read): current shell identifier.
- Core methods:
- UI/state toggles: `toggleDashboard`, `toggleActivityManager`, `toggleWidgetExplorer`, `setDashboardShown(show)`, `activateLauncherMenu`, `refreshCurrentShell`.
- Shell control: `changeShell(shell)`.
- Scripting/introspection: `evaluateScript(script) -> output`, `dumpCurrentLayoutJS() -> ay`.
- Environment/state queries: `color() -> u`, `immutable() -> b`.
- Layout/theme: `loadLookAndFeelDefaultLayout(layout)`.
- Wallpaper API: `wallpaper(screenNum) -> a{sv}` and `setWallpaper(wallpaperPlugin, parameters, screenNum)`, with Qt DBus type annotations mapping `a{sv}` to `QVariantMap`.
- Internal async API: `grabContainmentImage(name, width, height, targetPath) -> result` explicitly marked internal and delayed-reply.
- Signals:
- `shellChanged(shell)`, `wallpaperChanged(screenNum)`, `colorChanged(changedColor)`.

### Dependencies
- D-Bus introspection DTD (`freedesktop` DBus XML format).
- Qt DBus type system via annotations (`org.qtproject.QtDBus.QtTypeName.*`, `QVariantMap`).
- Plasma Shell runtime implementation must provide backing behavior for each method/property/signal.

### Integration role
Acts as the ABI-like IPC boundary between Plasma Shell and callers (e.g., system tools, KDE components, scripts, automation). This XML is the authoritative schema used for method signatures, type expectations, and signal contracts.

### Risks
- `evaluateScript` exposes script execution surface; misuse can affect shell state/security.
- `changeShell`, layout loading, wallpaper setting can cause disruptive UX/state churn if called unexpectedly.
- `grabContainmentImage` is asynchronous; blocking clients risk deadlocks/timeouts (comment explicitly warns against blocking waits).
- `a{sv}` payloads are flexible but can produce runtime type mismatches if callers/implementers diverge.

### Study notes
- Distinguish stable/public-looking methods from explicitly internal API (`grabContainmentImage`).
- Track type fidelity carefully (`u` vs `i`, `b`, `s`, `ay`, `a{sv}`) when generating bindings/tests.
- Signal coverage (`shellChanged`, `wallpaperChanged`, `colorChanged`) is key for reactive integrations; polling should be avoidable.

