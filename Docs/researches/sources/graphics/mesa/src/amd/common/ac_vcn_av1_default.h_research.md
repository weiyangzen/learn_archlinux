# Research: sources/graphics/mesa/src/amd/common/ac_vcn_av1_default.h

Source group: `group-020702-05d9b70c4c72`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/common/ac_vcn_av1_default.h`

**Purpose**
- Defines AV1 probability model defaults and context layout used by AMD VCN decode/encode paths in Mesa.
- Acts as a hardware-facing constants/data header: enums, context counts, packed frame-context structs, and large static default CDF tables.

**Important symbols / configuration**
- Core sizing/context macros: `TXB_SKIP_CONTEXTS`, `EOB_COEF_CONTEXTS(_VCN4)`, `SIG_COEF_CONTEXTS*`, `LEVEL_CONTEXTS`, `CDF_SIZE(x)`, `AOM_CDF*`.
- AV1 domain enums: transform/block sizes, prediction modes, partition/filter/motion/restoration types.
- Two major ABI-like structs:
  - `rvcn_av1_vcn4_frame_context_t` (VCN4-specific dimensions, reserve fields).
  - `rvcn_av1_frame_context_t` (general/non-VCN4 layout).
- Default model data:
  - Motion vector context (`default_nmv_context`).
  - Many `default_*_cdf` tables (intra/inter mode decisions, partitions, tx, coeffs, palette, restoration, segmentation, etc.).
  - `gaussian_sequence[2048]` (noise/random sequence used by AV1 film-grain style logic paths).

**Dependencies**
- Uses external helper macros/types not defined here: `CLAMP`, `MIN2`, `MAX2`, fixed-width ints (`uint16_t`, `int32_t`).
- Depends on inclusion order for some identifiers/macros if not locally defined (notably suspicious references below).
- Tied to AV1 bitstream semantics and AMD VCN firmware/hardware expectations.

**Integration role**
- Central “default state” source for initializing/refreshing AV1 frame context buffers sent to or mirrored with VCN hardware.
- Shared contract between software probability updates and hardware-decoding context memory layout; reserve fields strongly suggest strict binary layout requirements.

**Risks / sharp edges**
- Very high fragility: changing enum order, context counts, or struct field order can silently break HW ABI.
- Large literal tables are hard to review; copy/edit errors are easy.
- Potential compile/integration hazards visible in this header:
  - `TOTAL_COMP_REFS` uses `TOTAL_UNIDIR_COMP_REFS`, but only `UNIDIR_COMP_REFS` is defined here.
  - `MODE_CTX_REF_FRAMES` uses `REF_FRAMES`, while this file defines `AV1_REF_FRAMES`.
- VCN4 vs non-VCN4 divergence (`*_VCN4`, different ext-tx set counts) can cause subtle mismatch if wrong struct/table is selected.

**Study notes**
- First map macro dimensions to each struct field to understand memory footprint/ABI.
- Track the `AOM_CDF*` construction pattern; nearly all defaults derive from these inverse-CDF macros.
- Compare VCN4/non-VCN4 structs side-by-side before touching any context-related code.
- If debugging decode drift, focus on coefficient CDF groups (`coeff_base*`, `coeff_br*`, `eob_*`) and mode CDF families (`*_mode_cdf`).

