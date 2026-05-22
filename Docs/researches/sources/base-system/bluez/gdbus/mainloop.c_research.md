# Research: `sources/base-system/bluez/gdbus/mainloop.c`

## Purpose
Bridges low-level libdbus watch/timeout/dispatch primitives into GLib mainloop sources, and provides connection setup helpers for shared/private buses.

## Important Symbols and Configuration
- Internal structs:
  - `timeout_handler` (GLib timeout source id + `DBusTimeout`).
  - `watch_info` (GLib IO source id + `DBusWatch` + connection ref).
  - `disconnect_data` (user disconnect callback payload).
- Main dispatch path:
  - `watch_func` -> `dbus_watch_handle` -> `queue_dispatch`.
  - `queue_dispatch` schedules `message_dispatch` idle handler when data remains.
- Bus setup functions:
  - `g_dbus_setup_bus`, `g_dbus_setup_private`, `g_dbus_request_name`.
- Disconnect handling:
  - `g_dbus_set_disconnect_function` installs Local `Disconnected` signal watch.

## Dependencies
- GLib event loop APIs (`g_io_add_watch`, `g_timeout_add`, `g_idle_add`).
- libdbus watch/timeout callback registration APIs.
- Watch subsystem via `g_dbus_add_signal_watch` from `watch.c`.

## Integration Role
This file is the runtime glue that makes libdbus non-blocking in BlueZ's GLib-driven process model. Other modules assume these hooks are active for asynchronous message processing.

## Risks
- Dispatch and disconnect behavior rely on callback ordering and ref/unref correctness; misuse can create stale callbacks or leaks.
- `remove_watch` behavior is intentionally tied to enabled-state assumptions from libdbus; any behavior change upstream could break cleanup expectations.

## Study Notes
- `setup_dbus_with_main_loop()` is the key integration seam.
- Private bus setup closes/unrefs on failure (`g_dbus_setup_private`), while shared bus path only unrefs; this is intentional.
