# Research: sources/graphics/mesa/src/imagination/include/hwdef/rogue_hw_utils.h

Source group: `group-021434-6168b5528e0f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/include/hwdef/pvr_hw_utils.h`

- **Purpose:** Tiny cross-hardware utility layer for deriving core limits from `pvr_device_info` feature tables.
- **Important symbols/config:**
  - `pvr_get_slc_cache_line_size()` converts `slc_cache_line_size_bits` to bytes (default `8` bits -> `1` byte).
  - `pvr_get_max_user_vertex_output_components()` returns `64` or `128` based on `uvs_pba_entries`, `uvs_banks`, and a guarded `tpu_parallel_instances`/`ident.b` assertion.
- **Dependencies:** `pvr_device_info.h` feature macros (`PVR_GET_FEATURE_VALUE`), `assert.h`, `util/macros.h`.
- **Integration role:** Shared primitive used by higher-level Rogue helpers (for example cache-line alignment decisions in compute context resume buffer sizing).
- **Risks:** Heavy reliance on fallback defaults can mask incomplete feature descriptions; assertions enforce assumptions only in debug builds.
- **Study notes:** Track units carefully (`*_bits` vs bytes). The “max user vertex output components” policy is partly SKU-heuristic (`ident.b`), so it is sensitive to new core IDs.

## `sources/graphics/mesa/src/imagination/include/hwdef/rogue_hw_defs.h`

- **Purpose:** Central object-like macro/constants header for Rogue hardware limits, alignments, register counts, and packing geometry.
- **Important symbols/config:**
  - Memory/page constants: `ROGUE_BIF_PM_PHYSICAL_PAGE_SHIFT/SIZE`, `ROGUE_PM_MAX_PB_VIRT_ADDR_SPACE`.
  - Pipeline/state sizing: `ROGUE_NUM_*_WORDS`, `ROGUE_NUM_TEXSTATE_DWORDS`, `ROGUE_LLS_SHARED_REGS_RESERVE_SIZE`.
  - Compute/task bounds: `ROGUE_MAX_INSTANCES_PER_TASK`, `ROGUE_CDM_MAX_PACKED_WORKGROUPS_PER_TASK`, `ROGUE_MAX_OVERLAPPED_PIXEL_TASK_INSTANCES`.
  - USRM/USC granularity constants and sampler coefficient enums.
- **Dependencies:** `stdint.h`, `util/macros.h` (`BITFIELD_BIT`), plus external generated register-field macros referenced in formulas (for example `ROGUE_CDMCTRL_*`).
- **Integration role:** Canonical constant source for compiler/backend/job-layout code; `rogue_hw_utils.h` builds runtime computations on top of these values.
- **Risks:** Numeric constants are architecture-contract critical; wrong values can cause descriptor mispack, memory overrun, or invalid scheduling behavior.
- **Study notes:** Keep clear separation intent: this file should stay object-like only; function-like logic belongs in `rogue_hw_utils.h`.

## `sources/graphics/mesa/src/imagination/include/hwdef/rogue_hw_utils.h`

- **Purpose:** Function-like macro + inline helper layer that turns feature bits/values into concrete runtime limits (tiling, render extents, compute resources, buffer sizes).
- **Important symbols/config:**
  - Include bridge for generated CSB headers: `__pvr_address_type`, `__pvr_get_address`, `__pvr_make_address` around `csbgen/rogue/cdm.h` and `lls.h`.
  - ISP/tile helpers: `rogue_get_isp_samples_per_tile_xy`, `rogue_get_isp_num_tiles_xy`, `rogue_get_zls_tile_size_xy`.
  - Parameter/macrotile sizing: `rogue_get_num_macrotiles_xy`, `rogue_get_macrotile_array_size`, `rogue_get_region_header_size`.
  - Render/texture limits: `rogue_get_render_size_max*`, `rogue_get_texture_extent_max`.
  - Compute/resource sizing: `rogue_get_max_num_cores`, resume-buffer size/alignment helpers, temp/register budgeting (`rogue_get_optimal_temps`, `rogue_max_wg_temps`), total instance count.
- **Dependencies:** `pvr_types.h`, generated CSB headers, `rogue_hw_defs.h`, `pvr_device_info.h`, `pvr_hw_utils.h`, `util/compiler.h` (`UNREACHABLE`), `util/macros.h`.
- **Integration role:** Core policy layer used by multiple driver subsystems to derive hardware-safe dimensions and scheduling/resource limits from `dev_info`.
- **Risks:** Many calculations assume nonzero feature values and rely on `assert`; malformed feature tables can produce bad math in release builds. Several branches are feature/version-specific (`simple_internal_parameter_format`, version `2`) and easy to regress. Some TODOs intentionally over-allocate (max cores vs active cores).
- **Study notes:** Read this file as the “runtime interpretation” of `rogue_hw_defs.h` + `pvr_device_info` capabilities. Focus on three clusters: tiler geometry, multicore buffer alignment, and compute temp/workgroup constraints.

