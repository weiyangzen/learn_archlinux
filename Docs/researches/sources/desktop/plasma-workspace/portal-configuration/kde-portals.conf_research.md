# Research: sources/desktop/plasma-workspace/portal-configuration/kde-portals.conf

Source group: `group-013105-585237dc26f5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/portal-configuration/kde-portals.conf`

### Purpose
Defines KDE’s preferred XDG Desktop Portal backend mappings, so portal requests (from sandboxed/Wayland/Flatpak/Snap apps) resolve to KDE-specific implementations by default.

### Important Symbols / Configuration
- `[preferred]`: Portal backend preference section.
- `default=kde`: Global fallback backend is KDE.
- `org.freedesktop.impl.portal.Settings=kde;gtk;`: For Settings portal, prefer KDE backend first, then GTK as fallback.
- `org.freedesktop.impl.portal.Secret=kwallet`: Secret portal is handled by KWallet integration.
- `org.freedesktop.impl.portal.Notification=plasmanotify`: Notification portal is handled by Plasma notification backend.

### Dependencies
- `xdg-desktop-portal` (dispatcher that reads this config).
- KDE portal backend package (typically `xdg-desktop-portal-kde`).
- GTK portal backend for fallback (`xdg-desktop-portal-gtk`) due to `kde;gtk;`.
- KWallet service/component for secrets.
- Plasma notification service/backend (`plasmanotify` implementation).

### Integration Role
Acts as policy wiring between generic portal interface names and concrete desktop backends in Plasma sessions. It influences runtime behavior for app settings access, secret storage, and notifications, especially for sandboxed applications.

### Risks / Gotchas
- If specified backends are missing or not running, portal calls may fail or degrade.
- Mixed backend fallback (`kde;gtk;`) can produce inconsistent behavior/UI between apps.
- Secret handling depends on KWallet availability/unlock state.
- Notification backend naming must match installed implementation; mismatch can silently break portal notification routing.

### Study Notes
- Verify how this file is discovered (system path vs user override) in `xdg-desktop-portal`.
- Compare with GNOME/GTK portal preference files to understand cross-DE fallback patterns.
- Trace runtime selection via portal debug logs (`XDG_DESKTOP_PORTAL_DEBUG=1`) to confirm backend resolution order.

