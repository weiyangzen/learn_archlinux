# Research: sources/virtualization-containers/qemu/include/standard-headers/uefi/uefi.h

Source group: `group-036461-c678c0e4fd0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/include/standard-headers/uefi/uefi.h`

### Purpose
Defines a compact set of UEFI base types and HOB (Hand-Off Block) structures/constants, aligned to UEFI Spec 2.8 Errata A (noted in comments), for use by QEMU-side code that builds/parses firmware handoff data.

### Important symbols and configuration
- Core identity/type primitives:
  - `EFI_GUID`
  - `EFI_PHYSICAL_ADDRESS` (`uint64_t`)
  - `EFI_BOOT_MODE` (`uint32_t`)
  - `EFI_MEMORY_TYPE` enum (includes newer `EfiUnacceptedMemoryType`)
- HOB framing:
  - `EFI_HOB_GENERIC_HEADER`
  - HOB type constants: `EFI_HOB_TYPE_*` (`HANDOFF`, `RESOURCE_DESCRIPTOR`, `GUID_EXTENSION`, `FV/FV2/FV3`, `CPU`, `UEFI_CAPSULE`, `END_OF_HOB_LIST`, etc.)
  - `EFI_HOB_HANDOFF_TABLE_VERSION` set to `0x0009`
- HOB payload structs:
  - `EFI_HOB_HANDOFF_INFO_TABLE`
  - `EFI_HOB_RESOURCE_DESCRIPTOR`
  - `EFI_HOB_GUID_TYPE`
  - `EFI_HOB_FIRMWARE_VOLUME`, `EFI_HOB_FIRMWARE_VOLUME2`, `EFI_HOB_FIRMWARE_VOLUME3`
  - `EFI_HOB_CPU`, `EFI_HOB_MEMORY_POOL`, `EFI_HOB_UEFI_CAPSULE`
- Resource modeling:
  - Resource type constants `EFI_RESOURCE_*`
  - Attribute bitmask constants `EFI_RESOURCE_ATTRIBUTE_*`
  - Typedefs `EFI_RESOURCE_TYPE`, `EFI_RESOURCE_ATTRIBUTE_TYPE`
- Utility macro:
  - `EFI_HOB_OWNER_ZERO` for zero GUID initialization.

### Dependencies
- Requires fixed-width integer and boolean types (`uint8_t/16_t/32_t/64_t`, `bool`), so compilation depends on prior inclusion of headers such as `<stdint.h>` and `<stdbool.h>` (likely via surrounding QEMU include stack).
- No function definitions; pure ABI/layout declarations and macros.

### Integration role
- Acts as a standard header bridge between QEMU and UEFI/firmware data formats.
- Enables consistent in-memory/on-wire layout for HOB creation/consumption across firmware-facing components (e.g., machine init, confidential-computing/TDX-related flows, firmware loaders that exchange HOB lists).

### Risks and caveats
- ABI/layout sensitivity:
  - These structs represent firmware-defined binary layouts; compiler padding/alignment mismatches would break interoperability.
  - `bool ExtractedFv` in `EFI_HOB_FIRMWARE_VOLUME3` can be compiler/ABI sensitive if packing expectations differ.
- Endianness assumption is explicit (“UEFI integer is little endian”); misuse on non-little-endian serialization paths could corrupt interpretation.
- Enum/constant drift risk if newer UEFI revisions add or redefine memory/resource/HOB values and this header is not kept in sync.

### Study notes
- Verify actual consumers enforce expected structure sizes/offsets (static asserts or packed usage in adjacent code).
- Cross-check `FV3` layout and `AuthenticationStatus`/`ExtractedFv` handling with corresponding edk2 definitions when debugging boot/handoff issues.
- When tracing memory map issues, inspect mapping between `EFI_MEMORY_TYPE`, `EFI_RESOURCE_*`, and resource attributes set in produced HOBs.

