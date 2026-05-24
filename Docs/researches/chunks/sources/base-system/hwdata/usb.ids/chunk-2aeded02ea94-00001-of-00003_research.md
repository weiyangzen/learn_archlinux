## `sources/base-system/hwdata/usb.ids` (Chunk `00001/00003`, bytes `0-262144`)

### Purpose
This file is a static USB vendor/product ID database used to map numeric USB IDs to human-readable names.  
This chunk includes the file header and early-to-mid vendor ranges (starting at `0001`, through `0639` in this partial view), with very large blocks for vendors like HP (`03f0`), Logitech (`046d`), Canon (`04a9`), Brother (`04f9`), Apple (`05ac`), etc.

### Important symbols / format rules
- Header metadata:
  - Maintainer/contact and submission instructions.
  - `Version: 2025.12.13`
  - `Date: 2025-12-13 20:34:01`
- Declared syntax:
  - `vendor_id<space><vendor_name>`
  - `\tdevice_id<space><device_name>`
  - `\t\tinterface_id<space><interface_name>`
- Structural assumptions:
  - 4-hex-digit IDs.
  - Hierarchy is indentation-sensitive (tabs matter).
  - Sorted ordering is expected (“Please keep sorted”).

### Dependencies / consumers
- This is data, not executable code.
- Typical downstream consumers are USB identification tools and hardware databases (e.g., `usbutils/lsusb`, distro hwdata packaging paths like `/usr/share/hwdata/usb.ids`, and scripts that parse USB VID:PID mappings).

### Integration role
- Acts as canonical lookup content in the repo’s `hwdata` source set.
- Enables diagnostics and UI/log readability by resolving raw VID:PID values.
- Supports many ecosystem use cases (driver triage, hardware inventory, reverse engineering, support tooling).

### Risks / quality concerns
- **Staleness risk**: IDs evolve quickly; old entries can mislabel modern devices.
- **Data hygiene risk**: inconsistent naming, casing, placeholders (`Unknown`), duplicates/rebrands, and occasional comments like `# typo?`.
- **Parsing fragility**: tab-based hierarchy can break parsers if formatting drifts.
- **Ambiguity**: same silicon reused by many OEMs; labels may be vendor-branded rather than chipset-accurate.
- **Partial-view caution**: this chunk is only one-third of the file; conclusions about coverage/completeness must remain tentative.

### Study notes
- Treat this file as an authoritative-but-community-curated mapping table, not a strict hardware truth source.
- For tooling work, validate parser behavior on:
  - comments,
  - very large vendor blocks,
  - repeated/rebranded product names,
  - mixed specificity (exact model vs generic “Printing Support”).
- Useful anchor fields for audits: `Version`, `Date`, and indentation integrity.
