## `sources/base-system/hwdata/usb.ids` (chunk `2aeded02ea94-00002-of-00003`)

### Purpose
This chunk is a large middle segment of the USB ID database, mapping numeric USB Vendor IDs (VIDs) and Product IDs (PIDs) to human-readable device names.

### Important symbols / structure
- Vendor lines: `hhhh  Vendor Name` (4-hex VID at column 0).
- Product lines: `\thhhh  Product Name` (tab-indented 4-hex PID under current vendor).
- Rich annotations appear inline: chipset hints, mode labels, firmware/debug/recovery states, and protocol hints (e.g., `RNDIS`, `MTP`, `DFU`, `CCID`, `UVC`).
- This chunk spans many major vendors and classes (network adapters, webcams, storage bridges, smartcard/fingerprint devices, phones/modems, dev/debug tools).
- The chunk ends mid-entry (`14cd ...`), confirming it is a partial view.

### Dependencies
- Parsed by tooling that expects strict `usb.ids` indentation/hex layout.
- Consumed by USB-identification utilities (e.g., `lsusb`-style lookup paths) and any scripts/packages that convert VID:PID to names.

### Integration role
- Acts as reference data, not executable logic.
- Enables readable hardware reporting and driver/debug workflows by turning raw VID:PID pairs into recognizable device identities.
- In this repo path, it appears to be bundled source data for base-system `hwdata`.

### Risks
- Data staleness: device IDs and names evolve quickly.
- Format fragility: tabs/spacing/casing/typos can break parsers or degrade match quality.
- Ambiguity/noise: repeated generic labels (`Mass Storage Device`, `Composite Device`) reduce specificity.
- Incomplete chunk boundary: last entry is truncated, so no conclusions should be made about end-of-file consistency from this segment alone.

### Study notes
- Treat as append-only canonical mapping data; preserve exact whitespace on edits.
- When reviewing changes, validate:
  - vendor/product hierarchy stays intact,
  - hex IDs remain 4-digit lowercase/consistent,
  - no accidental dedent/retab issues,
  - chunk boundary entries are checked against adjacent chunks before making assertions.
