# Research: sources/desktop/gnome-shell/js/dbusServices/screensaver/screenSaverService.js

Source group: `group-010232-8e6b45a7f114`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/js/dbusServices/screensaver/main.js`

### Purpose
Entry point for the screensaver D-Bus service process. It instantiates a generic `DBusService` wrapper with the public bus name `org.gnome.ScreenSaver` and a `ScreenSaverService` implementation, then starts the async service loop.

### Important symbols / configuration
- `main()`: async startup function.
- `DBusService('org.gnome.ScreenSaver', new ScreenSaverService())`:
  - Public service name exported on D-Bus: `org.gnome.ScreenSaver`.
- `service.runAsync()`: hands control to service runtime.

### Dependencies
- Local module `./dbusService.js` (`DBusService`).
- Local module `./screenSaverService.js` (`ScreenSaverService`).

### Integration role
Acts as the composition/bootstrap layer: binds the interface implementation (`ScreenSaverService`) to bus registration/lifecycle mechanics (`DBusService`).

### Risks
- Startup failures in `runAsync()` are not handled here; error handling likely delegated to `DBusService`.
- Hard-coded bus name means compatibility depends on consumers expecting exactly `org.gnome.ScreenSaver`.

### Study notes
- To understand lifecycle, inspect `DBusService.runAsync()` and how it acquires/name-owns the bus.
- Cross-check whether `main()` is invoked by GNOME Shell service launcher or another wrapper script.

---

## `sources/desktop/gnome-shell/js/dbusServices/screensaver/screenSaverService.js`

### Purpose
Implements the `org.gnome.ScreenSaver` D-Bus API by forwarding calls/signals to GNOME Shell’s internal screen shield service (`org.gnome.Shell.ScreenShield`), effectively acting as a compatibility/proxy layer.

### Important symbols / configuration
- `ScreenSaverIface = loadInterfaceXML('org.gnome.ScreenSaver')`:
  - Loads interface definition (method/signal contract) from XML.
- `ScreenSaverProxy = Gio.DBusProxy.makeProxyWrapper(ScreenSaverIface)`:
  - Generates proxy class from same interface contract.
- `class ScreenSaverService extends ServiceImplementation`:
  - `super(ScreenSaverIface, '/org/gnome/ScreenSaver')` exports object path.
- Internal proxy target:
  - Bus: `Gio.DBus.session`
  - Name: `'org.gnome.Shell.ScreenShield'`
  - Path: `'/org/gnome/ScreenSaver'`
- Signal forwarding:
  - `ActiveChanged` re-emitted with `GLib.Variant('(b)', params)`.
  - `WakeUpScreen` re-emitted with `null`.
- Async method forwarders:
  - `LockAsync`, `GetActiveAsync`, `SetActiveAsync`, `GetActiveTimeAsync`.
  - Return values wrapped as D-Bus variants: `(b)` for bool, `(u)` for unsigned int.
- `_autoShutdown = false` set in constructor (behavior depends on base class implementation).

### Dependencies
- GI modules: `Gio`, `GLib`.
- Local base class: `ServiceImplementation` from `./dbusService.js`.
- Interface loader: `loadInterfaceXML` from `./misc/dbusUtils.js`.
- Runtime dependency on another D-Bus service: `org.gnome.Shell.ScreenShield`.

### Integration role
Bridges external clients using legacy/standard `org.gnome.ScreenSaver` API to GNOME Shell’s actual screen shield backend, preserving expected methods/signals and translating responses/errors through invocation handlers.

### Risks
- Proxy init errors are only logged (`log(error.message)`); service may remain up but partially non-functional.
- Correctness depends on interface parity between loaded XML and backend `ScreenShield` behavior.
- Variant packing for `ActiveChanged` assumes `params` shape is directly suitable for `(b)`; mismatches would surface at runtime.
- If backend service is unavailable/crashes, forwarded calls fail and rely on `_handleError` behavior in base class.

### Study notes
- Verify `ServiceImplementation._handleError()` mapping to D-Bus error names/codes.
- Inspect `misc/dbusUtils.js` to confirm interface XML source and versioning.
- Confirm whether `_autoShutdown` affects process lifetime when no clients are connected.

