# Research: sources/base-system/bluez/src/bearer.c

## Purpose
Implements experimental bearer-specific D-Bus interfaces for BR/EDR and LE (`org.bluez.Bearer.BREDR1`, `org.bluez.Bearer.LE1`) with Connect/Disconnect methods and paired/bonded/connected state exposure.

## Important symbols/config
- Core type: `struct btd_bearer` with pending `connect` message and queued disconnect messages.
- Methods: async `Connect`/`Disconnect` with in-flight constraints.
- Disconnect behavior: profile-level disconnect loop + delayed link disconnect timer (`DISCONNECT_TIMER=2s`).
- Signals/properties: `Disconnected` signal with reason namespace; properties `Adapter`, `Paired`, `Bonded`, `Connected`.
- Public entry points: `btd_bearer_new/destroy/paired/bonded/connected/disconnected`.

## Dependencies
- Device/service/profile modules, adapter disconnect API, timeout/queue helpers, mgmt disconnect reason enums.

## Integration role
- Provides per-bearer control/status overlay on top of `Device1` semantics while preserving Device-level connect operation rules.

## Risks
- Mixed async message ownership (stored DBus messages in queue and single connect handle) can leak or double-reply if state transitions are mishandled.
- Delayed disconnect timer introduces race windows with reconnect attempts.

## Study notes
- Audit interactions with `device_is_disconnecting` and global `Device1.Disconnect()` precedence rules.
