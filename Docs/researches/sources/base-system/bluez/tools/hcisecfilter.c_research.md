# Research: sources/base-system/bluez/tools/hcisecfilter.c

## Purpose
Utility that prints precomposed packet/event/command filter masks intended for a restricted "security-like" HCI command surface.

## Important symbols and config
- Builds and prints:
  - `type_mask` allowing `HCI_EVENT_PKT`.
  - `event_mask[2]` with selected event IDs (inquiry, connection lifecycle, command complete/status, RSSI inquiry results, ext inquiry, etc.).
  - `ocf_mask[4]` subsets for several OGF groups (`LINK_CTL`, `LINK_POLICY`, `HOST_CTL`, `INFO_PARAM`, `STATUS_PARAM`).
- Uses `hci_set_bit(...)` macros heavily for explicit whitelist composition.

## Dependencies
- BlueZ bit helpers and HCI constant space (`hci.h`, `hci_lib.h`).
- No live controller access; pure mask generation/printing.

## Integration role
- Documentation-by-code for allowed HCI primitives in constrained contexts.
- Can be copied into code/tests that need explicit HCI filter sets.

## Risks and edge cases
- Static snapshot of command/event choices; may not align with newer feature requirements.
- No runtime validation against controller capabilities.

## Study notes
- Read as a policy template, not an active enforcement component.
- Especially useful to trace OGF/OCF numbering and expected event dependencies.
