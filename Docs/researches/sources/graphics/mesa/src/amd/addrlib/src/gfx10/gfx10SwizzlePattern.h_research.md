# Research: sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10SwizzlePattern.h

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10SwizzlePattern.h`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10SwizzlePattern.h/chunk-cbb830797bd3-00001-of-00002_research.md` |
| 2 | 262144-504619 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/addrlib/src/gfx10/gfx10SwizzlePattern.h/chunk-cbb830797bd3-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cbb830797bd3-00001-of-00002`

### Chunk Notes: `gfx10SwizzlePattern.h` (bytes 0–262144, partial)

- **Purpose**
  - This chunk is a large **data table header** for GFX10 swizzle selection in AMD AddrLib (`Addr::V2`), not algorithmic code.
  - It encodes precomputed `ADDR_SW_PATINFO` entries for many swizzle modes (e.g., `SW_256_*`, `SW_4K_*`, `SW_64K_*`, `SW_VAR_*`) across hardware/topology variants.

- **Important symbols/config**
  - Header guard: `__GFX10_SWIZZLE_PATTERN_H__`.
  - Namespace: `Addr::V2`.
  - Core symbol type: `ADDR_SW_PATINFO` (defined elsewhere).
  - Main constant arrays follow naming pattern:
    - `GFX10_SW_<tile/mode>_PATINFO`
    - `..._RBPLUS_PATINFO` for RB+ paths
    - AA-specialized sets like `_R_X_1xaa/_2xaa/_4xaa/_8xaa`, `_Z_X_*`.
  - Comments show intended index dimensions: **pipe count**, **bpe**, mode, and on RB+ entries also **PKR count ranges**.

- **Dependencies**
  - Hard dependency on `ADDR_SW_PATINFO` definition and any consumer that assumes row ordering/index mapping.
  - Hardware assumptions are embedded in comments and table design (`Navi1x`, `RbPlus`, PKR topology).

- **Integration role**
  - These arrays are lookup sources for swizzle/address computation in GFX10 address library flows.
  - Likely consumed by mode-selection/indexing logic in adjacent `.cpp` files; correctness depends on strict row order and table completeness.

- **Risks**
  - Extremely high copy/paste and indexing risk (thousands of numeric literals).
  - Weak self-documentation of the 5 numeric fields; semantic mistakes are hard to detect in review.
  - Ordering appears contract-driven (pipe/bpe/PKR permutations); any consumer/table mismatch can silently corrupt addressing.
  - Chunk ends mid-array (`GFX10_SW_VAR_R_X_2xaa_RBPLUS_PATINFO`), so this is an incomplete view; conclusions about final completeness must wait for chunk 2.

- **Study notes**
  - Useful reading strategy:
    1. Decode consumer index formula first (how pipe/bpe/pkr maps to row).
    2. Treat naming as grammar: size (`256/4K/64K/VAR`) + class (`S/D/R/Z/S3`) + modifiers (`X/T/D3`) + AA + RBPLUS.
    3. Compare baseline vs `_RBPLUS_` arrays to isolate topology-specific deltas.
  - Repeated rows across many pipe counts are intentional in some families; do not “dedupe” without checking consumer indexing contracts.

### Chunk 2: `chunk-cbb830797bd3-00002-of-00002`

## CHUNK Notes: `gfx10SwizzlePattern.h` (chunk-cbb830797bd3-00002-of-00002)

### Purpose
This chunk is the large, generated lookup-data tail of GFX10 swizzle/address logic for AMD addrlib. It encodes how surface/metadata bits are permuted for different GPU topology and format cases, especially `RbPlus` paths and variable-AA modes.

### Important symbols and configuration
- `ADDR_SW_PATINFO` tables:
  - `GFX10_SW_VAR_R_X_*xaa_RBPLUS_PATINFO`
  - `GFX10_SW_VAR_Z_X_*xaa_RBPLUS_PATINFO`
- These rows map `(swizzle class, bpe, pipes, PKRs, aa)` to pattern IDs and helper IDs (comments document case matrix).
- Pattern expression tables:
  - `GFX10_SW_PATTERN_NIBBLE01`, `GFX10_SW_PATTERN_NIBBLE2`, `GFX10_SW_PATTERN_NIBBLE3`, `GFX10_SW_PATTERN_NIBBLE4`
- Entries are symbolic formulas over `Xn/Yn/Zn/Sn` (and XOR combinations) used to build address bit mapping.
- Pattern index selectors (`UINT_8`):
  - `GFX10_DCC_64K_R_X_PATIDX`, `GFX10_HTILE_PATIDX`, `GFX10_CMASK_64K_PATIDX` (Navi1x)
  - `*_RBPLUS_PATIDX` and `CMASK_VAR_RBPLUS_PATIDX` for RB+ PKR-aware selection.
- Concrete swizzle pattern payloads:
  - `GFX10_DCC_64K_R_X_SW_PATTERN`
  - `GFX10_HTILE_SW_PATTERN`
  - `GFX10_CMASK_SW_PATTERN`

### Dependencies
- Relies on earlier definitions/types/macros in the same header/module:
  - `ADDR_SW_PATINFO`, `UINT_8`, `UINT_64`
  - symbolic bit tokens (`X*`, `Y*`, `Z*`, `S*`)
- Consumed by GFX10 addrlib swizzle/address-selection code (not shown in this chunk).

### Integration role
This is effectively the hardware policy database. Runtime code likely:
1. Classifies resource (DCC/HTILE/CMASK, 64K/VAR, R/X/Z mode, AA, UA/PA, RB+ vs non-RB+, pipes/PKRs/bpe).
2. Uses `*_PATIDX` to choose a pattern index.
3. Uses corresponding `*_SW_PATTERN` / nibble tables / `*_PATINFO` row to compute final address-bit swizzle.

### Risks
- High fragility: any wrong constant/index silently corrupts tiling/compression layout.
- Cross-table coupling risk: `PATIDX` values must stay aligned with `*_SW_PATTERN` row order.
- Maintainability risk: extremely dense static data is hard to review manually.
- Hardware-specific assumptions (pipes/PKRs/RB+) make portability and future ASIC updates error-prone.

### Study notes
- Treat comments as the primary key schema (`pipes`, `PKRs`, `bpe`, `xaa`, `ua/pa`, block type).
- Start tracing from a real case via `*_PATIDX`, then resolve into the target `*_SW_PATTERN` row.
- Use nibble tables as reusable formula blocks; many higher-level rows are compositions of these symbolic XOR patterns.
- This chunk appears to be the closing data section of the file (`} // Addr`, include guard end).
