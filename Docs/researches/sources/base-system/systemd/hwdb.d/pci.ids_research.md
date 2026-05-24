# Research: sources/base-system/systemd/hwdb.d/pci.ids

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/hwdb.d/pci.ids`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00006-of-00007_research.md` |
| 7 | 1572864-1622519 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/pci.ids/chunk-75c38090c916-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-75c38090c916-00001-of-00007`

## `sources/base-system/systemd/hwdb.d/pci.ids` (chunk `00001/00007`, bytes `0-262144`)

### Purpose
Canonical PCI ID mapping table (vendor/device/subsystem IDs) used to turn numeric PCI IDs into human-readable names. Header shows upstream snapshot metadata (`Version: 2026.05.18`) and dual-license notice (GPL-2.0+ or BSD-3-Clause).

### Important symbols / structure
- Format is schema-like and whitespace-sensitive:
  - `vvvv  Vendor Name`
  - `\tdddd  Device Name`
  - `\t\tsvvv sddd  Subsystem Name`
- Comments carry operational annotations:
  - `Wrong ID`, `misprogrammed`, `Invalid`, `Tampered`, `Virtual endpoint`, platform notes.
- Data is sorted and intended to remain sorted.

### Notable content in this chunk
- Early vendor space plus large, dense blocks for:
  - `1000` Broadcom/LSI (MegaRAID, SAS, PCIe switch, virtual endpoints).
  - `1002` AMD/ATI GPU history (legacy through recent Radeon/Instinct families).
  - `1022` AMD platform/chipset/root-complex/IOMMU/PSP/USB4 device taxonomy.
- Contains both “real hardware” and synthetic/placeholder functions (dummy host bridges, virtual endpoints, secure/unsupported SKUs).
- Includes subsystem-level OEM mappings (Dell/HP/Lenovo/Supermicro/etc.), often critical for exact board labeling.

### Dependencies and integration role
- Upstream dependency: PCI ID Project dataset (`pci-ids.ucw.cz`), periodically imported.
- Downstream role: feeds PCI identification in userland stacks (e.g., hwdb/pci name resolution workflows), improving diagnostics and hardware introspection across the system.

### Risks
- Parser fragility from indentation/tab mistakes or sort-order violations.
- Staleness risk if upstream sync lags; new devices may appear unknown.
- “Wrong ID” and “misprogrammed” entries are useful for field reality but can confuse strict validation logic.
- Large flat file is high-churn and conflict-prone during updates.

### Study notes
- Treat as authoritative lookup data, not behavioral config.
- For maintenance, verify import date/version header and preserve exact tab structure.
- If investigating PCI naming issues, check for:
  - misprogrammed/wrong-ID aliases,
  - virtual/placeholder device entries,
  - subsystem overrides that rename generic device IDs.

### Chunk 2: `chunk-75c38090c916-00002-of-00007`

### `sources/base-system/systemd/hwdb.d/pci.ids` — Chunk `75c38090c916-00002-of-00007`

- **Purpose**
  - This chunk is a mid-file segment of the PCI ID database used for human-readable naming of PCI vendor/device/subsystem IDs.
  - It maps numeric IDs to product/chipset names across many vendors (legacy + modern), heavily focused here on networking, storage, chipsets, and GPUs.

- **Important symbols / structure**
  - Top-level `vvvv` lines define **vendor IDs** (e.g., `10de NVIDIA`, `10ec Realtek`, `1106 VIA`).
  - Indented `dddd` lines define **device IDs** for that vendor.
  - Double-indented `ssss ssss` lines define **subsystem vendor/device overrides** for board/OEM-specific naming.
  - `#` comments encode curation metadata: known wrong IDs, source refs (including Linux kernel paths), historical notes, and data-quality warnings.
  - Notable dense blocks in this chunk: `10de` (NVIDIA, very large multi-generation map), `10ec` (Realtek NIC/Wi-Fi/card-reader), `1106` (VIA chipset function matrix), `1093` (National Instruments), `10b5` (PLX bridges/switches), `1077` (QLogic/FC/CNA).

- **Dependencies**
  - Consumed by PCI ID resolution tooling in userland (udev/hwdb/lspci-style lookup paths depending on distro packaging).
  - Semantically coupled to kernel driver ecosystems (comments reference driver files and quirks, e.g., MHI modem entries).
  - Depends on strict formatting conventions (indentation level conveys schema meaning).

- **Integration role**
  - Acts as a shared identification layer so system tools can present stable, readable device names during enumeration, diagnostics, and rule matching.
  - Subsystem entries improve accuracy for OEM variants where generic device IDs are ambiguous.

- **Risks / maintenance concerns**
  - High churn and scale: very large vendor blocks (especially NVIDIA) are prone to omissions and stale names.
  - Data quality caveats are explicit in comments (wrong vendor IDs, typo-prone product strings, historical aliases), so regressions can come from “cleanup” edits.
  - Duplicate/near-duplicate model names across device IDs can confuse downstream interpretation if tooling assumes uniqueness.
  - Formatting mistakes (indentation/spacing) can silently misclassify entries.

- **Study notes**
  - Treat this file as a curated lookup table, not normative hardware capability data.
  - When validating changes, check three levels: vendor line, device line, subsystem line, plus adjacent comments for quirks.
  - For uncertain IDs, cross-check with kernel driver tables and subsystem IDs; this chunk itself signals that kernel-source verification is part of normal maintenance.

### Chunk 3: `chunk-75c38090c916-00003-of-00007`

### `sources/base-system/systemd/hwdb.d/pci.ids` (chunk `524288-786432`, part `3/7`)

**Purpose**
- Static PCI ID catalog: maps numeric `vendor`, `device`, and optional `subsystem` IDs to human-readable hardware names.
- This chunk is heavily focused on networking, storage, serial I/O, multimedia/capture, and legacy modem/controller hardware.

**Important symbols / configuration patterns**
- Hierarchical text schema:
  - `VVVV  Vendor Name`
  - `\tDDDD  Device Name`
  - `\t\tSSSS DDDD  Subsystem/OEM Board Name`
- `#` comments carry metadata and caveats (renamed/acquired vendors, mode-switch notes, uncertain IDs, board-specific behavior).
- Dense vendor blocks in this chunk include:
  - `111d` (Microsemi/PMC/IDT): many PCIe switch/NTB IDs.
  - `11f8` (Microchip): large Switchtec Gen3/4/5/6 matrix + SAS/SATA controllers.
  - `11ab` (Marvell): NIC/SATA/SoC families.
  - `1425` (Chelsio): large repeated Unified Wire Ethernet/Storage/VF ID families.
  - `144d` (Samsung): extensive NVMe controller generations with many OEM subsystem variants.
  - `14e4` (Broadcom): very large NetXtreme/NetLink Ethernet + WLAN + partition/VF mappings.

**Dependencies**
- Depends on PCI identifier conventions (`vendor:device[:subsystem-vendor:subsystem-device]`) and consistent hex formatting/indentation.
- Consumer tooling is external to this file (PCI ID lookup/display layers in user space).

**Integration role**
- Acts as a data source for turning raw PCI IDs into readable names during hardware enumeration/debugging.
- Subsystem entries provide OEM-specific labeling beyond base silicon IDs (important for server/NIC/SSD model differentiation).

**Risks / maintenance concerns**
- Staleness risk: very fast-moving NIC/NVMe lines require frequent updates.
- Quality risk from very large repetitive tables (copy/paste mistakes, duplicate or mis-keyed IDs).
- Ambiguity risk: comments already note reuse, wrong IDs, mode-dependent IDs, and historical vendor renames.
- This chunk ends mid-entry (`AirPo...`), so local completeness cannot be assumed from this slice alone.

**Study notes**
- Verify parser assumptions before edits: whitespace depth is semantic.
- When researching mismatches, check both base device and subsystem lines; many enterprise boards are only distinguishable at subsystem level.
- High-churn zones worth focused review in later passes: Broadcom `14e4`, Samsung `144d`, Chelsio `1425`, Microchip `11f8`.

### Chunk 4: `chunk-75c38090c916-00004-of-00007`

## CHUNK Notes — `sources/base-system/systemd/hwdb.d/pci.ids` (bytes 786432–1048576)

### Purpose
This chunk is a PCI ID name database segment mapping numeric PCI vendor/device/subsystem IDs to human-readable product names. It is data, not executable logic.

### Important Symbols / Structure
- Vendor entries: `VVVV  Vendor Name` (no leading tab), e.g., `15b3  Mellanox Technologies`.
- Device entries: `\tDDDD  Device Name` (one tab), e.g., `\t07b0  VMXNET3 Ethernet Controller`.
- Subsystem entries: `\t\tSSSS PPPP  Board/OEM Name` (two tabs), e.g., Dell/HP/Lenovo rebadges.
- Comments (`# ...`) carry critical metadata: renamed vendors (`nee ...`), wrong/misused IDs, malformed IDs, and driver-origin notes.

### Key Content in This Chunk
- Very large vendor blocks with dense device families:
  - `14e4` Broadcom (Wi‑Fi, switch ASICs, crypto, SmartNIC/SoC lines).
  - `15b3` Mellanox/NVIDIA (ConnectX/BlueField/Spectrum/Quantum families, PF/VF/recovery/bridge IDs).
  - `168c`, `1969`, `17cb` Qualcomm Atheros/Qualcomm networking and modem/root-complex IDs.
  - `1af4`, `1b36`, `15ad` virtualization ecosystem IDs (Virtio/QEMU/VMware).
- Heavy modern NVMe/controller coverage across many vendors (`15b7`, `1b96`, `1c5c`, `1c5f`, `1cc4`, `1e0f`, `1e3b`, etc.).
- Extensive enterprise NIC/DPU/accelerator representation (Pensando, Amazon, Huawei/HiSilicon, AMD Solarflare, Cavium/Marvell, etc.).
- Legacy modem/media/capture hardware still present (large Conexant and TV/capture card mappings).

### Dependencies / Integration Role
- Consumed by PCI ID parsers (notably pciutils/lspci-style tooling) and distro hardware-identification workflows.
- Provides naming enrichment for diagnostics, inventory, and support tooling; does not by itself enable drivers.

### Risks / Quality Observations
- Data quality caveats are explicit in comments: wrong IDs, reused IDs, nibble-swaps, malformed IDs, and legacy aliases.
- Name accuracy can drift vs. current marketing names; same silicon may appear under many subsystem/OEM labels.
- Duplicate/near-duplicate model strings and huge vendor sections increase maintenance and merge-conflict risk.

### Study Notes
- Treat IDs as canonical identity; treat names as descriptive metadata.
- For support triage, prioritize vendor+device first, then subsystem IDs for board/OEM specificity.
- When mapping to kernel support, cross-check driver tables separately; this file is identification metadata, not compatibility truth.

### Chunk 5: `chunk-75c38090c916-00005-of-00007`

## CHUNK Notes — `sources/base-system/systemd/hwdb.d/pci.ids` (chunk-75c38090c916-00005-of-00007)

### Purpose
This chunk is a large middle segment of the PCI ID name database: it maps numeric PCI vendor/device/subsystem IDs to human-readable names, especially for NVMe SSDs, NICs/DPUs, accelerators, and a very large Intel block.

### Important symbols / structure
- Record hierarchy is indentation-based:
  - `VVVV  Vendor Name`
  - `\tDDDD  Device Name`
  - `\t\tSSVV SSDD  Subsystem Name` (subvendor/subdevice refinements)
- Hex IDs are the key “symbols”; names are metadata.
- `#` comment lines carry maintenance notes (`wrong ID`, former company names, alias notes, etc.).
- Patterns in this chunk:
  - Heavy PF/VF naming (`Physical Function`, `Virtual Function`) for SR-IOV-capable NIC/DPU devices.
  - Many storage controller families with capacity/form-factor encoded in names (U.2, E1.S, M.2, AIC).
  - Extremely dense `8086` (Intel) section with chipset/root-port/audio/network/storage mappings and many subsystem aliases.

### Dependencies
- Depends on PCI enumeration IDs from kernel/firmware (`vendor`, `device`, optional subsystem IDs).
- Consumed by user-space ID decoders (systemd hwdb pipeline and PCI naming tools) that translate raw IDs into readable device names.
- Quality depends on upstream/vendor-contributed correctness.

### Integration role
- Acts as a canonical lookup source for PCI device naming in the base system.
- Improves diagnosability in logs, inventory, and hardware inspection by replacing raw hex IDs with model/family names.
- Enables finer-grained naming via subsystem entries (same base controller, board-specific branding).

### Risks / maintenance concerns
- High churn area: rapidly added vendors/devices can become stale or inconsistent.
- Duplicate or conflicting labels are possible (same IDs with variant marketing names).
- Commented “wrong ID”/legacy alias entries indicate real-world data hygiene issues.
- Typographical inconsistencies (spacing, naming variants, capitalization) can reduce downstream normalization quality.
- Very large Intel block increases review difficulty and risk of unnoticed regressions.

### Study notes
- Treat this as data, not logic: correctness is about ID-to-name mapping fidelity.
- When auditing:
  1. Validate indentation level first (vendor/device/subsystem scope errors are easy to miss).
  2. Check PF/VF pairs and related family IDs together.
  3. Verify subsystem overrides where generic device names are reused.
  4. Flag comments indicating deprecated/wrong IDs for policy decisions (retain for compatibility vs cleanup).
- For this chunk specifically, good focal areas are:
  - New accelerator/NIC vendors (modern IDs around `1e**`–`20**`),
  - Storage controller product-line expansions,
  - Intel `8086` consistency across chipset generations and NIC families.

### Chunk 6: `chunk-75c38090c916-00006-of-00007`

## CHUNK Notes — `sources/base-system/systemd/hwdb.d/pci.ids` (1310720–1572864)

**Purpose**
- This chunk is a PCI ID mapping table segment, mostly for Intel (`8086`) device IDs with optional subsystem overrides.
- It maps numeric IDs to human-readable chipset/device names (storage, USB, SMBus, LPC/eSPI, MEI/HECI, PCIe root ports, GPU, Wi‑Fi, Ethernet, Thunderbolt, server fabric, etc.).

**Important symbols / structure**
- Entry pattern is consistent:
  - `dddd  Device Name` (device ID under current vendor scope).
  - `ssss tttt  Board/OEM Name` (subvendor/subdevice override).
- Heavy use of chipset-family blocks and repeated functional IDs:
  - Legacy southbridges: ICH4/5/6/7/8/9/10.
  - Mainstream/mobile/server PCH families: 5/6/7/8/9/100/200/300/400/500/600/700/800 series.
  - Recent platforms: Alder Lake, Raptor Lake, Meteor Lake, Arrow Lake, Lunar Lake, Panther Lake, Nova Lake.
  - Datacenter/interconnect: Xeon E5/E7 register blocks, QPI/UPI, QuickAssist (QAT), Omni-Path, VMD NVMe RAID.
  - Connectivity: Intel Wi‑Fi generations (AC/AX/BE), I219/I225/I226/E610/E825 Ethernet, Thunderbolt 3/4/5.
- Comments (`# ...`) appear as inline provenance or clarification notes.

**Dependencies / assumptions**
- Depends on strict text formatting (hex IDs + indentation) expected by PCI ID consumers/parsers.
- Intended to be consumed by hardware-identification layers (systemd hwdb workflow and other pci.ids-style tooling).
- Subsystem rows depend on correct parent device context; indentation errors can mis-associate mappings.

**Integration role**
- Provides name resolution for PCI devices across detection/logging/diagnostics flows.
- Improves user-facing hardware labels for OEM-specific variants without changing kernel drivers.
- Acts as a compatibility bridge across very old hardware and newly introduced platform IDs in one file.

**Risks / quality concerns seen in this chunk**
- Very high churn area: modern platform IDs can age quickly; stale naming is likely if not refreshed.
- Duplicate/similar labels across generations can create ambiguity in troubleshooting output.
- Minor naming inconsistencies/typos exist in places (spacing/capitalization style drift), which can reduce searchability.
- Chunk ends with an incomplete line (`e363`), indicating this is a partial view; conclusions near the boundary require next chunk.

**Study notes**
- Best read by family blocks, not linearly: ICHx → PCH series → platform codename eras.
- Separate “functional class IDs” (e.g., SMBus/USB/SATA/PCIe port) from “OEM subsystem branding” rows.
- For validation work, prioritize:
  - Newest codename blocks (Arrow/Meteor/Lunar/Panther/Nova).
  - Wi‑Fi/Ethernet/Thunderbolt IDs (frequent practical impact).
  - Subsystem mappings for common OEMs (Dell `1028`, HP `103c`, Lenovo `17aa`, ASUS `1043`, MSI `1462`).

### Chunk 7: `chunk-75c38090c916-00007-of-00007`

## `sources/base-system/systemd/hwdb.d/pci.ids` (chunk `00007/00007`)

**Purpose**
- This chunk is the tail of the PCI ID database: it maps numeric PCI vendor/device/subsystem IDs to human-readable names.
- It also includes the canonical PCI **class/subclass/prog-if** taxonomy section (`C xx ...`) used to decode class codes.

**Important symbols/configuration in this chunk**
- Vendor/device map entries in `hex-id  name` format, with indentation defining hierarchy:
- Vendor IDs (e.g., `8088` Wangxun, `9004/9005` Adaptec/Microchip, `bdbd` Blackmagic, `c0a9` Micron, `d161` Digium, `eace` Endace).
- Device IDs under vendors (e.g., Intel Panther Lake controllers, Adaptec RAID/HBA families, many NIC/SSD/GPU/media capture devices).
- Optional subsystem mappings as `subvendor subdevice  board-name`.
- Comment lines (`# ...`) capturing provenance, corrections, and caveats (`Wrong ID`, `misprogrammed`, `add new id`).
- Class table syntax markers:
- `C <class>` for class
- `<subclass>` lines under class
- `<prog-if>` lines under subclass

**Dependencies**
- Depends on strict text format parsing conventions used by PCI-ID consumers (tab-based hierarchy and hex tokens).
- Typically consumed by tooling that resolves PCI IDs to names (e.g., `lspci`-style databases and hardware naming layers in userspace stacks like hwdb generation).

**Integration role**
- Acts as a data source, not executable logic.
- Completes the repository’s PCI naming coverage with newer vendors/products and the full class-code dictionary, enabling better device identification and user-facing hardware labels.

**Risks / quality concerns**
- High typo risk in manual entries (several comments already indicate historical misprogramming/wrong IDs).
- Duplicate or ambiguous product labels across different IDs/subsystems can cause inconsistent naming.
- Format sensitivity: indentation or spacing mistakes can silently break parent/child relationships.
- Large append-only sections can accumulate stale aliases and conflicting naming conventions.

**Study notes**
- For parsing or transformation work, treat this as a hierarchical grammar, not flat text.
- Validate changes with format-aware checks (especially vendor/device/subsystem nesting and class table integrity).
- The class table at the end is semantically important; it is not just metadata and may be referenced independently from vendor/device names.
