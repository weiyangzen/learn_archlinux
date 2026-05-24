## `usb.ids` (chunk `0-262144` of `sources/base-system/systemd/hwdb.d/usb.ids`)

### Purpose
This is a canonical USB ID lookup table: it maps numeric USB Vendor IDs (VID) and Product IDs (PID) to human-readable names.  
Header metadata shows upstream source (`linux-usb.org`) and snapshot version/date (`2025.12.13`).

### Important symbols / configuration
- File format is strict and positional:
  - `vendor_id  vendor_name` (no leading tab)
  - `\tproduct_id  product_name` (one tab)
  - `\t\tinterface_id  interface_name` (two tabs)
- IDs are 4-digit hex values (e.g., `03f0` for HP, `046d` for Logitech, `05ac` for Apple).
- Comments specify maintenance workflow and “keep sorted” rule.
- This chunk includes the early vendor range (roughly `0001` through `0639`) and many dense vendor blocks.

### Dependencies
- Depends on USB descriptors exposed by kernel/udev (`VID:PID` tuples).
- Consumed by tooling/components that resolve IDs to names (e.g., usb ID parsers, distro/device databases, and likely systemd hwdb build flows in this repo path context).

### Integration role
- Acts as a data source for device-name enrichment in logs, diagnostics, and user-facing hardware listings.
- Supports disambiguation of multi-mode devices (same hardware, different IDs for storage/MTP/debug/DFU/bootloader modes).

### Risks / quality concerns
- Manual curation risks: typos, inconsistent naming/casing, stale or obsolete product names.
- Mode-specific IDs can be confusing if downstream logic assumes one stable PID per device.
- Large, append-heavy table increases merge conflict probability and sort/order mistakes.
- Presence of entries like counterfeit labels indicates trust should remain on numeric IDs, not display strings.

### Study notes
- Treat this as authoritative mapping data, not behavior logic.
- When analyzing later chunks, track:
  - whether sort/indent discipline remains intact,
  - repeated vendor ecosystems (e.g., printer/scanner/camera families),
  - duplicated semantic names across multiple PIDs (normal for firmware/debug/storage modes).
