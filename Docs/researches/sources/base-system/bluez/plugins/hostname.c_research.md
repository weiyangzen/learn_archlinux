# Research: `sources/base-system/bluez/plugins/hostname.c`

## Purpose
Synchronizes Bluetooth adapter local name and class-of-device with host identity data, primarily from `org.freedesktop.hostname1`, with kernel/DMI fallbacks.

## Important symbols/config
- Hostname caches: `pretty_hostname`, `static_hostname`, `transient_hostname`.
- Class state: `major_class`, `minor_class` with chassis mapping table (`desktop/server/laptop/handset/tablet`).
- `get_hostname()`: precedence logic: non-empty `PrettyHostname` -> `StaticHostname` -> `transient_hostname`.
- `property_changed()`: watches D-Bus properties `PrettyHostname`, `StaticHostname`, `Chassis`.
- `read_dmi_fallback()`: maps `/sys/class/dmi/id/chassis_type` to Bluetooth class defaults.
- `read_transient_hostname()`: `uname()`-based fallback.

## Dependencies
- BlueZ adapter APIs (`btd_adapter_set_name`, `btd_adapter_set_class`, iterator helpers).
- `gdbus` client/proxy (`GDBusClient`, `GDBusProxy`) for `org.freedesktop.hostname1`.
- GLib I/O watch on `/proc/sys/kernel/hostname`.
- POSIX `uname`, `open`, and file-content helpers.

## Integration role
- Registers adapter driver `hostname_driver` (probe sets name/class on each adapter).
- At plugin init:
  - initializes fallback class/hostname,
  - creates `hostname1` D-Bus client+proxy,
  - installs property watch to reactively update adapters,
  - optionally watches kernel hostname file for transient changes.
- For non-default adapters, appends `#<index+1>` suffix to avoid duplicate names.

## Risks
- `hostname_cb()` (transient hostname change path) calls `update_class` rather than `update_name`; this may miss expected name refresh on transient changes.
- Depends on `org.freedesktop.hostname1` availability; behavior degrades to fallback-only on minimal systems.
- Chassis-to-class mapping is intentionally partial; unknown chassis values keep previous/default class.

## Study notes
- Empty `PrettyHostname` is treated specially to permit fallback to static/transient names.
- Adapter class updates are skipped while major class stays `miscellaneous` (0x00).
- Error handling at init keeps plugin alive where possible, but client/proxy creation failure returns `-EIO`.
