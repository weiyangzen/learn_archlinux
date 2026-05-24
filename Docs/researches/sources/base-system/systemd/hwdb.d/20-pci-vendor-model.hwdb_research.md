# Research: sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb`
Chunk count: 16

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00001-of-00016_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00002-of-00016_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00003-of-00016_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00004-of-00016_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00005-of-00016_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00006-of-00016_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00007-of-00016_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00008-of-00016_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00009-of-00016_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00010-of-00016_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00011-of-00016_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00012-of-00016_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00013-of-00016_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00014-of-00016_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00015-of-00016_research.md` |
| 16 | 3932160-4193282 | `Docs/researches/chunks/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb/chunk-124b684e1260-00016-of-00016_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-124b684e1260-00001-of-00016`

### [`sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb`](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb) (chunk 1/16, bytes 0-262144)

**Purpose**
- Static PCI ID metadata map for systemd hwdb, imported from `pci.ids`.
- Maps PCI modalias patterns to human-readable vendor/model properties via:
  - `ID_VENDOR_FROM_DATABASE`
  - `ID_MODEL_FROM_DATABASE`

**Important symbols/configuration**
- Match key format: `pci:vVVVV...dDDDD...svSSSS...sdPPPP...*` with wildcard suffix.
- Specificity tiers visible in this chunk:
  - Vendor-only (`pci:v00001002*`)
  - Vendor+device (`pci:v00001002d00004391*`)
  - Vendor+device+subvendor+subdevice overrides (`...sv0000103Csd00001609*`)
- Includes explicit “wrong ID” vendor labels and many board/OEM variants.

**Dependencies**
- Consumed by systemd hwdb tooling/runtime (e.g., hwdb compilation + udev property lookup).
- Data source dependency noted in-file: `http://pci-ids.ucw.cz/v2.2/pci.ids`.
- Operational dependency on PCI modalias strings emitted by kernel devices.

**Integration role**
- Provides normalized identity strings for PCI devices during device enumeration.
- Feeds downstream tooling and logs that read `ID_VENDOR_FROM_DATABASE` / `ID_MODEL_FROM_DATABASE`.
- This chunk covers early file regions including many Loongson, Solidigm, Broadcom/LSI, and large AMD blocks (including many legacy Radeon and southbridge IDs).

**Risks / quality concerns**
- Data staleness risk: imported catalog can lag new hardware/rebrands.
- Typo/consistency issues exist in source data (`Adress`, casing differences, “Wrong ID” labels).
- High duplication density (especially OEM subdevice aliases) increases maintenance and merge-conflict risk.
- Partial chunk ends mid-entry (`pci:v...`), so no conclusions about later ordering/completeness.

**Study notes**
- For behavior checks, inspect how exact/subsystem matches override generic vendor/device entries.
- Good validation targets:
  - A generic AMD device ID vs. an OEM-specific `sv/sd` override.
  - A vendor marked “wrong ID” to confirm intended user-visible naming.
- Keep in mind this file is data-heavy; debugging usually means verifying modalias match specificity, not code logic.

### Chunk 2: `chunk-124b684e1260-00002-of-00016`

### CHUNK `chunk-124b684e1260-00002-of-00016` — `20-pci-vendor-model.hwdb` (partial)

**Purpose**
- This chunk is a large PCI hardware name mapping table for `udev`/`systemd-hwdb`: it maps PCI modalias patterns to human-readable `ID_MODEL_FROM_DATABASE` (and later `ID_VENDOR_FROM_DATABASE`) strings.
- Most of this slice is AMD/ATI (`v00001002`) GPU-era coverage, spanning legacy Radeon families through modern Navi/Instinct parts, plus HDMI/DP audio functions and some bridge/audio/tuner devices.

**Important symbols/configuration**
- `pci:vVVVVDDDD...*` keys: match PCI IDs (vendor/device, optionally subsystem vendor/device).
- `ID_MODEL_FROM_DATABASE=...`: normalized model label exported into device properties.
- `ID_VENDOR_FROM_DATABASE=...`: vendor label (seen at vendor transitions like `v00001003`, `v00001004`, etc.).
- Pattern structure shows generic entries (`pci:v00001002d000067DF*`) followed by specific subsystem overrides (`sv...sd...`) that refine branding.

**Dependencies**
- Consumed by `systemd-hwdb` and `udev` hardware database lookup.
- Depends on kernel-exposed PCI modalias/sysfs identifiers and consistent PCI ID encoding.
- Data quality implicitly depends on upstream PCI ID curation and vendor/subvendor correctness.

**Integration role**
- Provides user-facing names used by tooling/logging (`udevadm`, desktop hardware views, installer diagnostics, inventory scripts).
- Supports downstream rule matching and UX clarity without changing driver binding logic.
- Helps disambiguate OEM-rebranded SKUs by subsystem-specific mappings.

**Risks / maintenance concerns**
- Stale branding risk: rapid GPU rebrands/OEM variants can become outdated or inconsistent.
- Mislabel risk: incorrect `sv/sd` overrides can produce wrong model names despite correct driver behavior.
- Coverage gaps: missing subsystem IDs fall back to generic names, reducing precision.
- Large static table increases review burden; regressions are easy to introduce in bulk edits.

**Study notes**
- This chunk is structured as taxonomy-by-device-family (Whistler/Turks/Caicos → Tahiti/Hawaii/Polaris/Navi/Aqua Vanjaram, etc.), then transitions into other vendors (`0x1003+`).
- Notable pattern: separate entries for GPU display functions and their HDMI/DP audio functions (`AAxx`/`ABxx` device IDs).
- For deeper tracing, correlate one modalias from `lspci -nn` with the most specific matching key in this file to confirm naming resolution behavior.

### Chunk 3: `chunk-124b684e1260-00003-of-00016`

### CHUNK Notes — `20-pci-vendor-model.hwdb` (chunk 3/16)

- **Purpose**
  - This chunk is a PCI hardware database mapping from PCI modalias patterns to human-readable vendor/model strings for udev/systemd (`ID_VENDOR_FROM_DATABASE`, `ID_MODEL_FROM_DATABASE`).
  - It improves device naming in userspace logs, inventory, and tooling without changing driver binding.

- **Important symbols/configuration**
  - Match key format: `pci:vVVVVdDDDDsvSSSSsdSSSS*` (with broader forms like `pci:vVVVV*` or `pci:vVVVVdDDDD*`).
  - Output properties:
    - `ID_VENDOR_FROM_DATABASE=...`
    - `ID_MODEL_FROM_DATABASE=...`
  - Specificity pattern is visible: generic vendor entries first, then device-level entries, then subsystem-specific overrides (board/OEM names in parentheses).

- **What this chunk mainly contains**
  - Large IBM (`0x1014`) block with many server/storage/bridge/crypto/graphics entries.
  - Extensive AMD (`0x1022`) coverage, including old chipsets and modern families (e.g., Genoa/Bergamo, Raphael/Granite Ridge, Phoenix, Strix, Turin, USB4/Thunderbolt/NPU/PSP-related functions).
  - Many legacy and niche vendors/devices afterward (Trident, Matrox, SiS, TI, Sony, Promise, HP, etc.), including subsystem refinements.

- **Dependencies**
  - Consumed by `systemd-hwdb`/udev pipeline (kernel exports PCI modalias; hwdb lookup adds properties).
  - Operational dependency on rebuilding/updating hwdb cache during packaging/update (`systemd-hwdb update` workflow).
  - Indirectly used by user tools reading udev properties.

- **Integration role**
  - Data-only layer in base system identification: normalizes hardware naming across distros/installs.
  - Complements (does not replace) kernel PCI IDs for driver matching; this is primarily for descriptive metadata.

- **Risks / maintenance concerns**
  - Pattern overlap/ordering can cause less-specific matches to shadow intended names if incorrectly placed.
  - Typos or stale marketing names reduce trust in diagnostics.
  - Very large monolithic file increases review difficulty and regression risk for edits.
  - Rapid new silicon cadence (especially AMD platform functions) means frequent churn and potential gaps.

- **Study notes**
  - Read entries as: **vendor** (`v`), **device** (`d`), optional **subvendor/subdevice** (`sv`/`sd`), wildcard suffix.
  - Subsystem-specific lines are used to expose OEM board names (e.g., motherboard/server model variants).
  - Repeated function-series blocks (`Function 0..7`, Root Complex/IOMMU/GPP/PSP/USB) reflect multi-function PCI topology rather than separate consumer devices.

### Chunk 4: `chunk-124b684e1260-00004-of-00016`

## `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (chunk `124b684e1260-00004-of-00016`)

- **Purpose**
  - This chunk is a PCI hardware ID-to-name mapping table used by systemd hwdb to assign human-readable `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE` values.
  - It covers vendor IDs roughly from `0x105D` through the start of `0x10DE` (NVIDIA), with very large blocks for QLogic (`0x1077`), National Instruments (`0x1093`), PLX (`0x10B5`), 3Com (`0x10B7`), ALi/ULi (`0x10B9`), and early NVIDIA IDs.

- **Important symbols / configuration patterns**
  - Match keys use modalias-style prefixes: `pci:vVVVVdDDDDsvSSSSsdSSSS*`.
  - Wildcard vendor entries: `pci:v0000106B*` set vendor name globally.
  - Device entries: `pci:v...d...*` set base model names.
  - Subsystem overrides: `...sv...sd...*` provide board/OEM-specific labels (often parenthetical suffixes).
  - Main properties set:
    - `ID_VENDOR_FROM_DATABASE`
    - `ID_MODEL_FROM_DATABASE`

- **Dependencies**
  - Depends on Linux PCI modalias attributes and systemd hwdb compilation/query pipeline.
  - Indirectly consumed by udev consumers that display metadata (inventory tools, logs, desktop/system info tooling).

- **Integration role**
  - This file is a canonical naming layer between raw PCI IDs and user-visible identity strings.
  - The chunk shows the hierarchy in practice: generic chip name first, then increasingly specific subsystem-board naming.

- **Risks / maintenance concerns**
  - **Chunk boundary truncation:** starts and ends mid-entry (`L_FROM_DATABASE...`, trailing `nForce`), so this slice alone is not syntactically complete.
  - **Data quality drift:** typos/inconsistent naming exist (example: `Apatter`), and legacy branding can become stale.
  - **Override correctness risk:** incorrect or duplicate `sv/sd` lines can mislabel OEM variants.
  - **Scale risk:** very large vendor blocks (notably NI/PLX/QLogic) are high-churn and error-prone during manual edits.

- **Study notes**
  - When editing, verify specificity and ordering around generic vs subsystem-specific entries for the same `v+d`.
  - Validate with hwdb tooling against real modalias strings (for example, querying a known `pci:v...d...sv...sd...` tuple) to ensure expected final properties.
  - Treat this file as data-first: normalize naming style and watch for copy/paste duplication across long contiguous vendor sections.

### Chunk 5: `chunk-124b684e1260-00005-of-00016`

## CHUNK Notes — `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (chunk-124b684e1260-00005-of-00016)

### Purpose
This chunk is a large NVIDIA (`v000010DE`) segment of the systemd hardware database, mapping PCI modalias patterns to human-readable model names via `ID_MODEL_FROM_DATABASE`.

### Important symbols/configuration
- Match key pattern: `pci:vVVVVdDDDD*` for vendor/device-level entries.
- More specific overrides: `pci:v...d...svSSSSSSSSsdDDDDDDDD*` for subsystem vendor/device naming (OEM board/laptop variants).
- Output property: `ID_MODEL_FROM_DATABASE=...`.
- Coverage includes:
  - NVIDIA chipsets/bridges/controllers (`nForce`, `MCP*`, `C5x/C7x`, SATA/IDE/SMBus/USB/audio/PCIe bridge).
  - GPU families across generations (`NV*`, `G7x/G8x/G9x`, `GF*`, `GK*`, `GM*`, `GP*`, `GV*`, `TU*`).
  - Workstation/datacenter variants (`Quadro`, `Tesla`, `GRID`, `CMP`) and audio/USB companion functions.

### Dependencies
- Consumed by systemd hwdb tooling/udev property resolution.
- Relies on kernel-exposed PCI modalias strings for match input.
- Effective use depends on hwdb compilation/update workflow (e.g., rebuild + udev reload path in distro tooling).

### Integration role
- Provides normalized model labels for userspace device metadata.
- Supplies friendly names for generic PCI and subsystem-specific hardware instances, improving diagnostics/inventory output consistency.

### Risks / maintenance concerns
- High-volume repetitive mappings increase typo and inconsistency risk.
- Generic + subsystem-specific duplicates can drift semantically over time.
- Marketing-name churn and OEM renames can make labels stale.
- This is a partial chunk (starts mid-context, ends truncated), so local ordering/specificity interactions outside the chunk are not fully visible.

### Study notes
- Key design pattern: broad device entry + many narrow `sv/sd` refinements.
- Not GPU-only: chipset/platform controllers are heavily represented.
- If auditing behavior, verify specificity/precedence rules between generic and subsystem lines in systemd hwdb matching.

### Chunk 6: `chunk-124b684e1260-00006-of-00016`

### Chunk Notes: [20-pci-vendor-model.hwdb](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb) (`chunk-124b684e1260-00006-of-00016`)

- **Purpose**
  - This chunk is a large `systemd hwdb` PCI alias table mapping PCI modalias patterns to human-readable `ID_VENDOR_FROM_DATABASE` / `ID_MODEL_FROM_DATABASE` values.
  - It mainly enriches device identity for userspace (udev properties, inventory tools, logs, UI).

- **Important symbols/configuration**
  - Match keys use patterns like `pci:v000010DEd00002204*` and optionally subsystem-qualified forms like `...sv000010DEsd0000147D*`.
  - Properties assigned are mostly `ID_MODEL_FROM_DATABASE=...` and vendor anchors `ID_VENDOR_FROM_DATABASE=...`.
  - A deletion directive appears at chunk start: `DEL_FROM_DATABASE=TU104GL` (indicates removal/override behavior in hwdb data pipeline).
  - Specific subsystem matches are used to append board/OEM names in parentheses (e.g., Founders Edition, OEM laptop model strings).

- **What this chunk covers**
  - Very large NVIDIA block (`v000010DE`): Turing/Ampere/Ada/Blackwell-era GPUs, mobile/workstation/server SKUs, audio controller functions, and platform PCIe/root-complex entries.
  - Then vendor sections for `10DF` (Emulex), `10EC` (Realtek), `10EE` (Xilinx), `1102` (Creative), `1103` (HighPoint), `1106` (VIA), `1131` (Philips), `1137` (Cisco VIC), `1148` (SysKonnect), etc.
  - Ends mid-entry (`ID_MODEL_FROM_DAT...`), confirming this is a partial view.

- **Dependencies**
  - Depends on kernel PCI modalias exposure format (`pci:v...d...sv...sd...`).
  - Consumed by `systemd-hwdb`/udev lookup mechanisms after hwdb compilation/update.
  - Operationally tied to tools like `udevadm`, `lspci` output interpretation, and higher-level hardware inventory stacks.

- **Integration role**
  - Acts as authoritative naming metadata layer between raw PCI IDs and user-facing model names.
  - Subsystem-specific lines refine generic chip IDs to exact board variants without changing driver binding logic.

- **Risks / maintenance concerns**
  - High churn and staleness risk for fast-moving GPU SKUs and OEM variants.
  - Potential inconsistency risk (typos/casing/duplicate aliases, e.g., mixed “GeForce/Geforce” style).
  - Overlap risk between generic and subsystem-specific patterns if ordering/specificity assumptions are wrong.
  - Size and density make manual review error-prone.

- **Study notes**
  - Read this as hierarchical: vendor anchor, generic device IDs, then subsystem-specialized overrides.
  - For troubleshooting mismatched names, compare the exact runtime modalias against both generic and `sv/sd` entries.
  - Because this is chunked, verify adjacent chunks for surrounding directives/comments that may affect precedence or interpretation.

### Chunk 7: `chunk-124b684e1260-00007-of-00016`

## CHUNK Notes: `20-pci-vendor-model.hwdb` (`chunk-124b684e1260-00007-of-00016`)

### Purpose
This chunk is a PCI hardware database segment mapping PCI modalias patterns to human-readable vendor/model names for udev/systemd hardware identification.

### Important symbols / configuration
- Match keys use hwdb modalias patterns like:
  - `pci:v0000VVVV*` (vendor-level)
  - `pci:v0000VVVVd0000DDDD*` (device-level)
  - `...sv0000SSSSsd0000PPPP*` (subvendor/subdevice refinement)
- Exported properties:
  - `ID_VENDOR_FROM_DATABASE`
  - `ID_MODEL_FROM_DATABASE`
- Wildcard `*` allows prefix-style matching.
- Structure is typically generic device entry, then more specific subsystem board/OEM variants.

### Dependencies
- Relies on kernel PCI modalias strings exposed via sysfs/udev.
- Consumed by `systemd-hwdb`/udev tooling when compiling and querying hwdb data.
- Indirectly affects tools/UI that read udev properties (inventory, logs, device displays).

### Integration role
- Provides friendly naming for large hardware classes:
  - NICs/wireless (Marvell, D-Link, ADMtek, etc.)
  - storage/NVMe/SAS/SATA controllers (ATTO, Microchip/PMC Switchtec, Micron, Silicon Motion)
  - bridges/chipsets/card readers (Broadcom HT/CSB, Ricoh/O2Micro)
  - legacy modem/audio/video and industrial I/O boards
- Enables more precise naming via subsystem overrides for OEM-specific cards/laptops/servers.

### Risks / quality concerns
- High maintenance surface: thousands of near-duplicate lines increase typo/inconsistency risk.
- Ambiguity risk if generic and subsystem-specific entries diverge semantically.
- Legacy/vendor naming drift and branding changes can leave outdated labels.
- Chunk boundaries show partial/incomplete records:
  - Starts mid-context (`ABASE=...`)
  - Ends with truncated property key (`ID_MOD...`)
  This indicates this view is not sufficient for full-file validation.

### Study notes
- This slice spans vendor IDs roughly `0x1148` to `0x1344`.
- Notable dense families in this chunk:
  - Marvell Yukon/Avastar Ethernet/Wi-Fi + Armada/SoC entries
  - Broadcom server chipset/bridge southbridge entries
  - Ricoh and O2Micro laptop card-reader/controller ecosystems
  - Microchip/PMC Switchtec PCIe switch generations (G3/G4/G5/G6)
  - Micron enterprise NVMe product-line mappings with many OEM subdevice variants
- Pattern to remember: subsystem-qualified lines are critical for user-visible OEM model fidelity.

### Chunk 8: `chunk-124b684e1260-00008-of-00016`

### `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (chunk `124b684e1260-00008-of-00016`)

**Purpose**
- This chunk is a PCI hardware database mapping from modalias patterns to readable names via `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE`.
- It primarily enriches device metadata for udev/systemd consumers, not driver binding logic.

**Important symbols/configuration**
- Match keys use hwdb PCI modalias patterns like:
  - `pci:v0000VVVV*` for vendor-level naming.
  - `pci:v0000VVVVd0000DDDD*` for device-level naming.
  - Optional `sv0000SSSSsd0000PPPP*` for subsystem-specific overrides (OEM/card variants).
- Property keys in this chunk:
  - `ID_VENDOR_FROM_DATABASE=...`
  - `ID_MODEL_FROM_DATABASE=...`
- Observed high-density blocks:
  - Vendor `0x1344` NVMe families (7400/7450/7600/6550/6600/9650 and many OEM SKUs).
  - Vendor `0x1425` (Chelsio) large repeated matrices for Ethernet/Storage/VF controller variants.
  - Vendor `0x144D` (Samsung) extensive NVMe controller generation mapping and OEM subdevice strings.
  - Vendor `0x14E4` (Broadcom) very large NetXtreme/NetLink NIC catalog with many subsystem aliases.

**Dependencies**
- Consumed by systemd hwdb/udev lookup flow (compiled hwdb database + runtime modalias matching).
- Depends on stable PCI ID conventions (`v/d/sv/sd`) and correct string formatting in hwdb syntax.

**Integration role**
- Supplies canonical human-readable hardware names used by tooling and logs that read udev properties (inventory, diagnostics, UI labels).
- Subsystem-qualified entries refine generic device names for vendor/OEM-specific cards.

**Risks**
- Chunk begins mid-record (`EL_FROM_DATABASE=...`), confirming this is a partial view; boundary truncation can hide context for nearby entries.
- Large repetitive matrices (especially Chelsio/Broadcom) are typo-prone and can drift across duplicated Ethernet/Storage/VF blocks.
- Inconsistent specificity (generic vs `sv/sd`-qualified entries) can produce misleading labels if IDs are incomplete or duplicated.
- Human-edited tables at this size are hard to review without automated duplicate/conflict checks.

**Study notes**
- Read this file as a data table, not executable logic: pattern specificity and coverage are the key quality dimensions.
- For validation work, focus on:
  - malformed/truncated records,
  - duplicate modalias keys with conflicting model strings,
  - missing subsystem variants for known OEM IDs.
- Practical verification path is to test real modalias strings through udev/hwdb lookup and confirm emitted `ID_*_FROM_DATABASE` values.

### Chunk 9: `chunk-124b684e1260-00009-of-00016`

## CHUNK Notes — `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (chunk-124b684e1260-00009-of-00016)

### Purpose
This chunk is a large PCI hardware database segment that maps PCI modalias patterns to human-readable vendor/model strings. It exists to enrich udev device metadata with friendly names.

### Important symbols / configuration
- Match patterns use hwdb PCI keys like:
  - `pci:v0000VVVV*` (vendor-level)
  - `pci:v0000VVVVd0000DDDD*` (device-level)
  - `pci:v...sv...sd...*` (subsystem-specific variant)
- Assigned properties are:
  - `ID_VENDOR_FROM_DATABASE`
  - `ID_MODEL_FROM_DATABASE`
- Pattern ordering shows generic entries followed by more specific subsystem refinements (same device ID with board/OEM-specific names).

### What this chunk covers
- Heavy Broadcom (`14E4`) section: NetXtreme/NetLink NICs, SR-IOV VFs, RDMA partitions, Wi-Fi chipsets, switch ASICs, SmartNIC/DPU families.
- Transition to many vendor IDs (`14E5` onward), including VMware (`15AD`) virtual devices, Mellanox/NVIDIA networking (`15B3`), Qualcomm Atheros (`168C`), Cavium (`177D`), and many industrial/test/legacy modem and I/O cards.
- Mix of modern datacenter hardware and legacy consumer/telecom devices.

### Dependencies / integration role
- Consumed by `systemd-hwdb` and used by udev at device event time.
- Depends on kernel-provided PCI modalias strings matching these patterns.
- User-visible impact in tools/logs (`udevadm`, desktop hardware views, inventory scripts) via populated `ID_*_FROM_DATABASE` properties.

### Risks / quality concerns in this chunk
- This is a partial view: starts mid-token (`iber))`) and ends truncated (`pci:v0000177Dd0`), so local continuity cannot be fully validated.
- Large static table risk: stale product naming, duplicates, or inconsistent terminology over time.
- Potential typo/format quality issues exist in-source (e.g., malformed/odd labels are present in entries), which can reduce display quality but usually not functionality.
- Specificity conflicts are possible if overlapping patterns are edited incorrectly.

### Study notes
- Treat this as data, not logic: correctness is primarily key-pattern precision and naming consistency.
- When auditing, check:
  - pattern specificity (`d` vs `sv/sd`),
  - duplicate IDs with divergent names,
  - virtualization PF/VF/partition naming coherence,
  - obvious truncation or malformed IDs.
- For changes, validate with `systemd-hwdb update` + udev property checks on representative PCI modaliases.

### Chunk 10: `chunk-124b684e1260-00010-of-00016`

### `20-pci-vendor-model.hwdb` (chunk `00010/00016`) — PCI vendor/model name mappings

- **Purpose**
  - This chunk is a data table mapping PCI modalias patterns (e.g., `pci:v00001AF4d00001041*`) to human-readable names via `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE`.
  - It feeds device naming/metadata (not driver binding), improving output in tools and logs.

- **Important symbols/configuration**
  - Match keys use hwdb glob patterns: `pci:v...d...sv...sd...*` with increasing specificity.
  - Main assigned properties:
    - `ID_VENDOR_FROM_DATABASE`
    - `ID_MODEL_FROM_DATABASE`
  - Pattern hierarchy is visible: broad device IDs first, then subsystem-specific overrides (same `v/d`, extra `sv/sd`) for board/OEM labeling.

- **What this chunk covers**
  - Large span of vendors/devices including:
    - Cavium/Marvell/ThunderX/Octeon (`0x177D`) SoC blocks and VFs.
    - Qualcomm (`0x17CB`) root complexes, modems, Wi-Fi.
    - Red Hat/QEMU/virtio (`0x1AF4`, `0x1B36`) virtual hardware IDs.
    - Many NVMe ecosystems (Phison, SK hynix, WD, Seagate, Memblaze, UnionMemory, ADATA, etc.).
    - Networking/capture/storage accelerators and FPGA/industrial cards across many niche vendors.
  - Chunk starts/ends mid-stream (begins with a truncated line, ends at `pci:v00001D17...`), so it is a partial view.

- **Dependencies and integration role**
  - Consumed by `systemd-hwdb`/udev database generation and lookup.
  - Depends on accurate upstream PCI ID curation and consistent modalias formatting.
  - Integrates with device event processing so userspace can display canonical vendor/model names.

- **Risks / maintenance concerns**
  - High churn and scale: easy to introduce stale, duplicate, or inconsistent names.
  - Typos and legacy labels (“wrong ID”, variant naming inconsistencies) can persist.
  - Subsystem overrides can drift from generic entries, causing confusing naming differences.
  - Partial-chunk review risk: cannot verify surrounding precedence/context at chunk boundaries.

- **Study notes**
  - Treat this as a declarative identity DB, not behavior logic.
  - For debugging mismatched names: compare runtime modalias against most-specific matching `v/d/sv/sd` entry.
  - Pay special attention to virtualization IDs (`virtio`, `QEMU`) and rapidly evolving NVMe/controller families, where naming precision matters most for ops visibility.

### Chunk 11: `chunk-124b684e1260-00011-of-00016`

### `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (chunk `chunk-124b684e1260-00011-of-00016`)

**Purpose**
- This chunk is a PCI hardware database mapping layer: it maps PCI match keys to human-readable `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE` strings.
- It primarily covers newer/less-common vendor IDs and many accelerators, NICs, DPUs, RAID/NVMe controllers, GPUs, and SoC/root-port devices.

**Important symbols / configuration patterns**
- Match key formats in this chunk:
  - `pci:vVVVV...*` for vendor-wide naming.
  - `pci:vVVVVdDDDD...*` for device-specific naming.
  - `pci:v...d...svSSSSsdSSSS*` for subsystem-specific model branding.
- Assigned properties:
  - `ID_VENDOR_FROM_DATABASE=<vendor name>`
  - `ID_MODEL_FROM_DATABASE=<device/model string>`
- Heavy use of wildcard `*` enables prefix-style matching.

**Dependencies**
- Depends on systemd hwdb/udev consumption of `.hwdb` entries and PCI modalias strings exported by the kernel.
- Semantically tied to PCI ID namespace consistency (vendor/device/subvendor/subdevice identifiers must match actual hardware IDs).

**Integration role**
- Feeds user-visible device naming in udev-driven tooling (`udevadm`, logs, desktop/system inventory tools), improving hardware identification without changing driver behavior.
- Acts as a translation/metadata layer bridging raw PCI IDs to recognizable product names.

**Risks / quality concerns seen in this chunk**
- Chunk-boundary artifacts: first line starts with `ci:` (likely truncated `pci:`), and final line ends in partial `p`; these are likely slicing artifacts but would be invalid if present in-file.
- Naming consistency issues: mixed wording/spelling (`Contoller` typo, varying `PCIe/PCIE/PCI Express`, inconsistent casing/spacing).
- Possible duplicate/near-duplicate device descriptions with different subsystem IDs can drift over time and become hard to maintain.
- Many high-volume SSD SKU mappings increase chance of stale or incorrect marketing names.

**Study notes**
- This segment is dominated by modern datacenter/AI/storage ecosystem expansion (many Chinese and accelerator vendors, rich subsystem branding).
- Good follow-up checks for full-file research:
  - Validate no malformed lines after concatenating all chunks.
  - Detect duplicate keys with conflicting model strings.
  - Lint for common typos and naming normalization rules.

### Chunk 12: `chunk-124b684e1260-00012-of-00016`

## `20-pci-vendor-model.hwdb` — Chunk `00012/00016` (bytes `2883584-3145728`)

### Purpose
This chunk is a PCI hardware-ID mapping table for `systemd-hwdb`, turning raw PCI modalias IDs into human-readable `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE` strings.

### Important symbols/configuration
- Match keys use hwdb modalias patterns like:
  - `pci:v0000VVVV*` (vendor-wide)
  - `pci:v0000VVVVd0000DDDD*` (device-specific)
  - `...sv0000SSSSsd0000MMMM*` (subvendor/subdevice refinement)
- Output properties:
  - `ID_VENDOR_FROM_DATABASE`
  - `ID_MODEL_FROM_DATABASE`
- Pattern hierarchy in this chunk is mostly: generic vendor/device names plus more specific board/SKU names via `sv/sd`.

### What this chunk contains
- Broad vendor coverage across modern and legacy PCI ecosystem.
- Notable clusters:
  - Newer storage/network/accelerator vendors and devices (NVMe, SmartNIC, RAID, PCIe switches).
  - A very large Intel block (`v00008086`) spanning:
    - chipset/root-port/internal fabric devices,
    - Wi-Fi families (Centrino/7260/7265/etc.),
    - datacenter SSD controller IDs and many OEM subdevice variants,
    - Ethernet controllers from legacy `8254x/8257x` up through newer server NIC lines.
  - Legacy graphics/multimedia eras (e.g., S3 Graphics, 3Dlabs, old capture/tuner hardware).

### Dependencies and integration role
- Consumed by `systemd-hwdb` tooling and `udevd` property resolution.
- Depends on kernel-exposed PCI modalias strings from sysfs.
- Feeds naming into user-space inventory/diagnostic flows (`udevadm info`, hardware UIs, logs, installers) without requiring per-app PCI tables.

### Risks / quality concerns visible in chunk
- Chunk boundary truncation risk: starts mid-token (`ci:v...`) and ends mid-entry, so local parsing must not assume completeness.
- Data quality is manually curated and heterogeneous:
  - obvious “wrong ID” annotations appear,
  - occasional duplicated/awkward strings,
  - mixed naming conventions across eras/vendors.
- High cardinality Intel/OEM subdevice mappings increase maintenance burden and chance of stale or inconsistent labels.

### Study notes
- Read this as a **data taxonomy**, not executable logic.
- For understanding matching behavior, focus on progression from `vendor -> device -> subdevice`.
- When researching a specific PCI ID, prefer checking for the most specific `sv/sd` line before trusting a generic device label.

### Chunk 13: `chunk-124b684e1260-00013-of-00016`

### CHUNK Notes — `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (bytes `3145728-3407872`)

**Purpose**
- This chunk maps PCI modalias patterns to human-readable model names via `ID_MODEL_FROM_DATABASE`.
- It is heavily focused on Intel (`v00008086`) devices: NIC families (825xx/I2xx/X5xx/X7xx/E8xx), Thunderbolt controllers, chipsets, SATA/USB/SMBus/LPC bridges, Atom/C-series SoCs, and some legacy controllers.

**Important symbols / configuration patterns**
- Match keys use hwdb syntax like:
  - `pci:v00008086d00001572*` (vendor/device wildcard)
  - `pci:v00008086d00001572sv00008086sd00000001*` (subvendor/subdevice refinement)
- Value payload is mostly:
  - `ID_MODEL_FROM_DATABASE=<friendly name>`
- Observed chunk-boundary artifact: first visible line is `MODEL_FROM_DATABASE=...` (missing `ID_` prefix), likely due to partial extraction.
- Specific subdevice overrides add board-level branding (Dell/HP/Lenovo/Supermicro/QEMU, etc.) on top of base silicon names.

**Dependencies**
- Consumed by `systemd-hwdb`/udev hardware database resolution.
- Depends on kernel-exported PCI modalias strings and udev property assignment pipeline.
- Operationally tied to hwdb compilation/update flow (the source is not runtime-parsed line-by-line on every event).

**Integration role**
- Enriches device metadata shown by userspace tooling and logs with recognizable model names.
- Provides finer-grained identification than bare PCI ID by using `sv/sd` matches for OEM variants.
- Supports both physical hardware and virtualized targets (e.g., QEMU-labeled entries in this chunk).

**Risks / quality concerns**
- Very large static table: prone to duplication, stale names, and inconsistent branding strings.
- String-quality issues are possible (typos, inconsistent naming conventions) and can propagate to user-visible output.
- Chunk is partial (starts/ends mid-file), so apparent anomalies may be boundary truncation, not source defects.

**Study notes**
- Treat match specificity as: exact `sv/sd` entries should override generic `dXXXX` entries.
- Families represented here span legacy Fast Ethernet to modern 25/100GbE and many platform chipsets; this file is effectively a normalization layer for PCI identity.
- When debugging identification mismatches, compare actual modalias from sysfs/udev against these pattern lines, then check whether a more specific subdevice rule exists.

### Chunk 14: `chunk-124b684e1260-00014-of-00016`

## `20-pci-vendor-model.hwdb` (chunk `124b684e1260-00014-of-00016`)

- **Purpose:** Maps PCI modalias patterns to human-readable device/chipset names via `ID_MODEL_FROM_DATABASE` for Intel hardware.
- **Chunk scope:** This segment covers a large Intel range (roughly device IDs `24C1` through `2A43`), including ICH4/ICH5/ICH6/ICH7/ICH8/ICH9 families, server chipsets, USB/SATA/SMBus/LPC bridges, audio/modem controllers, PCIe root ports, wireless (8260/8265/AX200/AX210/BE200), Omni-Path, and Optane/NVMe entries.
- **Important symbols/config:**
  - Match keys like `pci:v00008086d0000XXXX*` (Intel vendor `8086` + device ID).
  - More specific variants add subsystem qualifiers: `sv0000XXXXsd0000XXXX`.
  - Assigned property is consistently `ID_MODEL_FROM_DATABASE=...`.
- **Pattern behavior:** Generic device entries are followed by board/OEM-specific overrides (Dell/HP/Lenovo/ASUS/MSI/Fujitsu/etc.), which provide refined model strings.
- **Dependencies:** Relies on kernel-exposed PCI modalias strings and systemd hwdb processing (`systemd-hwdb` / udev hwdb lookup pipeline).
- **Integration role:** Provides normalized model labels surfaced through udev properties (useful for diagnostics, inventory, policy rules, and UI/system reporting).
- **Data quality observations:** Heavy repetition across UHCI/EHCI/SMBus/SATA families; includes virtualization-specific mappings (notably `sv00001AF4 ... QEMU Virtual Machine`), showing explicit virtual-platform support.
- **Risks:**
  - Typos or incorrect subsystem IDs can silently mislabel or fail to match.
  - Duplicate/near-duplicate entries increase maintenance burden and regression risk when updating legacy chipset names.
  - Chunk boundary artifacts are visible (starts mid-token with `ATABASE=...`, ends mid-entry at `pci:v000...`), so this view is incomplete and not syntax-authoritative by itself.
- **Study notes:**
  - For debugging, compare `udevadm info` PCI properties against expected `pci:v...` patterns from this file.
  - Validate specificity/precedence behavior against `hwdb(7)` when generic and subsystem-specific matches both exist.
  - If editing, keep generic→specific grouping intact to preserve readability and reviewability.

### Chunk 15: `chunk-124b684e1260-00015-of-00016`

### CHUNK Notes — `sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb` (`chunk-124b684e1260-00015-of-00016`)

**Purpose**
- This chunk is a PCI hardware database mapping for Intel (`v00008086`) devices.
- It assigns human-readable model names via `ID_MODEL_FROM_DATABASE` for udev/systemd consumers.

**Important symbols/configuration**
- Match keys use hwdb PCI modalias patterns, e.g. `pci:v00008086d00003A22*`.
- More specific subsystem matches (`sv...sd...`) provide board/OEM-specific labels overriding generic device names.
- Main exported property in this chunk: `ID_MODEL_FROM_DATABASE=...`.
- Coverage here is very broad: legacy chipsets (PIIX/440BX/ICH10), server fabrics (QPI/UPI/IMC/PCU), modern client PCH families (500/600/700), recent CPU/platform generations (Alder/Raptor/Meteor/Arrow/Lunar/Nova), Intel Wi‑Fi/Ethernet, and DG1/DG2/Arc GPUs.

**Dependencies**
- Consumed by `systemd-hwdb`/`udevd` hardware property resolution.
- Relies on PCI modalias strings emitted by kernel PCI enumeration.
- Effective output depends on hwdb compilation/deployment workflow (compiled database used at runtime).

**Integration role**
- Improves device naming in tools and logs that read udev properties (diagnostics, inventory, installers, desktop hardware views).
- Helps distinguish same base silicon across OEM variants via subsystem-specific entries.
- Acts as metadata glue between raw PCI IDs and user-facing hardware descriptions.

**Risks / quality concerns**
- High-volume table is typo-prone and consistency-sensitive (naming style, capitalization, generation tags).
- Some entries are generic/ambiguous (`Unknown P2SB serial controller`, repeated “Unicast Registers”), limiting troubleshooting value.
- Potential stale naming as Intel product branding evolves quickly across new generations.
- Chunk boundary truncates the final line (`pci`), so this view is incomplete by construction.

**Study notes**
- Read precedence carefully: generic `dXXXX*` lines followed by `sv/sd` refinements.
- For audits, spot-check repeated blocks (e.g., 500/600/700 series root ports, Xeon register families) for copy/paste drift.
- Track recurring functional domains: management engine (HECI/MEI), storage modes (IDE/AHCI/RAID), PCIe root-port fanout, CNVi Wi‑Fi, and accelerator blocks (GNA/IPU/NPU/QAT).

### Chunk 16: `chunk-124b684e1260-00016-of-00016`

## CHUNK `chunk-124b684e1260-00016-of-00016` (`sources/base-system/systemd/hwdb.d/20-pci-vendor-model.hwdb`)

### Purpose
Final segment of the PCI hwdb catalog mapping PCI modalias patterns to human-readable vendor/model names via `ID_VENDOR_FROM_DATABASE` and `ID_MODEL_FROM_DATABASE`.

### Important symbols/configuration
- Match keys use hwdb syntax like:
  - `pci:v00008086d00007E40*` (vendor+device wildcard)
  - `pci:v00008086d00007E40sv00008086sd00000094*` (subvendor/subdevice-specific refinement)
- Properties set:
  - `ID_VENDOR_FROM_DATABASE=...`
  - `ID_MODEL_FROM_DATABASE=...`
- This chunk is heavy on:
  - Intel platform/chipset generations (Meteor/Arrow/Lunar/Panther/Nova, etc.), storage, Wi-Fi, graphics, root ports.
  - Large vendor/model tail for many non-Intel vendors (network, RAID/HBA, capture cards, telecom, virtualization devices).

### Dependencies
- Consumed by `systemd-hwdb`/udev against kernel-exposed PCI modalias strings from sysfs.
- Downstream tools/services read resulting udev properties (for display, inventory, diagnostics).

### Integration role
- Provides stable, descriptive naming for PCI devices during device enumeration.
- Subsystem-specific entries in this chunk refine generic device names for board/OEM variants.

### Risks
- Data quality is operationally important but mostly presentation-level:
  - Stale or missing IDs cause generic/unknown names.
  - Typos/inconsistent naming can confuse diagnostics.
  - Overlapping generic/specific patterns rely on hwdb match behavior; wrong specificity can yield less precise labels.
- Frequent addition of new Intel IDs here suggests ongoing maintenance pressure for new platforms.

### Study notes
- For verification, inspect runtime properties via `udevadm info` on a PCI device path and compare with matching patterns.
- When editing, preserve pattern format and keep subsystem-specific entries adjacent to their generic parent for maintainability.
