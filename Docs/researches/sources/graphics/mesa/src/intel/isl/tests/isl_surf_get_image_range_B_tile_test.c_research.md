# Research: sources/graphics/mesa/src/intel/isl/tests/isl_surf_get_image_range_B_tile_test.c

Source group: `group-021540-17d6997b042f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/isl/tests/isl_aux_info_test.cpp`

- **Purpose**: Exhaustive state-machine validation for ISL aux handling: `isl_aux_prepare_access`, `isl_aux_state_transition_aux_op`, and `isl_aux_state_transition_write`.
- **Important symbols/config**:
  - `PrintTo(enum isl_aux_op)` and `PrintTo(enum isl_aux_state)` improve gtest diagnostics.
  - Macro `E(...)` is redefined 3 times to compact large expectation tables.
  - Test groupings encode behavior dimensions: compression support, fast-clear support, partial-resolve support, and per-usage semantics (`NONE`, `MC`, `HIZ`, `CCS_E`, etc.).
- **Dependencies**: `gtest`, public ISL API (`isl/isl.h`) enums and transition helpers.
- **Integration role**: Serves as a behavioral contract for aux state transitions used by Intel surface compression/depth paths; catches regressions in transition tables.
- **Risks**:
  - Very table-driven/brittle: any intentional semantic change requires many synchronized updates.
  - Heavy reliance on `ASSERT` pseudo-state expectations can hide missing enum-case coverage if new states/usages are added without tests.
- **Study notes**:
  - Treat this as canonical expected behavior matrix.
  - Compare against ISL aux transition implementation when debugging resolve/ambiguate/fast-clear bugs.

---

## `sources/graphics/mesa/src/intel/isl/tests/isl_surf_get_image_offset_test.c`

- **Purpose**: Verifies mip/image placement math (`isl_surf_get_image_offset_el`) and alignment/pitch properties for specific BDW surface configurations.
- **Important symbols/config**:
  - Hardcoded platform: `BDW_GT2_DEVID`.
  - Helpers: `t_assert_*`, `t_assert_gfx4_3d_layer` (checks 3D slice packing pattern).
  - Checks row pitch minima (`surf.row_pitch_B`) and exact expected mip offsets.
- **Dependencies**: `intel_device_info`, `isl/isl.h`, `isl/isl_priv.h`.
- **Integration role**: Regression test for legacy/critical layout packing rules (2D arrays + 3D mip layouts), ensuring hardware-facing offsets remain stable.
- **Risks**:
  - Device- and layout-specific constants make this fragile to allocator/layout policy changes.
  - Explicit comment notes array-pitch assumptions may need updates if ISL pitch logic changes.
  - Coverage gaps called out in-file: no NPOT and no 1D tests.
- **Study notes**:
  - Useful reference for expected mip tree packing on BDW Y-tiling.
  - If offset bugs appear, start from failing level/layer expectations here.

---

## `sources/graphics/mesa/src/intel/isl/tests/isl_surf_get_image_range_B_tile_test.c`

- **Purpose**: Validates `isl_surf_get_image_range_B_tile` returns a tile-aligned byte range that is bounded by surface size and large enough for image payload.
- **Important symbols/config**:
  - `surf_data_size()` computes minimum logical bytes for a mip level.
  - Tests run across platforms/tilings (`dg2` + tile4, `icl` + Y0, `tgl` + linear).
  - Uses `isl_surf_get_image_surf` in mip-level case before range check.
- **Dependencies**: device-name→PCI lookup (`intel_device_name_to_pci_device_id`), ISL core/private headers.
- **Integration role**: Guards range computations needed for safe partial copies/map ranges on tiled surfaces.
- **Risks**:
  - Assertions are coarse (size bounds only), so incorrect start/end positioning could slip through.
  - Function named for ASTC uses `ISL_FORMAT_R8G8B8A8_UNORM` (likely copy/paste mismatch), reducing intended compressed-format coverage.
- **Study notes**:
  - Good smoke test for range sanity across tilings; not a full correctness proof of exact boundaries.

---

## `sources/graphics/mesa/src/intel/isl/tests/isl_tile_std_y_test.c`

- **Purpose**: Checks standard Y-family tile geometry reported by `isl_tiling_get_info` for SKL/ICL Ys/Yf in 2D/3D and MSAA cases.
- **Important symbols/config**:
  - `assert_tile_size()` enforces:
    - reported tiling/bpb consistency,
    - expected logical extents,
    - physical tile byte area (`4KB` for Yf, `64KB` for Ys),
    - byte-volume equivalence of logical extent.
  - `assert_2d_tile_size()` encodes special MSAA scaling rules (different for SKL Yf vs Ys/ICL behavior).
- **Dependencies**: ISL tiling info API only (`isl/isl.h`), libc `assert`.
- **Integration role**: Protects low-level tiling invariants consumed by surface layout and copy/swizzle code.
- **Risks**:
  - Hardcoded extents are architecture-policy sensitive; future spec/policy shifts require mass updates.
  - Uses plain `assert` (less informative than gtest on CI failures).
- **Study notes**:
  - Compact source of truth for expected tile extents per `bpb` and dimension class.

---

## `sources/graphics/mesa/src/intel/isl/tests/isl_tilememcpy_tiled_unittest.cpp`

- **Purpose**: Cross-validates `isl_memcpy_linear_to_tiled` / `isl_memcpy_tiled_to_linear` by comparing against manual swizzle-address implementations for `Y0`, `4`, `X`, and `W` tilings.
- **Important symbols/config**:
  - Manual swizzle functions: `linear_to_tileY_swizzle`, `linear_to_tile4_swizzle`, `linear_to_tileX_swizzle`, `linear_to_tileW_swizzle`.
  - Parameterized coordinate sets include tiny, partial, and full-tile rectangles.
  - `tileTFixture::test_setup()` derives extents from `isl_tiling_get_info`; optional debug dumps via `ISL_TEST_DEBUG`.
- **Dependencies**: `gtest`, ISL public/private APIs, `util/u_math.h`.
- **Integration role**: Strong behavioral test for CPU-side tile copy paths and address mapping assumptions.
- **Risks**:
  - Reference swizzle logic is itself complex; shared assumptions with implementation could mask systematic errors.
  - Likely typo: second allocation check asserts `buf_src != nullptr` instead of `buf_dst != nullptr`.
  - No explicit fallback/assert if tiling lookup in `swizzle_opers` fails.
- **Study notes**:
  - Best file to study actual bit-level tiling layouts used in memcpy verification.
  - Coordinate parametrization gives a ready-made matrix for adding new tiling regressions.

