# Research: sources/base-system/bluez/client/scripts/broadcast-source.bt

## Purpose
Canonical single-BIS broadcast source setup: register endpoint, configure preset, then acquire transport.

## Important symbols/config
- `endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06`
- `endpoint.config /org/bluez/hci0/pac_bcast0 /local/endpoint/ep0 16_2_1`
- Interactive sequence includes stream selection and metadata bytes `0x03 0x02 0x04 0x00`
- `transport.acquire /org/bluez/hci0/pac_bcast0/fd0`

## Dependencies
- BlueZ LE Audio broadcast source primitives.
- Matching local endpoint + PAC object paths.

## Integration role
Reference baseline for broadcast source provisioning, used as simpler alternative to `broadcast-source-2bis.bt` and `broadcast-source-pbp.bt`.

## Risks
- Relies on interactive prompts with fixed responses.
- No explicit confirmation of broadcasting/active state.

## Study notes
Best starting point for understanding source-side command order in this script collection.
