# Research: sources/desktop/gnome-shell/js/portalHelper/main.js

Source group: `group-010237-628e8d508af0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/gnome-shell/js/portalHelper/main.js`

### Purpose
Implements GNOME Shell’s captive-portal helper app: a DBus-activated GTK/Adwaita window with an embedded WebKit view that drives hotspot login flows, reports status back over DBus, and triggers connectivity rechecks until login is confirmed.

### Important Symbols and Configuration
- `PortalHelperResult`: status values sent to shell (`CANCELLED`, `COMPLETED`, `RECHECK`).
- `PortalHelperSecurityLevel`: UI security state (`NOT_YET_DETERMINED`, `SECURE`, `INSECURE`).
- `CONNECTIVITY_CHECK_HOST` / `CONNECTIVITY_CHECK_URI`: `nmcheck.gnome.org` probe target used to detect portal completion.
- `CONNECTIVITY_RECHECK_RATELIMIT_TIMEOUT`: 5s recheck throttle to avoid spamming checks.
- `HTTP_URI_FLAGS`: permissive/normalized GLib URI parsing flags.
- `PortalSecurityButton`: menu button showing host + secure/insecure message.
- `PortalWindow`: main login browser window; owns WebKit session/context, security indicator, navigation policy, zoom actions.
- `WebPortalHelper`: `Adw.Application` service exposing DBus methods (`Authenticate`, `Close`, `Refresh`) and serializing requests via an internal queue.
- `HelperDBusInterface = loadInterfaceXML('org.gnome.Shell.PortalHelper')`: DBus contract binding.

### Dependencies
- GI libraries: `Adw`, `Gtk4`, `WebKit 6.0`, `Gio`, `GLib`, `GObject`.
- Localization: `gettext`, `Config.GETTEXT_PACKAGE`, `Config.LOCALEDIR`.
- Shell-local modules: `../misc/config.js`, `../misc/fileUtils.js`.
- System args: `programInvocationName`, `programArgs`.

### Integration Role
- Runs as `org.gnome.Shell.PortalHelper` with `IS_SERVICE`, exported DBus object.
- GNOME Shell requests auth via `Authenticate(connection, url, timestamp)`.
- App opens one active portal window at a time (`_queue` head), emitting DBus `StatusChanged(connection, result)` as navigation progresses.
- Completion heuristic: for GNOME default probe URL, once redirected away and later back to `nmcheck.gnome.org`, emit `COMPLETED`.
- Otherwise emits periodic/throttled `RECHECK` so shell/network stack can reassess connectivity.

### Risks / Edge Cases
- TLS-error path explicitly allows the failing certificate for host and reloads; necessary for hostile portals but weakens strict TLS guarantees in-session.
- Recheck timeout computes `seconds` via division; relies on API accepting non-integer/coercion behavior.
- Completion logic is host-based and redirect-dependent; unusual portal flows may cause false negatives/extra rechecks.
- `NO_PROXY` and ephemeral session are intentional for portal isolation, but may differ from user browsing expectations.

### Study Notes
- Good file to study GNOME JS patterns: `GObject.registerClass`, GI signal wiring, async app lifecycle (`runAsync`), DBus export with `wrapJSObject`.
- Navigation-policy handling is central: new-window suppression with user-gesture exception, redirect tracking, and status signaling.
- Zoom handling uses fixed steps (from Epiphany), including nearest-step fallback for non-exact current zoom.

