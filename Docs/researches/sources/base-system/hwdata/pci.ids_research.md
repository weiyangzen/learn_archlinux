# Research: sources/base-system/hwdata/pci.ids

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/hwdata/pci.ids`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00006-of-00007_research.md` |
| 7 | 1572864-1600813 | `Docs/researches/chunks/sources/base-system/hwdata/pci.ids/chunk-ebbdd563b404-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ebbdd563b404-00001-of-00007`

### CHUNK Notes: [sources/base-system/hwdata/pci.ids](/home/sansha/Github/learn_archlinux/sources/base-system/hwdata/pci.ids) (bytes 0–262144, chunk 1/7)

**Purpose**
- Canonical PCI ID lookup table used to map numeric PCI vendor/device/subsystem IDs to human-readable names.
- Header indicates upstream PCI ID Project data (`Version: 2026.05.04`) and dual licensing (GPLv2+ or 3-clause BSD).

**Important symbols / configuration**
- Structural grammar (critical for parsers):
  - `vendor_id  vendor_name`
  - `\tdevice_id  device_name`
  - `\t\tsubvendor_id subdevice_id  subsystem_name`
- Comments encode data quality metadata (`Wrong ID`, `misprogrammed`, `Invalid part`, `Tampered`, provenance notes).
- File expects sorted entries (“Please keep sorted”).

**What this chunk contains**
- Start of database plus a very large early vendor span, including:
  - `1000` Broadcom/LSI (extensive SAS/MegaRAID/Fusion-MPT families and OEM rebadges).
  - `1002` AMD/ATI GPU and audio controller lineage (legacy to recent Navi/Instinct-era IDs in this chunk).
  - `1022` AMD platform/chipset/root-complex/Data Fabric/USB/PSP/IOMMU mappings.
  - Many legacy vendors and bridges (Compaq/IBM/TI/SiS/Matrox/etc.).
- Strong emphasis on subsystem remaps for OEM platforms (Dell/HP/Lenovo/Supermicro/etc.).

**Dependencies**
- Consumed by user-space hardware ID tooling (notably `pciutils`/`lspci`) and distro hwdata packaging.
- Operationally paired with kernel PCI enumeration: kernel exposes numeric IDs; this table resolves names.

**Integration role**
- Acts as reference data, not executable logic.
- Enables readable hardware inventory/diagnostics across the base system.

**Risks / maintenance concerns**
- Formatting is tab-sensitive; whitespace damage can break parsing or hierarchy.
- Large manual dataset is error-prone (typos, duplicates, stale aliases); comments already flag known bad IDs.
- OEM subsystem aliasing can drift as vendors reuse/rebrand device IDs.
- Sorting and locality expectations mean naive merges can introduce hard-to-spot regressions.

**Study notes**
- For later chunks: verify whether structure remains consistent (tabs, sorting, comment conventions).
- If building validators, enforce:
  - hex-width checks (`4` hex for vendor/device; two 4-hex fields for subsystem lines),
  - indentation level correctness,
  - monotonic sort within each hierarchy.
- Treat “Wrong ID/misprogrammed/tampered/invalid” annotations as first-class metadata during downstream normalization.

### Chunk 2: `chunk-ebbdd563b404-00002-of-00007`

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

### Chunk 3: `chunk-ebbdd563b404-00003-of-00007`

### `sources/base-system/hwdata/pci.ids` (chunk `chunk-ebbdd563b404-00003-of-00007`)

**Purpose**
- This chunk is a mid-file section of the PCI ID database used to map numeric PCI vendor/device/subsystem IDs to human-readable names.
- It is mostly identifier metadata (not executable logic), enabling tools to print meaningful hardware names.

**Important Symbols / Configuration Patterns**
- Hierarchical record format:
  - `vvvv  Vendor Name`
  - `\tdddd  Device Name`
  - `\t\tssss dddd  Subsystem Name`
- Heavy use of comments (`# ...`) to document renames, board notes, quirks, and mode-dependent behavior.
- Major vendor blocks in this chunk include:
  - `1131` Philips/NXP multimedia decoders (`SAA713x/SAA716x` families with many tuner-card subsystems).
  - `1137` Cisco VIC families (Ethernet/FCoE/SR-IOV roles split across multiple function IDs).
  - `1166` Broadcom (former ServerWorks host/south-bridge and storage-era chipsets).
  - `11ab` Marvell (Yukon NICs, storage controllers, Armada/SoC IDs, Wi-Fi).
  - `11f8` Microchip/PMC-Sierra Switchtec and SAS/SATA controller lines.
  - `1344` Micron and `144d` Samsung very large NVMe product/subsystem matrices.
  - `14e4` Broadcom with extensive NetXtreme/NetLink Ethernet + Wi-Fi families.
- Notable data traits:
  - Very large repeated SKU matrices (especially storage/NIC product lines).
  - Mode/function split IDs (e.g., Ethernet vs RDMA partition vs VF).
  - Historical aliases/ownership changes preserved in comments.

**Dependencies**
- Consumed by PCI enumeration tooling (e.g., `lspci`/`pciutils`) and any stack that resolves PCI IDs.
- Depends on strict indentation and hex ID formatting for parsers that read `pci.ids`.

**Integration Role**
- Acts as reference data in the base-system hardware metadata set (`hwdata`).
- Improves diagnostics, inventorying, support scripts, and install/runtime hardware visibility by converting raw IDs into recognizable device names.

**Risks / Maintenance Concerns**
- Staleness risk: fast-moving NIC/NVMe lines (Broadcom/Micron/Samsung/MediaTek) can become outdated quickly.
- High-volume copy/paste regions increase risk of duplicate/misaligned subsystem entries.
- Parser fragility risk if indentation/tab structure is altered.
- Some entries are legacy, vendor-renamed, or note possible ambiguity; downstream consumers may still need fallback matching.

**Study Notes**
- This chunk is strongly skewed toward networking, storage, multimedia capture/tuner, and industrial serial/I/O hardware.
- For research validation, spot-check:
  - One legacy block (e.g., Philips `SAA713x`),
  - One enterprise NIC block (Cisco/Broadcom),
  - One NVMe matrix (Micron/Samsung),
  - One PCIe switch family (Microchip Switchtec),
  to confirm parser behavior across old/new and simple/complex patterns.

### Chunk 4: `chunk-ebbdd563b404-00004-of-00007`

### `sources/base-system/hwdata/pci.ids` (chunk `ebbdd563b404-00004-of-00007`, bytes `786432-1048576`)

**Purpose**  
This chunk is part of the PCI ID name database: it maps numeric PCI identifiers to human-readable vendor/device/subsystem names for hardware discovery/reporting tools.

**Important symbols / structure**  
- Format is hierarchical by indentation: `vendor_id`, then `device_id` (one tab), then `subvendor subdevice` (two tabs).  
- `#` comments carry critical metadata (renames, wrong IDs, errata, context notes).  
- This chunk starts mid-entry (first line is a device-level line), so parsing must preserve cross-chunk continuity.  
- Frequent qualifiers like `[Virtual Function]`, `[Flash Recovery]`, `[DRAM-less]`, `[Root Port]`, `[RAID]`, `[AHCI]` encode operational role, not just branding.

**Dependencies**  
- Used as static lookup data by PCI enumeration/display stacks (e.g., `pciutils`-style consumers) and any tooling that resolves raw PCI IDs to names.  
- Quality depends on preserving exact whitespace and hex tokens; parser behavior is format-sensitive.

**Integration role in this chunk**  
- Contains major ecosystems: Broadcom/Marvell/NVIDIA-Mellanox networking and switch silicon, Qualcomm/Atheros Wi-Fi lines, Red Hat virtio/QEMU virtual devices, and extensive enterprise NVMe controller/device catalogs.  
- Includes many PF/VF/SR-IOV and management-function IDs, which are important in virtualized/cloud/datacenter inventories.  
- Heavy subsystem mapping (OEM-specific IDs) improves precision beyond base vendor/device matching.

**Risks / data quality concerns**  
- Known anomalies are embedded in comments and entries: malformed IDs, reused/wrong vendor IDs, nibble-swaps, and “wrong ID” historical artifacts.  
- Duplicate or near-duplicate names across revisions can cause ambiguity if tooling collapses by name instead of full ID tuple.  
- Very high churn areas (AI accelerators, modern NICs, NVMe) can become stale quickly without regular sync.  
- Typographical inconsistencies exist; consumers should treat names as labels, not stable keys.

**Study notes**  
- Prioritize understanding hierarchy + comment semantics before building transforms.  
- For reliable matching, use full tuple (`vendor`, `device`, optional `subvendor/subdevice`) rather than product strings.  
- Expect many-to-one and one-to-many relationships in modern device families (same silicon across OEM SKUs, multiple functions per device).

### Chunk 5: `chunk-ebbdd563b404-00005-of-00007`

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

### Chunk 6: `chunk-ebbdd563b404-00006-of-00007`

### Chunk Notes: `sources/base-system/hwdata/pci.ids` (bytes `1310720-1572864`)

**Purpose**
- This chunk is a PCI ID-to-name mapping dataset, not executable code.
- It primarily covers a large middle section of Intel (`8086`) device IDs, then transitions to additional vendors (`8088` Wangxun, `80ee` VirtualBox, `9004/9005` Adaptec, etc.).
- Its function is human-readable hardware identification in tools like `lspci` and related hardware reporting pipelines.

**Important symbols / configuration patterns**
- Hierarchical text format:
  - `vvvv  Vendor Name`
  - `\tdddd  Device Name`
  - `\t\tssss ssss  Subsystem Vendor/Device Name`
- `#` comment lines annotate provenance/corrections (for example: misprogrammed boards, added IDs, Intel doc references).
- Heavy Intel platform taxonomy appears here:
  - Legacy through modern PCH/chipset blocks (`ICH5`..`ICH10`, 5/6/7/8/9 series, C6xx/C62x, Sunrise/Cannon/Comet/Tiger/Alder/Raptor/Meteor/Arrow/Panther/Nova).
  - Functional slices repeated per generation: LPC/eSPI, SMBus, SPI, SATA (IDE/AHCI/RAID), USB UHCI/EHCI/xHCI, PCIe root ports, MEI/HECI/KT/IDER, CNVi Wi‑Fi, HD Audio, ISH, DTT/GNA/NPU/IPU.
  - Discrete devices: Optane/NVMe entries, Ethernet families (I219/I225/I226/E610/X722), Arc/DG2/Battlemage graphics IDs, Thunderbolt controllers.
- Subsystem mappings include OEM board/laptop bindings (Dell/HP/Lenovo/ASUS/MSI/Supermicro, etc.) and virtual platforms (QEMU/VirtualBox).

**Dependencies**
- Consumed by PCI ID parsers in user-space (notably `pciutils`/`lspci`) and packaging such as `hwdata`.
- Indirectly depends on upstream curation quality and vendor/OEM disclosures for new IDs.

**Integration role**
- Acts as a canonical lookup table for this repo’s hardware metadata.
- Supports diagnostics, inventory scripts, and UX clarity when enumerating PCI devices on diverse systems.

**Risks / quality concerns**
- Data staleness risk for rapidly evolving platforms (new Intel generations and NIC/GPU SKUs).
- Manual curation risk: typos, inconsistent naming/casing, duplicate/alias entries, and occasional comment-only corrections.
- Ambiguity risk: same functional block repeated across generations can cause mistaken assumptions if consumers key off names instead of numeric IDs.
- Sorting/merge fragility in large flat text tables can introduce accidental regressions.

**Study notes**
- This chunk is a good reference for Intel platform evolution and naming conventions across generations.
- Repeated “function block” patterns (SATA/USB/PCIe/MEI/etc.) can be used to validate parser behavior and grouping logic.
- Vendor transitions near the end (Wangxun, Adaptec, niche NIC/GPU vendors) are useful for testing non-Intel coverage and subsystem-depth parsing.

### Chunk 7: `chunk-ebbdd563b404-00007-of-00007`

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
