# Research: sources/base-system/bluez/client/scripts/broadcast-sink.bt

## Purpose
Registers a broadcast sink endpoint, selects transport automatically, acquires transport automatically, then enables advertising.

## Important symbols/config
- `endpoint.register 00001851-0000-1000-8000-00805f9b34fb 0x06`
- Interactive prompt answers: `y`, `a`, `3`, `4`
- `transport.select auto`
- `transport.acquire auto`
- `advertise on`

## Dependencies
- BlueZ endpoint/transport subsystems.
- Available compatible stream/transport candidates.

## Integration role
Provides a streamlined sink-side bring-up path where transport selection/acquire is delegated to automatic resolution.

## Risks
- `auto` behavior may pick unintended transport in multi-source environments.
- No explicit state checks after acquire.

## Study notes
This is a compact operational variant compared with `scan-delegator.bt`, trading explicit control for convenience.
