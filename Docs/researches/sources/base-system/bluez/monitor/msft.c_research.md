# Research: `sources/base-system/bluez/monitor/msft.c`

## Purpose
Vendor-specific decoder for Microsoft HCI extensions: parses MSFT vendor commands, responses, and events, and registers mapping tables consumed by generic vendor decode infrastructure.

## Important symbols/config
- Command/response/event handlers:
  - `msft_cmd(...)`, `msft_rsp(...)`, `msft_evt(...)`.
- Registration exports:
  - `msft_vendor_ocf()` returns a `vendor_ocf` descriptor.
  - `msft_vendor_evt()` returns a `vendor_evt` descriptor.
  - `msft_event_code_valid(uint8_t code)` validates event subtype.
- Decode tables:
  - `cmd_table[]` for subcommands 0x00..0x06.
  - `evt_table[]` for subevents (RSSI, monitor device).
- Side effect:
  - `read_supported_features_rsp()` captures event prefix via `packet_set_msft_evt_prefix(...)`.

## Dependencies
- `msft.h` struct definitions/constants.
- `vendor.h` descriptor types.
- Bluetooth UUID helpers and shared display/packet utility functions.

## Integration role
Plugs into vendor opcode/event dispatch so monitor output can decode otherwise opaque MSFT-specific HCI vendor traffic.

## Risks
- Limited strict length validation in some parsers can trust upstream sizes too much for malformed traces.
- Unknown type branches often hexdump residual bytes; acceptable fallback but no deeper sanity checks.
- Feature/subevent coverage is partial by design.

## Study notes
- Color-coded output distinguishes recognized command/event handlers from unknown entries.
- Useful correlation point: event prefix handling links vendor events to monitor’s global parser state.

