# Research: sources/base-system/bluez/obexd/client/bip-common.h

## Purpose
Public header for reusable BIP parsing/validation helpers and image-properties object processing used by BIP client code.

## Important symbols/config
- Forward declaration: `struct prop_object`.
- Exposed APIs:
  - `parse_pixel_range()`
  - `verify_encoding()`
  - `parse_transform()`
  - `parse_properties()`
  - `verify_properties()`
  - `append_properties()`

## Dependencies
- GLib (`gboolean`, `gchar`), BlueZ gdbus wrappers (`DBusMessageIter`).

## Integration role
Included by `bip.c`; defines the contract between XML parsing/validation (`bip-common.c`) and D-Bus method handlers.

## Risks
- Opaque `prop_object` limits misuse, but ownership/lifetime expectations are implicit in implementation (no free function exported).

## Study notes
- Header intentionally keeps surface small and BIP-specific to avoid coupling other client modules.
