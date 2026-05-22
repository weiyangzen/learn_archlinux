# Research: sources/base-system/bluez/profiles/input/sixaxis.h

## Purpose
Provides static identification data for PlayStation controller cable-pairing variants used by input server compatibility logic.

## Important Symbols
- `CablePairingType`: unsupported / sixaxis / ds4.
- `struct cable_pairing`: model metadata (`name`, source, `vid`, `pid`, version, type).
- `get_pairing(vid, pid, name)`: inline lookup against built-in table.
  - Supports VID/PID match, optional name suffix filtering.

## Dependencies
- Uses GLib helpers (`guint`, `G_N_ELEMENTS`, `g_str_has_suffix`).
- Queried by `server.c` for special handling of Sixaxis/DS4 devices.

## Integration Role
Encodes compatibility exceptions so unknown-yet-known-controller devices can still be accepted through a deferred SDP flow.

## Risks
- Static table requires updates for new controller variants; missing entries degrade interoperability.
- Name-suffix matching could be fragile with localized or slightly changed device names.

## Study Notes
- Pairing type output affects both authorization acceptance and security-level assumptions in server path.
