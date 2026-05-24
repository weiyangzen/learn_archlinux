## `sources/base-system/hwdata/pci.ids` (chunk `ebbdd563b404-00002-of-00007`)

### Purpose
- This chunk is part of the PCI ID database used to map numeric PCI vendor/device/subsystem IDs to human-readable names (for tools like `lspci` via `pciutils` + `hwdata`).

### Important symbols / structure
- **Vendor lines**: unindented 4-hex ID + vendor name (e.g., `10de  NVIDIA Corporation`).
- **Device lines**: one-tab indented 4-hex device ID + product/chip name.
- **Subsystem lines**: two-tab indented `subvendor subdevice` + board/OEM label.
- **Comments**: `# ...` annotate known anomalies (wrong IDs, vendor mistakes, historical notes).
- This chunk begins mid-entry (`roller`), so the first few lines are a **partial carry-over** from previous chunk context.

### What this chunk mainly contains
- Broad vendor range roughly `104e` to `111d`.
- Very large and dense blocks for:
  - `10de` NVIDIA (legacy to modern GeForce/Quadro/Tesla/RTX/Blackwell-era IDs, plus audio/USB/controller functions).
  - `1106` VIA chipsets/bridges/storage/audio/network controllers with many motherboard subsystem mappings.
  - `1093` National Instruments (extensive PXI/PCI/PXIe instrumentation catalog).
  - `10b5` PLX/Broadcom PCIe bridges/switches.
  - `10ec` Realtek NIC/Wi-Fi/card-reader/NVMe-controller entries.
- Also includes Apple/Sun, QLogic/Emulex FC and converged adapters, Brooktree capture chips, Xilinx/AMD FPGA platforms, etc.

### Dependencies and integration role
- Data-only dependency for hardware-identification stack:
  - consumed by PCI enumeration tools and installer/debug workflows.
  - enables friendly hardware names in logs, diagnostics, and support scripts.
- High integration value: without this file, devices still enumerate numerically but become much harder to interpret.

### Risks / quality concerns in this chunk
- **Staleness risk**: fast-moving vendor blocks (notably NVIDIA, NICs, enterprise accelerators) age quickly.
- **Ambiguity/duplication risk**: repeated or near-duplicate labels for different IDs/revisions.
- **Data hygiene risk**: comments explicitly note wrong/misused IDs and vendor mistakes; consumers must tolerate imperfect real-world IDs.
- **Parsing fragility**: meaning depends on indentation depth; malformed whitespace can corrupt hierarchy.
- **Chunk-boundary risk**: this fragment starts mid-record, so isolated parsing of this chunk alone is incomplete.

### Study notes
- Treat this as a **hierarchical lookup table**, not authoritative hardware capability metadata.
- For analysis, prioritize:
  - vendor-level topology (which vendors dominate updates),
  - anomaly comments (`# wrong ID`, `# misconfigured`, `# engineering sample`),
  - subsystem lines where OEM branding diverges from chip vendor naming.
- For tooling/tests, include cases for:
  - malformed or unexpected subsystem IDs,
  - vendor ID mismatches called out in comments,
  - very large vendor sections (performance and parser robustness).
