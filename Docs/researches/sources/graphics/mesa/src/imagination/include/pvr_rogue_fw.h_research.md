# Research: sources/graphics/mesa/src/imagination/include/pvr_rogue_fw.h

Source group: `group-021433-b77d243d96f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/include/pvr_rogue_fw.h`

- **Purpose**: Minimal firmware-facing contract header for the Imagination (Rogue) Mesa driver side; currently exposes a single firmware-related constant needed by driver code.
- **Important symbols/configuration**:
  - `ROGUE_NUM_RTDATAS 2U`: compile-time assumption for number of Render Target Datas per Render Target Dataset.
  - Header comment states this is derived from `rgx_fwif_shared.h` / `rgx_fwif_client.h` concepts.
- **Dependencies**: No includes; standalone macro definition guarded by `PVR_ROGUE_FW_H`.
- **Integration role**:
  - Acts as a local compatibility shim where firmware interface data is not dynamically queried.
  - Intended to be consumed by driver paths that size or index RT dataset structures.
- **Risks**:
  - The in-file `FIXME` explicitly flags this as potentially wrong across BVNC/firmware variants.
  - Hardcoding may cause subtle runtime mismatches (layout/count assumptions) if firmware differs from `2U`.
  - Missing winsys/KM query path creates technical debt and portability risk.
- **Study notes**:
  - Track all users of `ROGUE_NUM_RTDATAS` to assess blast radius.
  - Verify whether any platform path already has authoritative RTDATA count metadata.
  - Future refactor target: replace macro with queried capability from winsys/firmware interface.

## `sources/graphics/mesa/src/imagination/include/pvr_types.h`

- **Purpose**: Core shared type/util header for basic units and device virtual address representation in the Imagination driver.
- **Important symbols/configuration**:
  - `PVR_DW_TO_BYTES(_value)`: explicit dword→byte conversion (`* 4`) used for code/data sizes.
  - `typedef struct pvr_dev_addr { uint64_t addr; } pvr_dev_addr_t;`
  - Address helper macros:
    - `PVR_DEV_ADDR(addr_)`
    - `PVR_DEV_ADDR_OFFSET(base, offset)`
    - `PVR_DEV_ADDR_INVALID` (`0`)
  - `PVR_DEV_ADDR_FMT "0x%010" PRIx64`: format string for logging/printing dev VAs.
  - Commented assumption: currently supported devices use **40-bit VA space**.
- **Dependencies**:
  - Standard integer headers: `<inttypes.h>`, `<stdint.h>`.
  - Uses `PRIx64` for portable formatting.
- **Integration role**:
  - Provides ubiquitous low-level primitives likely shared across command building, buffer management, and debug output.
  - Encourages type-safe-ish handling of device addresses via wrapper struct instead of raw `uint64_t`.
- **Risks**:
  - `PVR_DW_TO_BYTES` has no overflow/type safety checks; caller must ensure width/range.
  - `PVR_DEV_ADDR_OFFSET` does plain addition with no bounds/overflow guard.
  - `PVR_DEV_ADDR_INVALID == 0` assumes zero is always invalid in all contexts.
  - Fixed `0x%010` width bakes in 40-bit display expectation; may misrepresent future wider VA hardware.
- **Study notes**:
  - Inspect callsites for arithmetic on `pvr_dev_addr_t` to confirm overflow handling conventions.
  - Check whether any code compares against `PVR_DEV_ADDR_INVALID` where zero could be valid.
  - If hardware support expands, update both VA assumptions and formatting macros coherently.

