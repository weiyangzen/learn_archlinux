# Research: `sources/base-system/bluez/monitor/vendor.h`

## Purpose
Defines generic vendor decoding descriptor types for command/response/event mapping and declares vendor event fallback API.

## Important symbols/config
- `struct vendor_ocf`:
  - OCF ID, display name, cmd/rsp callbacks, expected sizes, fixed-size flags.
- `struct vendor_evt`:
  - event ID, display name, callback, expected size, fixed-size flag.
- `void vendor_event(uint16_t manufacturer, const void *data, uint8_t size);`

## Dependencies
- Uses `bool`, `uint8_t/uint16_t`, and `struct timeval`.

## Integration role
Shared contract used by vendor-specific modules (e.g., MSFT decoder) and generic packet-layer vendor dispatch.

## Risks
- Callback signatures are low-level and rely on strict data-size validation by caller.

## Study notes
- Useful as a template for adding new vendor decoders: define `vendor_ocf`/`vendor_evt` entries and expose accessor functions like `msft_vendor_*`.

