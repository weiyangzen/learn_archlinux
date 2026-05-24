## `sources/base-system/hwdata/pci.ids` (CHUNK `chunk-ebbdd563b404-00005-of-00007`)

**Purpose**
- This chunk is part of the PCI ID database used to map numeric PCI vendor/device/subsystem IDs to human-readable names (for tools like `lspci`).

**What this chunk contains**
- Starts mid-record (`nologies`) and spans vendor IDs roughly from `1e5d` through a large portion of `8086` (Intel).
- Heavy coverage of:
  - New AI/accelerator vendors and devices (Hailo, FuriosaAI, Rebellions, OpenAI vendor ID `2077`, etc.).
  - NVMe SSD controller/device branding matrices (many DRAM-less notes, U.2/E1.S/M.2 variants).
  - SmartNIC/DPU/ethernet and PCIe/CXL switch families.
  - A very large Intel section with chipset, NIC, storage, Thunderbolt, GPU, SoC, and legacy bridge/device IDs.

**Important symbols / structure**
- Flat text format with semantic indentation:
  - `vvvv  Vendor Name`
  - `\tdddd  Device Name`
  - `\t\tsvvv sddd  Subsystem Name`
- `#` comments carry metadata such as aliases (`nee`), caveats (`wrong ID`), or non-product notes.
- Repeated device IDs under same vendor are often differentiated by subsystem IDs.

**Dependencies and integration role**
- Data dependency for `pciutils`/`lspci` and distro hardware-id packages (`hwdata`).
- Integrates as a lookup layer only: improves hardware identification output; does not control driver binding logic.

**Risks / quality concerns in this chunk**
- Chunk is partial (starts/ends mid-file), so local interpretation can miss nearby context.
- High-volume vendor blocks (especially Intel/NIC and SSD matrices) increase risk of:
  - Duplicates/inconsistent naming,
  - Typo drift,
  - Ambiguous subsystem labeling.
- Format is whitespace-sensitive; indentation mistakes can remap semantics.
- Presence of “wrong ID”/historical alias comments indicates known ecosystem data hygiene issues.

**Study notes**
- Treat this file as authoritative naming metadata, not capability truth.
- For validation, correlate against `lspci -nn` raw IDs first, then name lookup.
- When researching hardware support, use this file for identification, then pivot to kernel driver docs for actual support status.
