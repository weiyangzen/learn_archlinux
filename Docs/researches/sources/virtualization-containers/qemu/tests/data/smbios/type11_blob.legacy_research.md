# Research: sources/virtualization-containers/qemu/tests/data/smbios/type11_blob.legacy

Source group: `group-036812-371db1126ba2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/data/smbios/type11_blob`

- **Purpose**: Binary SMBIOS Type 11 (OEM Strings) fixture for qtest coverage of `-smbios file=...` in non-legacy flow.
- **Important symbols/configuration**:
  - Bytes: `0B 05 00 B0 01 54 45 53 54 00 00` (11 bytes).
  - Decodes as:
    - `0B` = SMBIOS type 11
    - `05` = formatted section length
    - `00 B0` = handle (`0xB000`, little-endian)
    - `01` = string count
    - `"TEST\0\0"` = one OEM string plus SMBIOS double-NUL terminator.
- **Dependencies**:
  - Consumed by [`tests/qtest/bios-tables-test.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qtest/bios-tables-test.c) in `test_acpi_pc_smbios_blob` via `-smbios file=tests/data/smbios/type11_blob`.
  - Parsed by [`hw/smbios/smbios.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/smbios/smbios.c), where file blobs expect standard SMBIOS double `\0` terminator.
  - Struct shape aligns with [`include/hw/firmware/smbios.h`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/include/hw/firmware/smbios.h) `struct smbios_type_11`.
- **Integration role**: Validates that QEMU accepts and carries a prebuilt type-11 table blob into generated SMBIOS tables (explicitly in 32-bit entry-point test path).
- **Risks**:
  - Opaque binary is easy to corrupt with text editors/newline conversion.
  - Any accidental change to terminator bytes can break SMBIOS table walking/validation.
- **Study notes**:
  - This fixture is the canonical “normal” counterpart to `.legacy`; the only payload difference is terminal NUL handling.
  - Use `xxd -g1` when reviewing; do not trust rendered text for control bytes.

### FILE: `sources/virtualization-containers/qemu/tests/data/smbios/type11_blob.legacy`

- **Purpose**: Legacy-mode variant of the same SMBIOS Type 11 fixture, used to test legacy BIOS SMBIOS entry construction behavior.
- **Important symbols/configuration**:
  - Bytes: `0B 05 00 B0 01 54 45 53 54 00` (10 bytes).
  - Same header/count/string content as above, but ends with single NUL (`"TEST\0"`), not double NUL.
- **Dependencies**:
  - Consumed by [`tests/qtest/bios-tables-test.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tests/qtest/bios-tables-test.c) in `test_acpi_isapc_smbios_legacy`.
  - Legacy pipeline in [`hw/smbios/smbios_legacy.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/smbios/smbios_legacy.c) uses stored blob sizes to rebuild legacy SMBIOS entries.
  - Behavior is explicitly documented in [`hw/smbios/smbios.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/hw/smbios/smbios.c): in legacy mode, second `\0` is implicit/inserted by BIOS.
- **Integration role**: Regression guard for legacy SMBIOS handling differences on `isapc` (`smbios_legacy_mode` path), including coexistence with other SMBIOS options in the same test.
- **Risks**:
  - If reused outside legacy mode, missing second NUL may violate normal SMBIOS blob expectations.
  - Binary-size sensitivity in legacy assembly means even 1-byte drift changes semantics.
- **Study notes**:
  - This file intentionally differs from `type11_blob` by exactly one trailing byte; that delta is the whole test objective.
  - Do not “normalize” these two files to match; difference is required for coverage.

