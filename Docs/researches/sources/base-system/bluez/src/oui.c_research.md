# Research: `sources/base-system/bluez/src/oui.c`

## Purpose
Provides vendor/company lookup from Bluetooth address OUI using udev hwdb when available.

## Important Symbols
- `batocomp(const bdaddr_t *ba)`:
  - Builds modalias `OUI:XXYYZZ` from address prefix.
  - Reads `ID_OUI_FROM_DATABASE` from `udev_hwdb`.
  - Returns allocated company string or `NULL`.
- Non-udev build fallback returns `NULL` unconditionally.

## Dependencies
- Conditional `HAVE_UDEV`, `libudev` API.
- BlueZ `bdaddr_t` type.

## Integration Role
Optional metadata enrichment path for device/vendor presentation.

## Risks
- Runtime dependency on hwdb content and libudev availability.
- Caller must free returned string.

## Study Notes
Feature degrades gracefully when udev support is absent.
