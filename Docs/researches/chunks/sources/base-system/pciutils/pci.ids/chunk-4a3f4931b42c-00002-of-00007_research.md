## Chunk Notes — `sources/base-system/pciutils/pci.ids` (bytes 262144–524288)

### Purpose
This chunk is part of the PCI ID database used by `pciutils` (notably `lspci`) to map numeric PCI vendor/device/subsystem IDs to human-readable names.

### Important Symbols / Configuration Patterns
- Hierarchical text format:
- `VVVV  Vendor Name` (no indent)
- `\tDDDD  Device Name` (1-tab indent)
- `\t\tSSSS ssss  Subsystem Name` (2-tab indent: subvendor + subdevice)
- `# ...` comment lines document quirks, corrections, and provenance.
- This chunk spans many vendor blocks, including major ones:
- `106b` Apple (legacy PowerPC bridges through Apple Silicon root ports/NVMe/T2 entries)
- `1077` QLogic (FC/iSCSI/FCoE/FastLinQ families)
- `1093` National Instruments (very large PXI/PCIe catalog)
- `10b5` PLX/Broadcom PCIe bridges/switches
- `10de` NVIDIA (very large historical-to-modern GPU/chipset catalog, including datacenter SKUs)
- `10df` Emulex (Fibre Channel families)
- `10ec` Realtek (Ethernet/Wi-Fi/card reader/NVMe controller entries)
- `1106` VIA chipset and integrated function matrix

### Dependencies
- Consumed by `pciutils` tooling/parser; correct indentation and hex formatting are critical.
- Operationally tied to kernel driver/device matching workflows because users rely on names from this DB for troubleshooting.

### Integration Role
- Acts as a shared lookup layer between raw PCI enumeration and user-facing diagnostics.
- Supports broad hardware generations (legacy ISA bridges, early GPUs, modern AI/datacenter accelerators) in one canonical text source.

### Risks / Data Quality Concerns
- Boundary truncation in this chunk confirms partial view risk:
- Starts mid-token (`roller`)
- Ends mid-word (`Switc`)
- Contains known in-band caveats and potential inconsistencies:
- Explicit “wrong ID” notes, vendor misassignments, typos (`Apatter`, `Etherent`, etc.), and legacy aliases.
- Large vendor sections (especially `10de`) are high churn and easy to desynchronize from upstream updates.
- Duplicate/near-duplicate model naming can create ambiguity for downstream interpretation.

### Study Notes
- Treat this as authoritative mapping data, not semantic hardware truth; comments often carry correction context.
- For audits/updates, prioritize:
- Formatting integrity (tabs/hex widths)
- Comment-preserved exceptions
- Diffing against upstream `pciids` for fast-moving vendors (`10de`, `10ec`, `10b5`, `10df`).

