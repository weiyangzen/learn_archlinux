## `sources/base-system/hwdata/usb.ids` (Chunk `00003/00003`)

### Purpose
This tail chunk finishes the USB ID database: primarily vendor/product ID mappings (`VID`/`PID`), then several canonical USB/HID lookup tables used to decode descriptor values into human-readable names.

### Important symbols / configuration format
- `hhhh  Vendor Name` = 16-bit USB Vendor ID (`VID`) in hex.
- `\thhhh  Product Name` = product/device ID (`PID`) under the last vendor.
- `# ...` = comments/notes (includes warnings like “wrong ID”, shared IDs, etc.).
- Structured tables near the end:
  - `C` = USB class/subclass/protocol names.
  - `AT` = Audio terminal types.
  - `HID` = HID descriptor type names.
  - `R` = HID report item tags.
  - `BIAS`, `PHY` = physical descriptor metadata.
  - `HUT` = HID Usage Tables (pages + usages).
  - `L` = language IDs and dialects.
  - `HCC` = HID country code map.
  - `VT` = Video class terminal types.

### Dependencies / consumers
- Consumed by user-space USB tooling (notably `usbutils`/`lsusb`) and distro hardware data packages.
- Parsed as plain text by scripts/tools expecting indentation-sensitive hierarchy.
- Implicitly tied to USB-IF/HID/USB class specifications for semantic correctness.

### Integration role
- Provides the “name resolution” layer for raw numeric USB metadata across the system.
- Final section (class/HID/language tables) is critical for descriptor interpretation, not just vendor/product branding.
- Supports diagnostics, hardware inventory, udev/debug workflows, and support triage.

### Risks
- Staleness: long-tail devices quickly age; missing new IDs reduces identification quality.
- Data quality drift: typos, duplicates, vendor/product swaps (“wrong ID” entries), inconsistent naming.
- Parser fragility: whitespace/indentation-dependent structure can break naive parsers.
- Ambiguity: some IDs are intentionally shared/test/prototype IDs, so mappings may be non-unique.

### Study notes
- This chunk is the densest “taxonomy” part of the file: it transitions from enumerating devices to defining decoding vocabularies.
- The `HUT` block is especially valuable when reverse-engineering HID reports.
- Presence of many bootloader/DFU entries highlights practical mode-switch behavior (same hardware, multiple USB identities).
