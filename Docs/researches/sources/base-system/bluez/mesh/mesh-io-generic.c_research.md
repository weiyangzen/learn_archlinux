# Research: sources/base-system/bluez/mesh/mesh-io-generic.c

## Purpose
Raw HCI user-channel backend for mesh IO: receives LE advertising data, schedules TX bursts, manages scan mode, and handles TX cancellation.

## Important symbols/config
- Private state: `mesh_io_private` with HCI handle, tx queue/timeout, active scan flag.
- RX path: LE meta event -> adv report parse -> per-filter callback dispatch.
- HCI setup: reset, command/event masks, random address, scan parameters.
- TX scheduling:
- Queue `tx_pkt` with timing metadata.
- `tx_worker` computes random/min-max delays and poll-response deadlines.
- `tx_to` drives repeated sends, resend counts, and shutdown cancellation.
- Registration path toggles active/passive scanning based on filter AD types.

## Dependencies
- Shared HCI/MGMT utility headers and ELL queues/timeouts.
- Mesh IO contracts from `mesh-io-api.h`.

## Integration role
Default low-level radio path when running `--io generic` (or fallback paths choosing generic behavior).

## Risks
- Timing-sensitive behavior: incorrect delay math affects Friend/Poll responses.
- Queue mutation during cancellation/supersession needs careful ordering to avoid stale pointers.

## Study notes
Understand `send_pkt` + `tx_to` interaction to debug duplicate/missed advertisements.
