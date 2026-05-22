# Research: sources/base-system/bluez/profiles/iap/main.c

## Purpose
`main.c` is a small BlueZ profile helper daemon that registers an `org.bluez.Profile1` endpoint for an iAP-like RFCOMM service on the system D-Bus. It exposes `/org/bluez/iap`, registers profile metadata through `org.bluez.ProfileManager1.RegisterProfile`, accepts one active incoming profile connection FD, and keeps a GLib main loop alive until SIGINT/SIGTERM.

## Important Symbols And Configuration
- `IAP_PATH` (`/org/bluez/iap`): exported object path implementing `org.bluez.Profile1`.
- `IAP_UUID` (`00000000-deca-fade-deca-deafdecacafe`): custom profile UUID used for registration.
- `IAP_RECORD`: SDP XML template. Injects UUID and RFCOMM channel (`0x%02x`), with service name `Wireless iAP`.
- Global runtime state:
- `main_loop`: process event loop.
- `iap_source`: GLib source ID for the active data FD watcher; used to enforce single active link.
- D-Bus method handlers (`methods[]`):
- `Release` -> `release_profile()`
- `NewConnection(device, fd, opts)` -> `new_connection()`
- `RequestDisconnection(device)` -> `request_disconnection()`
- `Cancel` -> `cancel_request()`
- Profile registration builder:
- `register_profile_setup()` sets options dictionary:
- `Role = "server"`
- `Channel = 23`
- `ServiceRecord = g_strdup_printf(IAP_RECORD, IAP_UUID, channel)`
- Bus lifecycle hooks:
- `connect_handler()` registers interface then calls `RegisterProfile`.
- `disconnect_handler()` unregisters exported interface.
- Signal shutdown path:
- `setup_signalfd()` blocks SIGINT/SIGTERM, creates `signalfd`, watches with `signal_handler()`.

## Dependencies
- System/posix: `unistd.h`, `signal.h`, `sys/signalfd.h`, `read`, `close`, `sigprocmask`, `signalfd`.
- GLib: `GMainLoop`, `GIOChannel`, `GOptionContext`, `GSource` watch APIs.
- BlueZ internal D-Bus helpers: `gdbus/gdbus.h` (`GDBusClient`, `GDBusProxy`, interface registration, async method call wrappers).
- D-Bus C types/macros via BlueZ wrappers (`DBusConnection`, `DBusMessage`, `DBusMessageIter`).

## Integration Role In Repository
- Lives under `bluez/profiles/iap`, functioning as a profile-side executable/sample for BlueZ profile manager interaction.
- Integrates with system bus service `org.bluez` at root `/org/bluez` and depends on `org.bluez.ProfileManager1` availability.
- Demonstrates the Profile1 handshake and FD delivery path rather than implementing higher-level iAP protocol framing.

## Behavioral Notes
- `iap_handler()` currently reads and discards up to 512-byte chunks; no parsing or forwarding logic is present.
- Only one active RFCOMM FD watcher is kept (`iap_source` singleton). Additional incoming `NewConnection` FDs are immediately closed.
- On disconnect/cancel/release, watcher is removed; close-on-unref on the channel handles FD lifetime when source is removed.
- `--version` uses compile-time `VERSION` macro and exits before bus setup.

## Risks And Gaps
- No validation of `dbus_message_get_args()` return value in `new_connection()`; malformed method payloads could lead to undefined/garbage use.
- `remove_source(const char *path)` ignores `path`, suggesting either dead argument or unfinished per-path logic.
- Hard-coded channel `23` and static SDP record may conflict with deployment expectations if channel assignment differs.
- `register_profile_reply()` prints error but does not terminate/retry; daemon can continue running without a registered profile.
- Data plane is effectively stubbed (read-and-drop), so this is not a full iAP implementation.

## Study Notes
- Useful file for understanding BlueZ `Profile1` server-side registration flow with GLib main loop + signalfd handling.
- Good candidate for extension points:
- robust argument/error handling in D-Bus handlers,
- replacing `iap_handler()` with protocol framing/state machine,
- tracking connection state by device path rather than a single global source ID.
