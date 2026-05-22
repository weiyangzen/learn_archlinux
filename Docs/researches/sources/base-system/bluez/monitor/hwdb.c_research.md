# Research: sources/base-system/bluez/monitor/hwdb.c

## Purpose
Optional hardware-database lookup helper for vendor/model/company string enrichment.

## Important Symbols / Config
- `hwdb_get_vendor_model(modalias, &vendor, &model)`.
- `hwdb_get_company(bdaddr, &company)` builds `OUI:%02X%02X%02X` modalias.
- Conditional compilation on `HAVE_UDEV`.

## Dependencies
- With udev: `libudev` (`udev_hwdb_*`, list entries).
- Without udev: stubs return `false`.

## Integration Role
- Supplies user-friendly names to monitor output layers that want database-backed identification.

## Risks
- Returned strings are `strdup`-allocated; caller ownership is required.
- If hwdb unavailable at build/runtime, enrichment silently disabled.

## Study Notes
- Functions return `true` even when specific fields remain `NULL` after lookup; callers should check pointers, not just boolean.
