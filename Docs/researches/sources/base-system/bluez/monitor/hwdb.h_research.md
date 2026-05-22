# Research: sources/base-system/bluez/monitor/hwdb.h

## Purpose
Exposes hardware-database lookup helpers for monitor modules.

## Important Symbols / Config
- `bool hwdb_get_vendor_model(const char *modalias, char **vendor, char **model);`
- `bool hwdb_get_company(const uint8_t *bdaddr, char **company);`

## Dependencies
- `<stdint.h>`, `<stdbool.h>`.

## Integration Role
- API boundary for optional metadata enrichment based on modalias/OUI.

## Risks
- Caller must handle allocation/free lifecycle for returned strings.

## Study Notes
- Behavior depends on build-time `HAVE_UDEV` flag in implementation.
