# Research: sources/graphics/mesa/src/amd/addrlib/inc/addrinterface.h

Source group: `group-020676-d3321840758e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/addrlib/inc/addrinterface.h`

**Purpose**
- Public C API contract for AMD AddrLib: creation/destruction, surface layout, address<->coord transforms, metadata layout (HTILE/CMASK/FMASK/DCC), swizzle selection, and CPU copy helpers.
- Defines three API generations in one header:
  - `Addr*` (legacy tile-mode path),
  - `Addr2*` (GFX9+ swizzle-mode path),
  - `Addr3*` (GFX12+ path with `Addr3SwizzleMode`).

**Important symbols / configuration**
- Versioning: `ADDRLIB_VERSION_MAJOR 10`, `ADDRLIB_VERSION_MINOR 6`, `ADDRLIB_VERSION`.
- Opaque handles: `ADDR_HANDLE`, `ADDR_CLIENT_HANDLE`.
- Central lifecycle: `AddrCreate`, `AddrDestroy`, with client callbacks in `ADDR_CALLBACKS` (`allocSysMem`, `freeSysMem`, `debugPrint`).
- Creation knobs:
  - `ADDR_CREATE_FLAGS` (`useTileIndex`, `useCombinedSwizzle`, compatibility/optimization flags).
  - `ADDR_REGISTER_VALUE` (register-derived ASIC config like `gbAddrConfig`, tile tables).
- Core surface compute structs/functions:
  - Legacy: `ADDR_COMPUTE_SURFACE_INFO_INPUT/OUTPUT`, `AddrComputeSurfaceInfo`, plus coord/address converters.
  - GFX9+: `ADDR2_COMPUTE_SURFACE_INFO_*`, `Addr2ComputeSurfaceInfo`.
  - GFX12+: `ADDR3_COMPUTE_SURFACE_INFO_*`, `Addr3ComputeSurfaceInfo`.
- Metadata APIs:
  - HTILE/CMASK/FMASK/DCC each have info + addr-from-coord + coord-from-addr families (legacy/Addr2, with Addr3 focused on modern surface/copy/swatch paths).
- Swizzle/meta selection helpers:
  - `Addr2GetPreferredSurfaceSetting`, `Addr2GetPossibleSwizzleModes`,
  - `Addr2/Addr3ComputePipeBankXor`, slice XOR helpers,
  - non-block-compressed view and subresource offset helpers.
- Data-model design pattern: nearly all structs begin with `size` for ABI/version safety.

**Dependencies**
- Directly depends on `addrtypes.h` for fundamental enums/types (`AddrFormat`, `AddrTileMode`, `AddrSwizzleMode`, integer typedefs, calling convention macros, return codes).
- Depends on client-provided memory/log callbacks for internal allocation and diagnostics.
- Register/tile-table fields imply upstream dependency on ASIC register discovery in driver code.

**Integration role**
- This is the boundary between Mesa AMD driver logic and addrlib layout math.
- Driver allocators/resource creation paths fill input structs, call compute APIs, then use outputs to program HW descriptors/registers and derive memory placement.
- Shader/runtime metadata handling uses returned equations/XOR/miptail offsets to keep CPU/GPU address math consistent.

**Risks / gotchas**
- ABI fragility if `size` fields are wrong or unset (`ADDR_PARAMSIZEMISMATCH` risk).
- Mixed-generation misuse (legacy `AddrTileMode` APIs vs `Addr2/Addr3` swizzle APIs) can silently produce incompatible layouts.
- Many flags are mutually constraining (`tileIndex`, `macroModeIndex`, `useCombinedSwizzle`, metadata alignment flags); invalid combos may compile but break runtime addressing.
- Heavy pointer-based outputs (`pTileInfo`, `pMipInfo`, `pStereoInfo`, equation buffers) require caller-owned storage/lifetimes.
- Naming/typing inconsistencies exist (e.g., typos like `AddrResrouceLocation`, some comments outdated), so implementation behavior should be validated against source, not comments alone.

**Study notes**
- Learn it in layers: lifecycle/config -> legacy surface path -> Addr2 swizzle path -> Addr3 deltas.
- Track repeated “input tuple” patterns (`swizzleMode/resourceType/bpp/dims/mips/samples/xor`) since they recur across surface and metadata APIs.
- When reading callsites, first identify API generation (`Addr*` vs `Addr2*` vs `Addr3*`) to avoid conceptual cross-contamination.

---

## `sources/graphics/mesa/src/amd/addrlib/inc/addrtypes.h`

**Purpose**
- Foundational type and enum header for addrlib portability and API stability.
- Defines calling conventions, fixed-width-ish integer aliases, return codes, tile/swizzle/resource/format enums, and utility macros.

**Important symbols / configuration**
- Platform/compiler portability:
  - `ADDR_CDECL`, `ADDR_STDCALL`, `ADDR_FASTCALL`, `ADDR_API`.
  - `ADDR_INLINE` behavior differs for GCC vs others.
- Core status/type system:
  - `ADDR_E_RETURNCODE` (`ADDR_OK`, `ADDR_INVALIDPARAMS`, etc.).
  - Scalar aliases (`UINT_32`, `UINT_64`, `BOOL_32`, etc.) and `ADDR_FLT_32` union.
- Layout mode vocabularies:
  - Legacy tiling: `AddrTileMode`.
  - GFX9+ swizzle: `AddrSwizzleMode`.
  - GFX12+ swizzle: `Addr3SwizzleMode`.
  - Resource kind/location: `AddrResourceType`, `AddrResrouceLocation`.
  - Auxiliary enums: `AddrSwType`, `AddrMajorMode`, `AddrPipeCfg`, `AddrTileType`, `AddrHtileBlockSize`.
- Format taxonomies:
  - Broad format enum `AddrFormat` (including BC/ASTC/ETC2 and packed forms),
  - `AddrDepthFormat`, `AddrColorFormat`, numeric/swap enums for element conversion.
- Utility constants/macros:
  - Tile index sentinel values (`TILEINDEX_INVALID`, etc.),
  - printf 64-bit format macros (`ADDR64X`, `ADDR64D`),
  - `va_copy` fallback.

**Dependencies**
- Minimal C runtime dependency (`<stdarg.h>`; `memcpy` implied by `va_copy` macro path).
- Optional Apple-specific external def path via `addrExtDef.h`.

**Integration role**
- Acts as the shared ABI dictionary between addrlib and all headers/implementations using it (especially `addrinterface.h`).
- Keeps build portability across GCC/Windows toolchains and Apple split environment.

**Risks / gotchas**
- Non-`stdint.h` custom typedefs can cause assumptions about exact widths/signedness on unusual toolchains.
- `ADDR_FASTCALL`/calling convention mismatches across caller/callee boundaries can cause hard-to-debug ABI issues.
- Enum aliases/reserved entries (e.g., `MISCDEF*`, `VAR_*` reuse) require generation-aware interpretation.
- Typo-preserved public names (`AddrResrouceLocation`) are ABI-stable but easy to misuse in wrappers/bindings.

**Study notes**
- Treat this file as the canonical glossary before reading compute implementations.
- Build a quick mapping table: legacy tile mode vs Addr2 swizzle vs Addr3 swizzle to avoid mixing semantics.
- For binding generation, preserve exact enum values and calling conventions; do not “clean up” names in ABI-facing code.

