# Research: sources/virtualization-containers/qemu/include/hw/firmware/smbios.h

Source group: `group-036382-73e04ac4cfc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/hw/firmware/smbios.h`

**Purpose**
- Declares QEMU’s SMBIOS data model and builder interfaces for generating guest-visible SMBIOS tables and entry points.
- Encodes SMBIOS spec structures (types 0/1/2/3/4/8/9/11/16/17/19/32/41/127) plus 2.1 and 3.0 entry-point formats, with packed layout for binary emission.

**Important symbols / configuration**
- Global user-supplied blob state:
  - `extern uint8_t *usr_blobs;`
  - `extern GArray *usr_blobs_sizes;`
- Default identity/config objects:
  - `smbios_type0_t smbios_type0` (BIOS vendor/version/date, UEFI/VM flags, optional major/minor override).
  - `smbios_type1_t smbios_type1` (system manufacturer/product/version/serial/SKU/family; UUID handled elsewhere).
- Type tracking bitmaps:
  - `SMBIOS_MAX_TYPE` = `127`
  - `smbios_have_binfile_bitmap`, `smbios_have_fields_bitmap` for per-type presence bookkeeping.
- Layout helper:
  - `offsetofend(TYPE, MEMBER)` used to derive versioned struct lengths.
- Version-specific Type 4 lengths:
  - `SMBIOS_TYPE_4_LEN_V28`, `SMBIOS_TYPE_4_LEN_V30` (controls emitted record size by SMBIOS version capabilities).
- Packed binary structs:
  - `QEMU_PACKED` on all emitted on-wire structures to match spec byte layout exactly.
- Public APIs:
  - Validation/build path: `smbios_validate_table`, `smbios_entry_add`, `smbios_get_table_legacy`, `smbios_get_tables`.
  - Defaults/CPU hooks: `smbios_set_cpuid`, `smbios_set_defaults`, `smbios_set_default_processor_family`.
  - User blob size tracking: `smbios_add_usr_blob_size`.

**Dependencies**
- `qapi/qapi-types-machine.h` for `MachineState`, `SmbiosEntryPointType`.
- `qemu/bitmap.h` for `DECLARE_BITMAP`.
- QEMU core types/macros not defined here but required by prototypes/layout:
  - `QemuOpts`, `Error`, `QEMU_PACKED`, `sizeof_field`, `GArray`.

**Integration role**
- Serves as the contract between SMBIOS command-line/config parsing, machine initialization, and firmware table emission.
- `smbios_get_tables(...)` is the main integration point: consumes machine state and physical memory area descriptors (`smbios_phys_mem_area`) to produce both SMBIOS structure table bytes and entry-point anchor bytes for firmware/guest handoff.
- Supports both legacy 32-bit (`2.1`) and 64-bit (`3.0`) entry-point generation policies.

**Risks / correctness sensitivities**
- Binary layout fragility: any struct field/order/packing mistake breaks guest SMBIOS parsing.
- Version gating risk: incorrect type-length selection (notably Type 4 v2.8 vs v3.0 fields) can create malformed records.
- Address-size constraints: SMBIOS 2.1 table address must remain below 4GB; mismatch with selected entry-point type is hazardous.
- Endianness/detail pitfalls: UUID encoding explicitly requires little-endian for `time_*` fields.
- Global mutable state (`usr_blobs`, default type structs, bitmaps) implies ordering and consistency risks during option parsing/building.

**Study notes**
- Follow implementation of `smbios_get_tables` and `smbios_validate_table` first; they define actual assembly/validation logic behind this ABI.
- Trace where `smbios_entry_add` maps CLI/QemuOpts into `smbios_have_*` bitmaps and type payloads.
- Cross-check emitted struct lengths against SMBIOS spec revisions when modifying any type struct or adding fields.

