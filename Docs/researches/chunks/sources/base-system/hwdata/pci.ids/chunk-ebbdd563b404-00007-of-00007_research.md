## `sources/base-system/hwdata/pci.ids` (CHUNK `...00007-of-00007`)

### Purpose
This tail chunk is the end of the PCI ID database used to translate raw PCI numeric IDs into human-readable vendor/device names.  
It also includes the beginning of the canonical **PCI class/subclass/prog-if taxonomy** (`C xx` entries), which maps class codes to functional categories (storage, network, bridge, USB, etc.).

### Important Symbols / Format Rules
- `vvvv  Vendor Name`: top-level PCI vendor ID (hex).
- `\tdddd  Device Name`: device ID under a vendor.
- `\t\tssss dddd  Subsystem Name`: subsystem vendor/device override names.
- `# ...`: comments, including notes like “Wrong ID”, “formerly”, “nee”.
- `C cc  Class Name`: PCI class code section.
- `\tss  Subclass Name`: subclass under class.
- `\t\tpp  Prog-if Name`: programming interface under subclass.
- Indentation is semantic (tab-based hierarchy), not cosmetic.

### Notable Content in This Chunk
- Dense late-file vendor mappings for storage/RAID/HBA, NVMe, capture/video, telecom, and niche industrial cards.
- Explicit “wrong/temporary/illegal” markers:
  - `fffe` temporary VMware ID note,
  - `ffff  Illegal Vendor ID`,
  - multiple “Wrong ID” vendor comments.
- Transition from vendor/device list into class-code registry:
  - starts at `C 00 Unclassified device`,
  - continues through many core classes (`C 01` mass storage, `C 02` network, ... up to `C ff` unassigned).

### Dependencies
- Consumed by PCI enumeration tools/libraries (e.g., pciutils-style consumers) to render names from numeric IDs/class codes.
- Depends on strict text parsing of the hierarchy and hex fields.
- Kept in sync with upstream PCI ID maintenance ecosystems; comments indicate community-curated provenance.

### Integration Role
Within `hwdata`, this file is a foundational lookup table for system introspection:
- Enables readable `lspci`/hardware inventory output.
- Supports diagnostics, hardware compatibility checks, and installer/runtime hardware reporting.
- Class-code section complements vendor/device lookup when IDs are unknown but class codes are present.

### Risks
- Staleness risk: new hardware appears rapidly; unknown IDs degrade to numeric-only output.
- Formatting fragility: replacing tabs/spaces or malformed indentation can break hierarchy parsing.
- Data quality variance: presence of “wrong ID” and historical aliases requires cautious interpretation.
- Duplicate/overlapping naming across vendors/subsystems can cause ambiguous expectations in downstream tooling.

### Study Notes
- Treat `pci.ids` as a **data DSL**, not plain prose.
- Learn three-level matching order: vendor/device first, then subsystem refinement, with class-code fallback.
- For parser work, test:
  - comments and blank lines,
  - mixed sections (vendor list then `C` class section),
  - unusual entries (`temporary`, `wrong`, `illegal`) without breaking parse state.
