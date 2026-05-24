# Research: sources/base-system/pciutils/pci.ids

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/pciutils/pci.ids`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00006-of-00007_research.md` |
| 7 | 1572864-1591819 | `Docs/researches/chunks/sources/base-system/pciutils/pci.ids/chunk-4a3f4931b42c-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4a3f4931b42c-00001-of-00007`

## `sources/base-system/pciutils/pci.ids` (chunk `00001/00007`, bytes `0-262144`)

- **Purpose**
  - Canonical PCI ID name database used to map numeric PCI vendor/device/subsystem IDs to human-readable names.
  - This chunk covers file metadata/header plus early ID space (including major sections for Broadcom/LSI `1000`, AMD/ATI `1002`, AMD `1022`, and many legacy vendors).

- **Important symbols/configuration**
  - **Format contract** is explicit and strict:
    - `vendor_id  vendor_name`
    - `\tdevice_id  device_name`
    - `\t\tsubvendor_id subdevice_id  subsystem_name`
  - **Sorting requirement** is documented (“Please keep sorted”).
  - **Versioning metadata** in comments: `Version: 2026.04.05`, timestamp `2026-04-05 21:15:31`.
  - **Data quality annotations** are embedded as comments:
    - “Wrong ID”, “misprogrammed”, “invalid/tampered” entries.
    - Vendor/device aliases and historical/relabel notes.

- **Dependencies**
  - Consumed by `pciutils` userspace tooling (notably `lspci`) and libpci resolution logic.
  - Depends on strict tab-indentation parsing conventions; malformed whitespace/order can break expected decoding quality.

- **Integration role**
  - Serves as a data source, not executable logic.
  - Enables hardware inventory, diagnostics, installer output clarity, and support workflows across the distro.
  - This chunk already includes many modern platform IDs (e.g., recent AMD CPU fabric/root complex/IOMMU and newer GPU generations), so it materially impacts recognition quality on current hardware.

- **Risks**
  - **Staleness risk**: new silicon ships frequently; unmapped IDs degrade UX (“Unknown device”).
  - **Ambiguity risk**: “wrong/misprogrammed” and “virtual/tampered” entries can produce surprising labels if consumers assume pristine firmware IDs.
  - **Maintenance risk**: manual sorted text with dense hierarchy is error-prone (duplicate/misplaced/indentation mistakes).
  - **Policy risk**: comments include nuanced provenance; automated cleanup could remove useful context.

- **Study notes**
  - Treat this file as authoritative mapping data with embedded provenance hints.
  - When debugging unknown PCI devices, validate against:
    - vendor/device raw IDs from `lspci -nn`
    - hierarchy/indent level in `pci.ids`
    - nearby comment notes for “wrong ID” caveats.
  - For future chunks, track continuity of large vendor blocks (especially `1002`/`1022`) since device families are spread across long contiguous ranges.

### Chunk 2: `chunk-4a3f4931b42c-00002-of-00007`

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

### Chunk 3: `chunk-4a3f4931b42c-00003-of-00007`

## File: `sources/base-system/pciutils/pci.ids` (CHUNK `4a3f4931b42c-00003-of-00007`, bytes `524288-786432`)

- **Purpose**
  - Human-readable PCI ID database segment used to map numeric PCI vendor/device/subsystem IDs to names shown by tooling (not executable code).
  - This chunk is a mid-file slice, spanning many vendors and devices (legacy + modern), especially networking, storage, multimedia, serial/industrial I/O.

- **Important symbols / structure**
  - `VVVV` at column 0: vendor ID (hex), e.g. `14e4` Broadcom.
  - `\tDDDD`: device ID under current vendor.
  - `\t\tSSVV SSDD`: subsystem vendor/device pair under current device.
  - `# ...`: comments/metadata (renames, mode notes, quirks).
  - Indentation is semantic; hierarchy is parser-relevant.
  - Chunk starts with a partial carry-over token (`h`), confirming this is not a full logical boundary.

- **Key content patterns in this chunk**
  - Very dense modern catalogs for:
    - **Broadcom (`14e4`)**: NetXtreme/NetLink/NetXtreme-E/C, SR-IOV VFs, partitions, switch ASICs.
    - **Samsung (`144d`)** and **Micron (`1344`) NVMe** controller and OEM SKU mappings.
    - **Chelsio (`1425`)** large repeated controller families (Ethernet/storage/VF variants).
    - **Cisco (`1137`) VIC**, **Marvell (`11ab`)**, **Microchip/PMC-Sierra (`11f8`)**, many industrial serial/DAQ vendors.
  - Also preserves long-tail legacy hardware (modems, TV tuner, CardBus/FireWire era devices).

- **Dependencies**
  - Consumed by `pciutils` tools (notably `lspci`) and any scripts parsing `pci.ids`.
  - Operationally tied to packaging/update flows that refresh ID mappings (e.g., `update-pciids`-style workflows).
  - External driver matching is indirect: this file labels hardware; it does not decide kernel binding.

- **Integration role**
  - Core lookup table in base-system diagnostics and inventory.
  - Enables readable hardware reports for install/debug/support automation.
  - Subsystem granularity supports OEM-board differentiation when base device IDs are shared.

- **Risks / maintenance concerns**
  - **Formatting risk:** whitespace/indent mistakes can re-parent entries.
  - **Staleness risk:** rapidly evolving NIC/NVMe ecosystems make drift likely.
  - **Data quality risk:** duplicate/near-duplicate IDs, historical aliases, and occasional malformed notes increase ambiguity.
  - **Edit risk:** huge repetitive blocks (especially Broadcom/Chelsio) are error-prone for manual updates.
  - **Chunking risk for research:** beginning/ending mid-entry can hide parent context; validate against full file before conclusions.

- **Study notes**
  - Treat as a hierarchical DSL, not plain flat text.
  - When reviewing changes, diff with whitespace visibility and verify parent vendor/device scope.
  - Prioritize hot zones for accuracy checks: modern NVMe controllers, SR-IOV VF IDs, and OEM subsystem expansions.

### Chunk 4: `chunk-4a3f4931b42c-00004-of-00007`

### `sources/base-system/pciutils/pci.ids` (chunk `786432-1048576`)

**Purpose**
- This chunk is part of the PCI ID name database used by `pciutils` (not code, but lookup data).
- It maps numeric PCI vendor/device/subsystem IDs to human-readable names for tools like `lspci`.

**Important symbols / structure**
- Flat text grammar:
  - `VVVV  Vendor Name` (no indent)
  - `\tDDDD  Device Name` (1-level indent)
  - `\t\tSSSS DDDD  Subsystem Name` (2-level indent)
  - `# ...` comments for aliases, historical notes, wrong/misused IDs.
- This segment heavily covers:
  - Networking/HPC (`15b3` Mellanox/NVIDIA, `1924` AMD Solarflare, `1dd8` AMD Pensando).
  - Virtualization/cloud (`15ad` VMware, `1af4`/`1b36` Red Hat/QEMU, `1ae0` Google, `1d0f` Amazon).
  - Storage/NVMe controller ecosystems (`15b7`, `1b96`, `1c5c`, `1e0f`, `1e3b`, many DRAM-less markers).
  - Wireless legacy families (`168c` Qualcomm Atheros, `1814` Ralink).
  - AI accelerators (`1da3` Habana, `1de0` Groq, `1e52` Tenstorrent, `1ed2` FuriosaAI).

**Dependencies**
- Consumed by `pciutils` data-loading path (e.g., local `pci.ids` file and update tooling).
- Indirectly used by debugging/inventory workflows in Linux userspace; no runtime linking logic in this file itself.

**Integration role**
- Acts as a canonical decode table for PCI numeric IDs found in kernel/hardware enumeration.
- Enables readable diagnostics across server, desktop, embedded, cloud, and accelerator hardware.

**Risks / quality concerns**
- Data-staleness risk: rapidly evolving vendors (AI, NVMe, SmartNIC/DPU) can outpace shipped IDs.
- Known ambiguity is explicitly documented (`wrong ID`, reused IDs, renamed companies), so consumers must not assume one-to-one cleanliness.
- Partial-chunk caveat: this excerpt starts/ends mid-context; final line appears truncated (`P8118Z3` entry), so correctness depends on adjacent chunks.
- Minor typographic inconsistencies in names/comments can affect strict downstream parsing if parser is brittle.

**Study notes**
- Treat this as a reference database with historical baggage, not a normalized schema.
- For tooling/parser work, preserve indentation and comments exactly; semantics come from whitespace depth.
- When validating device recognition, check both device ID and subsystem ID lines; many products are differentiated only at subsystem level.

### Chunk 5: `chunk-4a3f4931b42c-00005-of-00007`

## `sources/base-system/pciutils/pci.ids` (CHUNK `chunk-4a3f4931b42c-00005-of-00007`)

- **Purpose**
  - This chunk is part of the PCI ID database used to map numeric PCI vendor/device/subsystem IDs to human-readable names (for `lspci`/`pciutils` output).

- **Important symbols / structure**
  - Hierarchical text format:
    - No indent: vendor ID + vendor name (for example `8086  Intel Corporation`).
    - One tab: device ID + device name.
    - Two tabs: subsystem vendor/device IDs + board/OEM-specific name.
    - `#` comments annotate quirks (wrong IDs, aliases, notes).
  - This chunk begins mid-entry (starts with `)`), confirming it is a partial slice.
  - High-density sections include:
    - Newer vendor IDs (roughly `1ee9`–`7f70`): many NVMe SSD, SmartNIC/DPU, accelerator, switch, and FPGA devices.
    - Very large `8086` (Intel) block: legacy-to-modern platform controllers, NICs, Wi-Fi, Thunderbolt, SATA/RAID, server chipsets, and many subsystem mappings.

- **Dependencies**
  - Parsed by `pciutils` tooling (primarily `lspci` via `libpci` ID lookup path).
  - Operationally tied to kernel PCI enumeration (numeric IDs come from kernel/PCI config space; names come from this DB).

- **Integration role**
  - Acts as a data layer in the repo’s base-system packaging of `pciutils`.
  - Improves diagnostics, hardware inventory, and support workflows without changing kernel behavior.

- **Risks / quality concerns**
  - Data staleness: fast-moving vendor/device ecosystem means IDs can lag.
  - Inconsistent/erroneous labels are present by design in places (for example “wrong ID” comments, typos), which can confuse downstream reporting.
  - Formatting is parser-sensitive; indentation/tab mistakes can misclassify entries.
  - Vendor naming and product branding drift can create duplicate/near-duplicate mappings.

- **Study notes**
  - For troubleshooting, verify both device ID and subsystem IDs; subsystem lines are often the decisive OEM mapping.
  - Treat comments like “wrong ID” as known compatibility hacks, not clean taxonomy.
  - The Intel section is effectively a reference map across multiple generations; grep by exact hex ID is the fastest way to locate entries.

### Chunk 6: `chunk-4a3f4931b42c-00006-of-00007`

## `sources/base-system/pciutils/pci.ids` (CHUNK `chunk-4a3f4931b42c-00006-of-00007`)

### Purpose
This chunk is a large mid/late segment of the `pci.ids` database used by `pciutils` to map numeric PCI vendor/device/subsystem IDs to human-readable names (for tools like `lspci`).

### Important symbols / configuration patterns
- Hierarchical text format:
  - `VVVV  Vendor Name`
  - `\tDDDD  Device Name`
  - `\t\tSSSS ssss  Subsystem Name`
- Heavy coverage of `8086` (Intel), spanning legacy chipsets (PIIX/ICH), server platforms (Xeon/QPI/UPI/IMC), modern PCH generations, Wi-Fi/CNVi, GPU SKUs (Arc/DG2/Battlemage), and forward-looking families (Arrow/Nova/Panther/Lunar Lake).
- Additional vendor blocks appear later in the chunk (e.g., `8088` Wangxun NICs, `9004/9005` Adaptec/Microchip RAID/SCSI, `9710` MosChip, `9d32` Starblaze).
- Inline comments (`# ...`) document anomalies and provenance (misprogrammed IDs, “add new id”, references to Intel docs).

### Dependencies
- Data dependency of `pciutils` runtime name resolution (primarily `lspci` output decoding).
- Maintained as curated static data; correctness depends on upstream ID curation and subsystem mappings.
- Implicitly tied to vendor/device ID stability and new hardware releases.

### Integration role
- Core lookup table for base-system hardware introspection.
- Enables readable diagnostics/install/debug workflows in Arch-like environments by translating raw PCI IDs into recognizable platform/device names.
- Supports both bare metal and virtualization signatures (e.g., QEMU/VirtualBox entries in this chunk).

### Risks
- Staleness risk: rapidly evolving device families (recent/future Intel platforms) can age quickly.
- Data quality risk: manual curation introduces duplicates, naming inconsistencies, typo-style variants, and “wrong/misprogrammed ID” workaround entries.
- Ambiguity risk: dense subsystem overlays for one device ID can cause confusing labels if subsystem IDs are missing/incorrect.
- Partial-chunk caveat: this view ends abruptly (`aa06`), so validation of surrounding structural continuity must use adjacent chunks.

### Study notes
- For comprehension, scan by vendor block (`8086`, `8088`, `9004`, `9005`) rather than linearly.
- Track generational naming transitions (`ICH*` -> `Series * PCH` -> codename-era PCH/CNVi/TBT blocks).
- Comments are meaningful metadata, not noise; they often explain exceptions that affect real-world identification.

### Chunk 7: `chunk-4a3f4931b42c-00007-of-00007`

### CHUNK Notes — [sources/base-system/pciutils/pci.ids](/home/sansha/Github/learn_archlinux/sources/base-system/pciutils/pci.ids) (bytes 1572864–1591819)

**Purpose**
- This tail chunk is a PCI ID database segment used to map raw PCI numeric identifiers to human-readable vendor/device names.
- It also includes the start of the **PCI class/subclass/programming-interface taxonomy** (`C xx` entries), which maps class codes from PCI config space to semantic device types.

**Important symbols / configuration**
- Vendor entries: `vvvv  Vendor Name` (hex vendor ID).
- Device entries (under a vendor): `\tdddd  Device Name`.
- Subsystem entries (under a device): `\t\tssss dddd  Subsystem Name` (subvendor/subdevice pair).
- Class section marker: `# List of known device classes...` followed by:
  - `C cc  Class Name`
  - `\tss  Subclass Name`
  - `\t\tpp  Prog-if Name`
- Includes explicit non-standard/special markers:
  - `fffe  VMWare Inc (temporary ID)`
  - `ffff  Illegal Vendor ID`
  - comments for known bad IDs (`(Wrong ID)`) and historical notes.

**Dependencies**
- Consumed by `pciutils` tooling (notably `lspci`) through parser logic that depends on indentation and hex-field layout.
- Semantics align with PCI/PCIe class code conventions and vendor/device assignments.

**Integration role**
- Data-only source of truth for decode paths:
  - vendor/device/subsystem naming
  - class/subclass/prog-if naming
- Enables readable hardware inventory and diagnostics in base-system tooling without hardcoding names in binaries.

**Risks**
- Data correctness/staleness: comments show temporary, unofficial, or incorrect IDs are present by design.
- Format fragility: parser behavior is sensitive to tab-indentation hierarchy.
- Ambiguity/overlap risk: multiple related product names may share similar IDs; downstream tools must trust file ordering/structure.

**Study notes**
- This chunk marks a structural transition from vendor/device catalog to class taxonomy; both are required for full `lspci -nn` style decoding.
- The class table includes newer concepts (for example CXL memory subclassing, USB4 host interface, SDXI controller), useful for modern hardware classification checks.
- When auditing parser behavior, verify handling of:
  - comments and “wrong ID” annotations
  - deep subsystem nesting
  - sentinel/special IDs near file end.
