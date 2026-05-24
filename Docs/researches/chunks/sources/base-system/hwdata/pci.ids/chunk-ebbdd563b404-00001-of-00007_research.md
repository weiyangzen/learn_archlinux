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
