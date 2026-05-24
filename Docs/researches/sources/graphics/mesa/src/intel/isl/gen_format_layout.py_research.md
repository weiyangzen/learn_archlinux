# Research: sources/graphics/mesa/src/intel/isl/gen_format_layout.py

Source group: `group-021536-2f672b51e5c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/isl/README`

- **Purpose**: Defines ISL’s design contract: a hardware-oriented Intel surface layout library, independent from OpenGL/Vulkan API object models.
- **Important symbols/config**:
  - `enum isl_format` mirrors HW `SURFACE_FORMAT` values.
  - Usage flags (`ISL_SURF_USAGE_DEPTH_BIT`, `ISL_SURF_USAGE_STENCIL_BIT`) encode depth/stencil intent instead of fake depth/stencil formats.
  - Separates logical dimension (`enum isl_surf_dim`) from memory layout (`enum isl_dim_layout`).
- **Core model**:
  - Distinguishes units: `px` (logical pixels), `sa` (surface samples), `el` (surface elements / compression blocks).
  - Explicitly documents MSAA effects on physical extents and compressed-vs-uncompressed unification via `el`.
- **Dependencies**: Conceptual dependency on Intel PRM/BSpec definitions and terminology.
- **Integration role**: Serves as the semantic baseline for all ISL calculations used by multiple Intel Mesa drivers.
- **Risks**:
  - Easy to misuse if callers mix logical (`px`) and physical (`sa`/`el`) units.
  - Hardware/API semantic mismatch (especially depth/stencil and MSAA layout) can cause subtle layout bugs.
- **Study notes**: Treat this as the canonical glossary before reading `isl.c`; many function names and fields encode these unit suffixes directly.

---

## `sources/graphics/mesa/src/intel/isl/gen_format_layout.py`

- **Purpose**: Generates `isl_format_layout.c` from CSV format metadata using Mako templates.
- **Important symbols/config**:
  - `Channel`: parses encoded channel strings (`un8`, `sf16`, etc.) into C-facing type/size/start-bit data.
  - `Format`: builds per-format properties (`bpb`, block dims, channels, colorspace, txc, uniform channel type).
  - `get_srgb_to_linear_map()`: derives sRGB→linear format mapping via string rewrites and `assert found`.
  - Template emits:
    - `isl_format_name_offsets[]`
    - `isl_format_names[]`
    - `isl_format_layouts[]`
    - `isl_format_is_valid()`
    - `isl_format_srgb_to_linear()`
- **Dependencies**: `argparse`, `csv`, `re`, `mako.template`, plus external CSV schema stability.
- **Integration role**: Single source of truth for runtime format layout tables consumed across ISL C codepaths.
- **Risks**:
  - Fragile naming heuristics in `get_srgb_to_linear_map()`; new naming patterns can trip assertions.
  - CSV field-order/schema drift silently breaks generation assumptions.
  - `Channel` parsing assumes well-formed tokens; malformed CSV can fail at regex/group access.
- **Study notes**: When adding formats, verify generated `isl_format_layout.c` diffs and sRGB map assertions first.

---

## `sources/graphics/mesa/src/intel/isl/isl.c`

- **Purpose**: Core ISL implementation for Intel GPU surface layout, tiling math, pitch/size/alignment decisions, aux-surface policy, and per-subresource addressing.
- **Important symbols/config**:
  - **Device bring-up**: `isl_device_init()`, `isl_device_setup_mocs()`, `isl_mocs()`, `isl_device_get_supported_tilings()`, `isl_device_get_sample_counts()`.
  - **Tiling model**:
    - Large static swizzle/miptail tables (`tilex`, `tiley`, Yf/Ys/Tile64/Xe2 variants).
    - `isl_tiling_get_info()` computes logical tile extents, physical byte extents, swizzle, and miptail capacity.
    - `tiling_max_mip_tail()` and per-tiling/dim rules gate miptails.
  - **Surface init pipeline**:
    - `isl_surf_init_s()` tiling selection and fallback.
    - `isl_surf_init_s_with_tiling()` orchestrates layout: dim layout, MSAA layout, image alignment, level-0 physical extent, array pitch span, miptail start, total extent, row pitch, size, base alignment.
  - **Aux surfaces/policies**:
    - `isl_surf_get_hiz_surf()`, `isl_surf_get_mcs_surf()`, `isl_surf_get_ccs_surf()`.
    - Capability/policy gates in `_isl_surf_info_supports_ccs()` and `isl_surf_supports_ccs()`.
  - **Offset/range math**:
    - `isl_surf_get_image_offset_*()`, `isl_tiling_get_intratile_offset_el()`, `isl_tiling_get_intratile_range_el()`.
  - **Utilities**: swizzle composition/inversion and color swizzle helpers; name conversion helpers (`isl_tiling_to_name`, `isl_aux_*_to_name`).
- **Dependencies**:
  - Intel platform metadata and workarounds (`intel_device_info`, `intel_needs_workaround`).
  - GenXML bitfield helpers (`genX_bits.h`) for hardware field sizes/offsets.
  - Per-gen ISL backends (`isl_gfx4/6/7/8/9/12/20...`) for generation-specific choices.
  - Mesa util layer (`u_math`, logging, debug flags).
- **Integration role**: Central abstraction layer between driver-facing image/surface intents and exact hardware-programmable memory layouts/state fields.
- **Risks**:
  - Heavy per-generation branching + workaround logic can regress older/newer platforms during feature additions.
  - Many `assert`/`UNREACHABLE` guards imply strict invariants; invalid caller inputs may fail hard in debug.
  - Table-driven swizzle/miptail maintenance is error-prone and difficult to validate manually.
  - CCS/HiZ/MCS eligibility depends on nuanced usage flags, tiling, sample count, and debug/workaround switches.
- **Study notes**:
  - Read flow in order: `isl_surf_init_s()` -> `isl_surf_init_s_with_tiling()` -> helper chain.
  - Track unit suffixes (`px/sa/el/B`) carefully; most subtle bugs are unit-conversion mistakes.
  - For debugging failures, `_isl_notify_failure()` output is key because it prints condensed surf intent + tiling mask context.

