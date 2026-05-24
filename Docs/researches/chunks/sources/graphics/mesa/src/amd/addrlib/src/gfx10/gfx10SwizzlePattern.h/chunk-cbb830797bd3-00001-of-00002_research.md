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
