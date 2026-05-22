# Research: `sources/base-system/bluez/src/oui.h`

## Purpose
Declares OUI-to-company lookup helper.

## Important Symbols
- `char *batocomp(const bdaddr_t *ba);`

## Dependencies
Requires `bdaddr_t` from Bluetooth headers in including units.

## Integration Role
Small API boundary for optional vendor-name lookup implementation in `oui.c`.

## Risks
Ownership semantics (returned heap string) are implicit from implementation, not stated in header.

## Study Notes
Single-function header; behavior details depend on `HAVE_UDEV` build flag.
