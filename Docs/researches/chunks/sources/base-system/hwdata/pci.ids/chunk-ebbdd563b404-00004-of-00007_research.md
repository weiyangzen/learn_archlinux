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
