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
