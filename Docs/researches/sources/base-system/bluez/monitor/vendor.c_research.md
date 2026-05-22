# Research: `sources/base-system/bluez/monitor/vendor.c`

## Purpose
Default vendor-event fallback handler for monitor: currently outputs raw hexdump for vendor-specific events.

## Important symbols/config
- `vendor_event(uint16_t manufacturer, const void *data, uint8_t size)`:
  - ignores manufacturer-specific semantics and calls `packet_hexdump`.

## Dependencies
- `packet.h` for hexdump utility.
- `vendor.h` for interface declaration compatibility.

## Integration role
Serves as generic fallback when manufacturer-specific decoder is unavailable or not selected.

## Risks
- No semantic decode means reduced troubleshooting value for unsupported vendors.

## Study notes
- Extension point: add manufacturer-based dispatch here (or in surrounding vendor framework) to specialized decoders.

