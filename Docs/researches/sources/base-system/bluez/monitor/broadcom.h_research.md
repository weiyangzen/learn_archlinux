# Research: sources/base-system/bluez/monitor/broadcom.h

## Purpose
Public declarations for Broadcom vendor decode integration.

## Important Symbols / Config
- Forward declarations: `struct vendor_ocf`, `struct vendor_evt`.
- APIs:
- `const struct vendor_ocf *broadcom_vendor_ocf(uint16_t ocf);`
- `const struct vendor_evt *broadcom_vendor_evt(uint8_t evt);`
- `void broadcom_lm_diag(const void *data, uint8_t size);`

## Dependencies
- Uses shared vendor descriptor model (`vendor.h` in implementation).

## Integration Role
- Consumed by generic vendor dispatch to resolve Broadcom command/event handlers.

## Risks
- Header relies on external struct definitions; mismatches in vendor descriptor schema can break ABI at compile-time.

## Study Notes
- Keeps interface narrow: lookup functions plus standalone LM diag parser.
