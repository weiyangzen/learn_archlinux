# Research: sources/virtualization-containers/qemu/tests/uefi-test-tools/UefiTestToolsPkg/BiosTablesTest/BiosTablesTest.inf

Source group: `group-036989-e96143eb0c69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/tests/uefi-test-tools/UefiTestToolsPkg/BiosTablesTest/BiosTablesTest.c`

**Purpose**
- UEFI test app that allocates a `BIOS_TABLES_TEST` struct in guest RAM, fills it with discovered ACPI/SMBIOS table pointers, then writes an inverted GUID signature as a “ready/valid” marker for external discovery (likely by QEMU test/hypervisor-side tooling).

**Important symbols / behavior**
- `BiosTablesTestMain(...)`: entrypoint.
- `WaitForExitKeyPress()`: blocks on `ConIn->WaitForKey` to avoid busy looping and keep output visible.
- `AllocateAlignedPages(..., SIZE_1MB)`: ensures 1MB alignment of the structure location.
- GUID scan over `gST->ConfigurationTable` for:
  - `gEfiAcpi10TableGuid` → `Rsdp10`
  - `gEfiAcpi20TableGuid` → `Rsdp20`
  - `gEfiSmbiosTableGuid` → `Smbios21`
  - `gEfiSmbios3TableGuid` → `Smbios30`
- Write ordering pattern:
  1. Write pointer fields.
  2. `MemoryFence()`.
  3. Write `InverseSignatureGuid` as bitwise inverse of `gBiosTablesTestGuid`.
- Logs discovered addresses with `AsciiPrint`.

**Dependencies**
- UEFI globals/services: `gST`, `gBS`, console input protocol.
- Libraries: BaseLib (`MemoryFence`), BaseMemoryLib, MemoryAllocationLib, UefiBootServicesTableLib, UefiLib.
- GUID definitions from ACPI/SMBIOS and project-specific `gBiosTablesTestGuid`.

**Integration role**
- Producer side of a guest-memory signaling contract used by test infrastructure: host/test harness can scan RAM for the inverted signature, then trust nearby fields to locate ACPI/SMBIOS anchors.

**Risks / edge cases**
- No explicit free of allocated pages (acceptable for short-lived test app, but leaks until handoff/reboot).
- If console input is unavailable, wait is skipped; timing-sensitive host scan may get less dwell time.
- Pointer publication assumes host/tool understands memory layout and inversion protocol exactly.
- Uses `volatile` for shared-visibility intent, but cross-agent synchronization fundamentally relies on the fence + out-of-band scan behavior.

**Study notes**
- Inverted-GUID marker is a deliberate anti-collision/ready marker pattern.
- The loop stops early once all four tables are found or table list ends.
- Return semantics are tuned for UEFI boot-manager behavior (error vs success affects next boot-manager action).

---

### FILE: `sources/virtualization-containers/qemu/tests/uefi-test-tools/UefiTestToolsPkg/BiosTablesTest/BiosTablesTest.inf`

**Purpose**
- EDK II module definition for building `BiosTablesTest` as a UEFI application.

**Important configuration**
- `MODULE_TYPE = UEFI_APPLICATION`
- `ENTRY_POINT = BiosTablesTestMain`
- `BASE_NAME = BiosTablesTest`
- `FILE_GUID = 87f00433-3b7c-45c3-ae78-a56495bd4e62`
- `UEFI_SPECIFICATION_VERSION = 2.31`

**Dependencies declared**
- Source: `BiosTablesTest.c`
- Library classes: `BaseLib`, `BaseMemoryLib`, `MemoryAllocationLib`, `UefiApplicationEntryPoint`, `UefiBootServicesTableLib`, `UefiLib`
- GUIDs: `gBiosTablesTestGuid`, ACPI 1.0/2.0 table GUIDs, SMBIOS 2.x/3.x GUIDs
- Packages: `MdePkg`, `UefiTestToolsPkg`

**Integration role**
- Encodes the build/link contract so the test app gets UEFI entrypoint glue and required GUID/library resolution in the broader `UefiTestToolsPkg` test suite.

**Risks / maintenance notes**
- If GUID/package declarations drift from code usage, build breaks or runtime table discovery fails.
- Spec version and module type are strict for firmware-test portability; changes should be intentional and cross-validated with test harness expectations.

