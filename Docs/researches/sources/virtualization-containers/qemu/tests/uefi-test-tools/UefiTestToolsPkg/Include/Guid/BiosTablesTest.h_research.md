# Research: sources/virtualization-containers/qemu/tests/uefi-test-tools/UefiTestToolsPkg/Include/Guid/BiosTablesTest.h

Source group: `group-036990-354d8d5a73b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/uefi-test-tools/UefiTestToolsPkg/Include/Guid/BiosTablesTest.h`

**Purpose**
- Defines a UEFI-facing contract (`BIOS_TABLES_TEST`) for exposing guest ACPI/SMBIOS entry-point physical addresses to a hypervisor test harness.
- Intended strictly for development/unit-test workflows (explicitly not for production).

**Important symbols / configuration**
- `BIOS_TABLES_TEST_GUID`: canonical GUID constant.
- `extern EFI_GUID gBiosTablesTestGuid;`: runtime GUID symbol used to populate the structure signature.
- `BIOS_TABLES_TEST` (packed):
  - `InverseSignatureGuid`: bitwise-inverted `gBiosTablesTestGuid` written at offset 0; hypervisor scans 1MB boundaries for this marker.
  - `Rsdp10`, `Rsdp20`: ACPI RSDP physical addresses (ACPI 1.0 vs 2.0+), each independently nullable (`0`).
  - `Smbios21`, `Smbios30`: SMBIOS entry-point physical addresses (32-bit vs 64-bit), each independently nullable.
- Layout requirements:
  - Must be allocated in **Boot Services Data** memory.
  - Must be **1MB aligned**.
  - `#pragma pack(1)` ensures exact byte layout with no padding.

**Dependencies**
- `#include <Uefi/UefiBaseType.h>` for `EFI_GUID` and `EFI_PHYSICAL_ADDRESS`.
- Implicit dependency on producer code that allocates/fills this struct and consumer hypervisor code that scans guest RAM.

**Integration role**
- Acts as a low-level ABI between UEFI test tooling and QEMU/hypervisor-side ACPI/SMBIOS validators.
- Hypervisor algorithm (per comments): scan guest RAM at MB boundaries, match inverted GUID at offset 0, then read address fields and run table checks.

**Risks / pitfalls**
- Misalignment or wrong memory type breaks discoverability.
- `pack(1)` + cross-language readers require strict parsing discipline.
- Endianness assumptions are critical (`EFI_GUID` representation called out as little-endian).
- Null address fields are valid and must not be treated as failure unconditionally.
- Feature leakage into production builds could expose internal test surface and confuse memory analysis.

**Study notes**
- This header is an interface spec, not implementation; behavior such as GUID inversion and struct publication occurs elsewhere.
- For deeper tracing, next useful targets are:
  - source defining `gBiosTablesTestGuid`
  - code that allocates/populates `BIOS_TABLES_TEST`
  - hypervisor-side scanner/parser that consumes it.

