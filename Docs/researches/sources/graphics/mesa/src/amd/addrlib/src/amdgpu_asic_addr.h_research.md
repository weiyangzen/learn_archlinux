# Research: sources/graphics/mesa/src/amd/addrlib/src/amdgpu_asic_addr.h

Source group: `group-020677-2d34a15dfaae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/addrinterface.cpp`

**Purpose**
- C-style API shim for AddrLib: creates/destroys library handles and forwards all public address/tiling/metadata queries to backend implementations (`V1::Lib`, `V2::Lib`, `V3::Lib`, or base `Lib`).

**Important symbols/configuration**
- Lifecycle/API entry points: `AddrCreate`, `AddrDestroy`, `AddrGetVersion`, `AddrGetInterfaceVersion`.
- Versioned compute families: `Addr*` (v1), `Addr2*` (v2), `Addr3*` (v3) for surface, HTile, CMask, FMask, DCC, swizzle/xor utilities.
- Shared wrapper pattern: `GetLib(hLib)` -> null-check -> delegate method -> return `ADDR_E_RETURNCODE`.
- Debug behavior: many functions end with `ADDR_RESET_DEBUG_PRINTERS()`.

**Dependencies**
- Headers: `addrinterface.h`, `addrlib1.h`, `addrlib2.h`, `addrlib3.h`, `addrcommon.h`.
- Runtime dependency on internal class hierarchies and per-generation implementations.

**Integration role**
- This is the ABI boundary between external users (driver/runtime code) and internal C++ layout logic.
- Centralizes cross-version dispatch without exposing backend class details to callers.

**Risks / sharp edges**
- Inconsistent null-handle behavior:
  - Most wrappers return `ADDR_ERROR` when `GetLib` fails.
  - `Addr3ComputeSurfaceInfo` and `Addr3GetPossibleSwizzleModes` initialize to `ADDR_OK` and do not set error on null `pLib`.
- Inconsistent debug reset usage:
  - Some copy helpers (`Addr2/3CopyMemToSurface`, `Addr2/3CopySurfaceToMem`) do not call `ADDR_RESET_DEBUG_PRINTERS()`, unlike most others.
- Wrapper-only file: correctness depends heavily on backend contracts; weak validation here means bad inputs are mostly deferred downstream.

**Study notes**
- Next best follow-up is backend method implementations in `addrlib1/2/3` to verify semantic differences across API generations.
- Validate whether `Addr3*` null-handle behavior is intentional ABI policy or an inconsistency.

---

## FILE: `sources/graphics/mesa/src/amd/addrlib/src/amdgpu_asic_addr.h`

**Purpose**
- Preprocessor taxonomy for AMD GPU identification: vendor checks, family IDs, revision ranges, and convenience predicates used to map hardware to architecture buckets.

**Important symbols/configuration**
- Vendor IDs/macros: `ATI_VENDOR_ID`, `AMD_VENDOR_ID`, `AMDGPU_VENDOR_IS_AMD`.
- Family constants: `FAMILY_*` (TN/SI/CI/.../NV4/GFX1170/etc.).
- Revision ranges: `AMDGPU_<ASIC>_RANGE` pairs (`min,max`, half-open).
- Range helpers: `AMDGPU_RANGE_HELPER`, variadic `AMDGPU_IN_RANGE`.
- Classifier macros: `ASICREV_IS_*`, `FAMILY_IS_*`.

**Dependencies**
- No includes; pure macro header.
- Consumed by code that interprets PCI family/revision IDs and selects AddrLib behavior paths.

**Integration role**
- Acts as shared hardware-identification policy for address library setup and generation-specific logic selection.

**Risks / sharp edges**
- Macro drift/maintenance risk: large list, easy to miss updates for new silicon.
- Potentially stale/undefined helpers in this file (`FAMILY_IS_POLARIS`, `FAMILY_IS_GFX12`) depend on `FAMILY_POLARIS` / `FAMILY_GFX12` symbols that are not defined here.
- Range-based classification can hide overlap/gap errors; correctness relies on consistent `min <= rev < max` assumptions.

**Study notes**
- Cross-check call sites that use `FAMILY_IS_*`/`ASICREV_IS_*` to confirm no dead macros and no conflicting ASIC matches.
- When adding new ASICs, update both family IDs and revision-range macros together to avoid partial classification.

