# advertising.h research

## Purpose
Declares bt-shell advertising registration and all ad/srd mutator APIs.

## Important symbols and config
- Data lanes/constants:
  - `AD_TYPE_AD`, `AD_TYPE_SRD`, `AD_TYPE_COUNT`.
- Lifecycle:
  - `ad_register`, `ad_unregister`.
- Payload mutators:
  - UUIDs, solicit UUIDs, service data, manufacturer data, arbitrary data.
- Feature toggles/settings:
  - Tx power, name/local name, appearance/local appearance,
  - discoverable/discoverable timeout, secondary channel,
  - duration/timeout, interval, RSI.
- Broadcast helper: `ad_advertise_public_broadcast`.

## Dependencies
- Uses DBus and `GDBusProxy` types.

## Integration role
Primary API consumed by shell command definitions for ad configuration.

## Risks and caveats
- Header exposes many setters with raw pointers (`long int *`, `dbus_bool_t *`), making caller validation critical.

## Study notes
- API is intentionally command-like: null pointer often means "query current value".
