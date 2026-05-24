# Research: sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c/chunk-502481c22368-00001-of-00002_research.md` |
| 2 | 262144-433517 | `Docs/researches/chunks/sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c/chunk-502481c22368-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-502481c22368-00001-of-00002`

## CHUNK Notes: `sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c` (bytes 0–262144)

- **Purpose:** This chunk is a test-data builder for AMD VPE color pipeline validation (explicit comment: “facilitate fpga testing with test 3d lut values”). It hardcodes known LUT/PWL payloads rather than computing them at runtime.
- **Key symbols (visible):**  
  `hdr_mult_sdr` (`fixed31_32`, value `2^16`), `build_test_shaper_sdr(struct transfer_func*)`, `build_test_post1dlut_sdr(struct transfer_func*)`, and the start of `tetra_ident_3dlut` (`struct tetrahedral_17x17x17`).
- **Configuration encoded in data:**  
  `build_test_shaper_sdr` sets `type=TF_TYPE_HWPWL`, `tf=TRANSFER_FUNC_SRGB` (comment says effectively gamma 2.2 but enum reused), `sdr_ref_white_level=80`, `hw_points_num=256`, then fills dense `arr_curve_points`, `arr_points`, `corner_points`, and `rgb_resulted` tables with fixed register-level values.
- **Post-1D LUT behavior (visible):**  
  `build_test_post1dlut_sdr` sets `type=TF_TYPE_DISTRIBUTED_POINTS`, initializes large `tf_pts` arrays. Pattern includes long zero regions, a rising curve, saturation at `4294967296` (`2^32`), then trailing zeros; likely crafted to stress boundary/quantization behavior. Ends with `end_exponent=0` and `x_point_at_y1_* = 1`.
- **Dependencies:**  
  Depends on types/enums/macros from `color_test_values.h` (and transitively VPE color structs), plus C runtime `memset`. No algorithmic dependencies are visible; behavior is table-driven.
- **Integration role:**  
  Supplies deterministic transfer-function and LUT fixtures for lower-level color hardware programming/tests (likely FPGA bring-up or validation paths), not dynamic color-management logic.
- **Risks / fragility:**  
  Extremely large manual initializers are error-prone and hard to review. Potential signed/unsigned encoding hazards are visible (e.g., `delta_* = 4294951143` in `rgb_resulted[224]`, likely wrap/encoded negative delta). Any struct layout change can silently invalidate constants.
- **Chunk limitations / next study steps:**  
  This chunk ends mid-`tetra_ident_3dlut` initializer, so consumers and full table semantics are not visible yet. Next: inspect remaining chunk for function(s) returning/loading `tetra_ident_3dlut`, verify array bounds vs struct definitions, and confirm numeric field widths/signedness in `color_test_values.h`.

### Chunk 2: `chunk-502481c22368-00002-of-00002`

## `sources/graphics/mesa/src/amd/vpelib/src/core/color_test_values.c` (chunk `chunk-502481c22368-00002-of-00002`)

### Purpose
This chunk is dominated by embedded 3D LUT test data and the constructor helper `build_test_3dlut(...)`. It provides predefined tetrahedral 17×17×17 LUT content for test scenarios, then copies one into a runtime `vpe_3dlut`.

### Important symbols / configuration
- `static const struct tetrahedral_17x17x17 tetra_sce_3dlut`
  - Contains large hardcoded LUT entries (`// lut0` … `// lut3`).
  - Value domain is 12-bit style (`0..4095`), matching later `use_12bits = 1`.
- (Earlier table tail visible in chunk): identity-style LUT data (`tetra_ident_3dlut`) appears to be completed before `tetra_sce_3dlut`.
- `bool build_test_3dlut(enum test3d_type type, struct vpe_3dlut *lut3d)`
  - Null-checks `lut3d`.
  - Selects source table by `type`:
    - `lut3d_identity` → `tetra_ident_3dlut`
    - `lut3d_sce` → `tetra_sce_3dlut`
  - Uses `memcpy` into `lut3d->lut_3d`.
  - Sets:
    - `lut3d->lut_3d.use_12bits = 1`
    - `lut3d->hdr_multiplier = hdr_mult_sdr`
    - `lut3d->state.bits.initialized = 1`

### Dependencies
- C runtime: `memcpy`.
- Local types/constants (defined elsewhere): `enum test3d_type`, `struct vpe_3dlut`, `struct tetrahedral_17x17x17`, `lut3d_identity`, `lut3d_sce`, `hdr_mult_sdr`.

### Integration role
Acts as a deterministic fixture generator for color pipeline testing/debugging in AMD VPE code: callers request a known LUT profile and receive a fully initialized `vpe_3dlut`.

### Risks / caveats
- Massive literal datasets are error-prone and hard to review; a single typo can silently alter color behavior.
- No checksum/self-validation of LUT table integrity.
- API supports only two LUT modes; unknown `type` paths fail with `false`.
- `hdr_multiplier` is forced to SDR for both modes in this helper, which may be unsuitable if reused beyond intended tests.

### Study notes
- Data pattern strongly reflects tetrahedral grid sampling at 17 points/axis (12-bit quantized nodes).
- `tetra_sce_3dlut` is non-linear/non-identity shaping (selective enhancement behavior), unlike identity-grid-like values seen earlier in the chunk.
- Function-level behavior is simple; correctness mostly depends on table correctness and type selection.
