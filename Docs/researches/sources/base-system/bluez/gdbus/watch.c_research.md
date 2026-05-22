# Research: `sources/base-system/bluez/gdbus/watch.c`

## Purpose
Implements a generalized watch/filter layer for D-Bus service-owner changes, arbitrary signals, and property-changed notifications with callback lifecycle management.

## Important Symbols and Configuration
- Global state:
  - `listeners` (`GSList` of `filter_data`), monotonic `listener_id`.
- Core structs:
  - `filter_data`: match criteria, callbacks, connection, lock/processed lists, optional name watch.
  - `filter_callback`: connect/disconnect/signal callbacks + destroy hook.
  - `service_data`: pending `GetNameOwner` call state.
- Filter routing:
  - Connection-level `message_filter` fans out to per-listener handlers.
  - Handler modes: `service_filter` for `NameOwnerChanged`, `signal_filter` for generic signal matching.
- Public API:
  - `g_dbus_add_service_watch`, `g_dbus_add_disconnect_watch`, `g_dbus_add_signal_watch`, `g_dbus_add_properties_watch`, `g_dbus_remove_watch`, `g_dbus_remove_all_watches`.

## Dependencies
- GLib list/memory helpers and idle source scheduling.
- libdbus filter API + bus match rule API.
- Consumed by `mainloop.c` (disconnect watch), `client.c` (service/object-manager/property watches), and other service code.

## Integration Role
This file centralizes dynamic D-Bus signal subscription and callback fan-out, allowing upper layers to avoid direct match-rule management.

## Risks
- Global listener list is process-wide and not synchronized; concurrent multithread use is unsafe.
- Complex callback mutation handling (`lock`, `processed`) is correctness-sensitive and can regress on refactoring.
- Name cache ownership handling (`name` vs unique `owner`) can produce edge cases during rapid owner churn.

## Study Notes
- `filter_data_get()` is the canonical constructor/path for deduplicated match registrations.
- Message path checks include optional `arg0` filtering, leveraged for PropertiesChanged interface matching.
