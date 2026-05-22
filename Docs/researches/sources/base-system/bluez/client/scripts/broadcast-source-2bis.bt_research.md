# Research: sources/base-system/bluez/client/scripts/broadcast-source-2bis.bt

## Purpose
Creates a broadcast source with two BIS stream configurations under the same preset, then acquires both resulting transport fds.

## Important symbols/config
- `endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06`
- Two invocations of `endpoint.config /org/bluez/hci0/pac_bcast0 /local/endpoint/ep0 16_2_1`
- Interactive selections include stream identifiers (`1` then `2`) and codec metadata bytes `0x03 0x02 0x04 0x00`.
- `transport.acquire /org/bluez/hci0/pac_bcast0/fd0 /org/bluez/hci0/pac_bcast0/fd1`

## Dependencies
- BlueZ broadcast source endpoint support.
- Valid local endpoint path `/local/endpoint/ep0` and PAC object path.
- Runtime prompt contract matching scripted answers.

## Integration role
Demonstrates multi-BIS broadcast setup and dual transport acquisition, useful for multichannel/bis fan-out validation.

## Risks
- Hard-coded object paths (`/org/bluez/hci0/...`) may differ by adapter index/runtime.
- Interactive answer desynchronization can configure wrong BIS.

## Study notes
Among source scripts, this is the explicit multi-BIS variant and is valuable for stressing transport creation semantics.
