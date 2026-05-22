# Research: sources/base-system/bluez/tools/hwdb.c

## Purpose
Generates systemd hardware database style entries mapping Bluetooth company IDs (and a tiny product override table) to human-readable vendor/product names.

## Important symbols and config
- `product_table[]` contains explicit product-name exceptions keyed by `(vendor, product)`.
- Main loop iterates `id` and resolves names via `bt_compidtostr(id)` until sentinel names (`internal use` / `not assigned`) stop or skip output.
- Output format:
  - `bluetooth:v%04X*` + `ID_VENDOR_FROM_DATABASE=...`
  - optional `bluetooth:v%04Xp%04X*` + `ID_PRODUCT_FROM_DATABASE=...`

## Dependencies
- BlueZ company-ID string mapping in `bt_compidtostr`.
- Standard stdout text emission only.

## Integration role
- Data export utility feeding device metadata databases (systemd hwdb use case).
- Keeps vendor text mapping aligned with BlueZ assigned-number data.

## Risks and edge cases
- Termination depends on specific returned strings from `bt_compidtostr`; behavior assumes stable sentinel semantics.
- Product overrides are sparse and static.
- Source comment references historical Assigned Numbers URL; data freshness depends on linked BlueZ tables, not this file.

## Study notes
- Simple generator; most value comes from underlying BlueZ ID database rather than local logic.
- Good reference when tracing where `ID_VENDOR_FROM_DATABASE` lines originate.
