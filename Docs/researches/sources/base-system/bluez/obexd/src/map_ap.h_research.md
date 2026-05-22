# Research: sources/base-system/bluez/obexd/src/map_ap.h

## Purpose
Defines Message Access Profile (MAP) application-parameter tag constants.

## Important symbols/config
- `enum map_ap_tag` values 0x01..0x19.
- Documents expected payload type per tag (`uint8_t`, `uint16_t`, `uint32_t`, `char *`).

## Dependencies
- MAP service/parser code that interprets OBEX APPARAM headers.

## Integration role
Shared protocol constant table to avoid hardcoded magic numbers in MAP-related plugins/services.

## Risks
- Header only encodes IDs/types informally via comments; no compile-time value-length validation.

## Study notes
- Useful reference for decoding APPARAM buffers obtained from `obex_get_apparam()`.
