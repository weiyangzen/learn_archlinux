# Research: sources/base-system/bluez/monitor/broadcom.c

## Purpose
Vendor-specific decoder for Broadcom HCI commands/events and LM diagnostic traces in BlueZ monitor.

## Important Symbols / Config
- `vendor_ocf_table[]`: Broadcom OCF metadata, command parser callbacks, expected sizes.
- `vendor_evt_table[]`: event IDs (notably `0xb4` LM Diag) to parsers.
- Lookup APIs:
- `broadcom_vendor_ocf(uint16_t ocf)`
- `broadcom_vendor_evt(uint8_t evt)`
- Diagnostic decoder: `broadcom_lm_diag(const void *data, uint8_t size)`.
- Utility print helpers for SCO routing, PCM rate, sleep mode, UART clock, features, etc.

## Dependencies
- Core monitor helpers: `packet.h`, `display.h`, `src/shared/util.h`.
- Protocol decoders: `lmp.h`, `ll.h` for LM/LL payload interpretation.
- Vendor abstraction structs from `vendor.h`.

## Integration Role
- Plugged into generic vendor decode path for Broadcom controllers.
- Converts opaque vendor payloads to semantic fields, improving triage of firmware and transport issues.

## Risks
- Table-driven expected lengths may age as firmware evolves; unknown variants fall back to hexdump.
- Some fields are printed but not deeply interpreted (e.g., several RAM/feature blobs).
- LM diag parser assumes fixed payload size `63`; unexpected sizes are only dumped.

## Study Notes
- `print_features()` surfaces known bits and explicitly flags unknown bitmask residue.
- Event/command parsers are mostly small and composable, suitable for incremental extension.
