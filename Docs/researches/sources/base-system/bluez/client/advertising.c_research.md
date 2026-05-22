# advertising.c research

## Purpose
Provides bt-shell LE advertising object management, exposing `org.bluez.LEAdvertisement1` and runtime mutators for service UUIDs, solicit UUIDs, service/manufacturer/data payloads, discoverability, interval, local name/appearance, and broadcast-specific helpers.

## Important symbols and config
- Object path/interface: `AD_PATH` (`/org/bluez/advertising`), `AD_IFACE`.
- Global mutable state struct `ad` stores all advertisement and scan-response fields.
- Dual payload lanes via constants:
  - `AD_TYPE_AD` (primary advertising)
  - `AD_TYPE_SRD` (scan response data)
- DBus object implements `Release` method and extensive property table (`ad_props`).
- Registration path:
  - Register local iface with `g_dbus_register_interface`
  - Call manager `RegisterAdvertisement`/`UnregisterAdvertisement`
- Broadcast extension:
  - Public broadcast UUID `0x1856`
  - SQ/HQ flags and public broadcast name handling via AD type `0x30`.

## Dependencies
- Bluetooth UUID helpers (`bluetooth/uuid.h`, `bt_uuidstr_to_str`, `bt_uuid_strcmp`).
- `gdbus/gdbus.h`, `src/shared/util.h`, `src/shared/shell.h`.
- GLib string/vector utilities.

## Integration role
Central ad-state backend for shell advertising commands. Each mutator updates local state then emits DBus property change signals so BlueZ picks up configuration changes.

## Risks and caveats
- Several setters accept `long int` then assign into smaller unsigned fields without strict bounds checks.
- Internal state is global/static and not synchronized for concurrent command execution.
- Memory ownership is mixed (`free`, `g_free`, `strdup`, `g_strdup`), requiring careful maintenance.
- `ad.type` broadcast behavior toggles discoverability defaults, which can surprise command flows if type changes late.

## Study notes
- `Includes` property is synthesized from booleans (`tx-power`, `local-name`, `appearance`, `rsi`).
- Local name logic branches for public broadcast mode: normal `LocalName` vs broadcast-name encoded in `Data`.
- Good reference for emitting DBus property updates from shell mutators.
