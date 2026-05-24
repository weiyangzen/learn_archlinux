# Research: sources/base-system/efivar/src/linux-virtual-root.c

Source group: `group-002002-53e683c465d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/efivar/src/libefivar.abixml`
- **Purpose**: Machine-readable ABI snapshot for `libefivar.so.1` (exported symbols, symbol versions, type layouts, and referenced libc/glibc functions).
- **Important symbols/config**:  
  - Core EFI variable APIs (`efi_get_variable`, `efi_set_variable`, `efi_append_variable`, etc.).  
  - Device path builders/parsers (`efidp_make_*`, `efidp_parse_*`, `efidp_append_*`).  
  - Error/logging API (`efi_error_*`, `efi_set_verbose`, `efi_set_loglevel`).  
  - Versioned additions (`LIBEFIVAR_1.33`, `1.35`, `1.36`, `1.38`) and weak/alias symbols (`efi_guid_is_empty`, `efi_name_to_guid` aliasing).
- **Dependencies**: `libc.so.6`, dynamic loader, and many glibc calls (`open64`, `read`, `str*`, `dlopen`, `fopencookie`, etc.).
- **Integration role**: ABI compatibility contract for downstream binaries and distro packaging/ABI checks.
- **Risks**: Any symbol removal/signature/layout drift breaks consumers; weak/alias handling can hide subtle compatibility regressions.
- **Study notes**: Use with `libefivar.map.in` to correlate *what is exported* vs *which version node exposes it*.

### `sources/base-system/efivar/src/libefivar.map.in`
- **Purpose**: Linker version script defining exported API surface and symbol version lineage.
- **Important symbols/config**:  
  - Base namespace `libefivar.so.0` exports legacy core APIs + many GUID globals.  
  - Incremental version nodes (`LIBEFIVAR_0.24` … `LIBEFIVAR_1.38`) add newer APIs (`efi_get_variable_exists`, `efi_variable_alloc`, time conversion functions, etc.).  
  - `local: *;` hides everything else.
- **Dependencies**: Build/linker tooling honoring GNU-style symbol versioning.
- **Integration role**: Primary ABI stability gate; controls visibility and backward compatibility.
- **Risks**: Mis-versioning a symbol can silently break old binaries; adding exports to wrong node harms upgrade compatibility.
- **Study notes**: Cross-check map entries against `.abixml` to detect accidental export/version drift.

### `sources/base-system/efivar/src/linux-acpi-root.c`
- **Purpose**: Parser/creator for ACPI-root path segments from Linux sysfs paths.
- **Important symbols/config**: `parse_acpi_root()`, `dp_create_acpi_root()`, `acpi_root_parser` (`DEV_PROVIDES_ROOT`).
- **Dependencies**: `parse_acpi_hid_uid()`, `efidp_make_acpi_hid[_ex]()`, `strndup/strndupa`, path scanning with `sscanf/strchr`.
- **Integration role**: Produces ACPI root device-path nodes used before child bus/device nodes.
- **Risks**: Fragile path-format assumptions (colon position, prefix forms); mixed string/numeric UID/CID handling can diverge across platforms.
- **Study notes**: The code intentionally handles both compact and `ACPI`-prefixed HID strings, and chooses HID_EX when UID/CID strings exist.

### `sources/base-system/efivar/src/linux-acpi.c`
- **Purpose**: Resolve ACPI HID/UID/CID values from sysfs for a device root context.
- **Important symbols/config**: `parse_acpi_hid_uid()`, `EFIDP_EFI_PNP_ID`, HID normalization from `PcieRoot` to `PciRoot`.
- **Dependencies**: `read_sysfs_file()`, `vasprintfa()`, string parsing/scanning, `errno` (`ENOENT` paths).
- **Integration role**: Shared helper used by ACPI-root and PCI-root parsers to populate `dev->acpi_root`.
- **Risks**: Parsing behavior depends on kernel file formatting (`hid`, `uid`, `path`); UID may be numeric or string, requiring dual-path logic.
- **Study notes**: `_CID`-style compatibility workaround is explicit (forces PCI root HID for broader firmware compatibility).

### `sources/base-system/efivar/src/linux-ata.c`
- **Purpose**: Handle legacy ATA/PATA detection and ATAPI node creation.
- **Important symbols/config**: `is_pata()`, `parse_ata()`, `dp_create_ata()`, `ata_parser` (`DEV_PROVIDES_HD`).
- **Dependencies**: Driver-name heuristics, `parse_scsi_link()`, `efidp_make_atapi()`.
- **Integration role**: Converts matching Linux block path + major/minor patterns into ATA/ATAPI interface metadata.
- **Risks**: Heavy reliance on old major/minor conventions and driver naming; may miss unusual modern controller naming.
- **Study notes**: Parser first computes legacy disk/partition mapping, then requires PATA heuristics before committing interface type.

### `sources/base-system/efivar/src/linux-emmc.c`
- **Purpose**: Parse eMMC sysfs layout and emit eMMC device-path node.
- **Important symbols/config**: `parse_emmc()`, `dp_create_emmc()`, `make_part_name()`, `emmc_parser`.
- **Dependencies**: Strict `sscanf` pattern matching for `mmc_host/.../mmcblk...`, `efidp_make_emmc()`, `asprintf`.
- **Integration role**: Populates `dev->emmc_info.slot_id` and partition naming (`diskpN`) for eMMC devices.
- **Risks**: Tight path regex may fail on kernel naming variations; partition inference depends on parser match and `dev->part` pre-state.
- **Study notes**: Handles both whole-disk and partition path forms in one scan.

### `sources/base-system/efivar/src/linux-i2o.c`
- **Purpose**: Minimal I2O disk support (comment notes it may be unreliable).
- **Important symbols/config**: `parse_i2o()`, `i2o_parser` (`DEV_PROVIDES_HD`, no create fn).
- **Dependencies**: Major/minor decoding and `set_part()`.
- **Integration role**: Classifies legacy I2O block devices and partition index.
- **Risks**: No path-node creation callback (`create = NULL`), so integration likely incomplete for full EFI path emission.
- **Study notes**: Treat as legacy/low-confidence path; useful mainly for naming/classification.

### `sources/base-system/efivar/src/linux-md.c`
- **Purpose**: Support partitioned MD RAID naming/parsing.
- **Important symbols/config**: `parse_md()`, `make_part_name()`, `md_parser`.
- **Dependencies**: `sscanf("mdM/mdMpN")`, `asprintf`.
- **Integration role**: Marks interface `md` and supplies partition suffix formatting.
- **Risks**: Narrow format support (expects partitioned form); nonstandard md naming may be skipped.
- **Study notes**: Explicitly framed as limited “support”; mostly for partition name reconstruction.

### `sources/base-system/efivar/src/linux-nvme.c`
- **Purpose**: Parse NVMe paths (PCI, fabrics virtual root, nvme-subsystem) and build NVMe device-path node.
- **Important symbols/config**: `parse_nvme()`, `dp_create_nvme()`, `make_part_name()`, `nvme_parser`.
- **Dependencies**: Multiple subdir pattern probes, sysfs `eui` lookup (`read_sysfs_file`, `find_device_file`), `efidp_make_nvme()`.
- **Integration role**: Sets controller/ns IDs, optional EUI-64, partition number; used for correct NVMe EFI DP encoding.
- **Risks**: Complex parser with many branch-specific assumptions; strict EUI text parse can fail on unexpected formatting.
- **Study notes**: Gracefully supports modern virtualized NVMe topologies beyond classic PCI namespace pathing.

### `sources/base-system/efivar/src/linux-pci-root.c`
- **Purpose**: Parse PCI root bus segment and create corresponding ACPI root DP node.
- **Important symbols/config**: `parse_pci_root()`, `dp_create_pci_root()`, `pci_root_parser` (`DEV_PROVIDES_ROOT`).
- **Dependencies**: `parse_acpi_hid_uid()`, `efidp_make_acpi_hid[_ex]()`.
- **Integration role**: Bridges Linux PCI root (`pciDDDD:BB`) to EFI ACPI-root representation before child PCI nodes.
- **Risks**: Depends on ACPI metadata availability/readability in sysfs; UID string vs numeric branch impacts emitted node type.
- **Study notes**: Creation always emits ACPI HID/HID_EX, not a separate “PCI-root node” type.

### `sources/base-system/efivar/src/linux-pci.c`
- **Purpose**: Parse chained PCI device segments and emit a sequence of PCI DP nodes.
- **Important symbols/config**: `parse_pci()`, `dp_create_pci()`, `pci_parser`.
- **Dependencies**: `realloc`, `sysfs_stat`, `sysfs_readlink`, `efidp_make_pci()`.
- **Integration role**: Builds `dev->pci_dev[]` stack, including per-hop domain/bus/device/function and driver link context.
- **Risks**: Dynamic array growth and per-hop sysfs lookups are failure points; assumes predictable link layout for `class/block/.../driver`.
- **Study notes**: Captures all PCI hops, not just terminal function, which is necessary for multi-bridge paths.

### `sources/base-system/efivar/src/linux-pmem.c`
- **Purpose**: Parse NVDIMM pmem/btt devices and emit NVDIMM device-path nodes.
- **Important symbols/config**: `parse_pmem()`, `dp_create_pmem()`, env var `LIBEFIBOOT_SWIZZLE_PMEM_UUID`, `pmem_parser`.
- **Dependencies**: sysfs namespace/uuid files, `efi_str_to_guid()`, `swizzle_guid_to_uuid()`, `efidp_make_nvdimm()`.
- **Integration role**: Maps namespace + nvdimm UUIDs into two NVDIMM DP nodes and marks both root+HD provisioning.
- **Risks**: Sysfs layout assumptions are specific; UUID endianness handling is opt-in and can cause interop confusion.
- **Study notes**: One of the few parsers with behavior toggled by environment variable.

### `sources/base-system/efivar/src/linux-sas.c`
- **Purpose**: Parse SAS devices including expander topologies and derive SAS address.
- **Important symbols/config**: `parse_sas()`, `get_local_sas_address()`, `get_port_expander_sas_address()`, `dp_create_sas()`, `sas_parser`.
- **Dependencies**: `parse_scsi_link()`, sysfs probes (`sysfs_stat`, `read_sysfs_file`), `efidp_make_sas()`.
- **Integration role**: Determines whether host-local SAS or expander path and sets `sas_info` + SCSI addressing.
- **Risks**: Very topology-dependent sysfs path construction; expander cases are brittle and hard to test broadly.
- **Study notes**: Good example of defensive “return 0 if not our device” vs “-1 on parse failure after classification”.

### `sources/base-system/efivar/src/linux-sata.c`
- **Purpose**: Parse SATA/libata topology and create SATA or ATAPI DP nodes.
- **Important symbols/config**: `parse_sata()`, `sysfs_sata_get_port_info()`, `dp_create_sata()`, `sata_parser`.
- **Dependencies**: `is_pata()` gate, `readdir` over `class/ata_device`, `read_sysfs_file` for `port_no`, `efidp_make_sata/atapi`.
- **Integration role**: Resolves port, port multiplier, devno, and SCSI tuple for SATA path encoding.
- **Risks**: Parsing assumes specific libata naming (`devM.N[.O]`, `ataX/port_no`); unusual kernels/drivers may break assumptions.
- **Study notes**: Handles ATA-vs-SATA output node selection based on resolved `interface_type`.

### `sources/base-system/efivar/src/linux-scsi.c`
- **Purpose**: Shared SCSI path parser plus generic SCSI device handling.
- **Important symbols/config**: `parse_scsi_link()`, `parse_scsi()`, `dp_create_scsi()`, `scsi_parser`.
- **Dependencies**: Extensive `sscanf` path parsing, major/minor mapping, `efidp_make_scsi()`.
- **Integration role**: Foundational helper for SAS/ATA/SCSI families; extracts host/bus/device/target/lun and optional expander info.
- **Risks**: Most format-fragile parser in this set; many acceptable path variants encoded manually.
- **Study notes**: Separation between structural parse helper and concrete device classifier is a key design pattern here.

### `sources/base-system/efivar/src/linux-soc-root.c`
- **Purpose**: Parse SoC platform root prefix (`../../devices/platform/soc/...`).
- **Important symbols/config**: `parse_soc_root()`, `soc_root_parser` (`DEV_ABBREV_ONLY|DEV_PROVIDES_ROOT`).
- **Dependencies**: Simple `sscanf` prefix scan.
- **Integration role**: Root matcher to advance parse cursor for SoC-backed storage/device paths.
- **Risks**: Assumes single device-tree node segment and fixed prefix shape.
- **Study notes**: No create callback; likely used mainly to normalize parsing context.

### `sources/base-system/efivar/src/linux-virtblk.c`
- **Purpose**: Detect virtio block paths.
- **Important symbols/config**: `parse_virtblk()`, `virtblk_parser` (`DEV_PROVIDES_HD`, no create fn).
- **Dependencies**: Basic `sscanf` for `virtioX/`.
- **Integration role**: Marks interface as `virtblk`; paired with surrounding PCI/root parsers for full path context.
- **Risks**: No dedicated DP node creation here, so behavior depends on higher-level composition rules.
- **Study notes**: Designed to identify device class, not to encode virtio-specific node data.

### `sources/base-system/efivar/src/linux-virtual-root.c`
- **Purpose**: Parse virtual-root prefixes for virtualized storage trees (notably NVMe fabrics/subsystem).
- **Important symbols/config**: `parse_virtual_root()`, `virtual_root_parser` (`DEV_ABBREV_ONLY|DEV_PROVIDES_ROOT`).
- **Dependencies**: Sequential prefix probes with `sscanf`.
- **Integration role**: Advances cursor across virtual-root path components so downstream parser (e.g., NVMe) sees expected suffix.
- **Risks**: Narrow accepted roots; any new virtual hierarchy names require updates.
- **Study notes**: Intentionally “abbrev/root-only” parser, complementing concrete interface parsers rather than replacing them.

