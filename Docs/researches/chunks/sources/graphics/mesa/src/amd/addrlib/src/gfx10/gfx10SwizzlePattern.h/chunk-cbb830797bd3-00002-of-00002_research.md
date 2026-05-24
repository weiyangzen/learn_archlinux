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
