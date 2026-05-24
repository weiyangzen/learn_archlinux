# Research: sources/graphics/mesa/src/mesa/main/format_fallback.py

Source group: `group-021610-56792b010ee9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/mesa/main/ffvertex_prog.c`
- **Purpose**: Builds and caches a NIR vertex shader that emulates fixed-function T&L (lighting, fog, texgen, point size, etc.) when no user vertex shader is active.
- **Important symbols/config**:
  - `struct state_key`: canonical snapshot of fixed-function state that affects generated shader shape.
  - `make_state_key()`: extracts context state (lights, fog mode, texgen, material behavior, point attenuation, varying needs).
  - `build_tnl_program()`: emits NIR for only required varyings/features.
  - `_mesa_get_fixed_func_vertex_program()`: cache lookup/create path using `state_key`.
  - Helpers like `build_lighting`, `build_fog`, `build_texture_transform`, `build_atten_pointsize`.
- **Dependencies**:
  - Mesa core state (`gl_context`, program state tokens, material/light/fog structs).
  - NIR builder APIs and state-tracker lowering (`st_nir_lower_position_invariant`, `st_program_string_notify`).
  - Program cache (`_mesa_search_program_cache`, `_mesa_program_cache_insert`).
- **Integration role**:
  - Bridge from legacy GL fixed-function state to modern shader IR.
  - Produces driver-consumable vertex shader (`PIPE_SHADER_IR_NIR`) and attaches state params.
- **Risks / edge cases**:
  - `state_key` must stay in sync with all behavior-affecting state; missing bits cause wrong shader reuse.
  - Complex conditional lighting/texgen paths are correctness-sensitive (two-sided, color-material, spot/distance attenuation).
  - Heavy per-state variant generation can increase shader-cache pressure.
- **Study notes**:
  - Track “key bit -> emitted code” mapping first.
  - Read `make_state_key()` and `build_tnl_program()` together; they define variant granularity and generated ops.

## FILE: `sources/graphics/mesa/src/mesa/main/ffvertex_prog.h`
- **Purpose**: Public declaration for fixed-function vertex program retrieval.
- **Important symbols**: `_mesa_get_fixed_func_vertex_program(struct gl_context *ctx)`.
- **Dependencies**: `gl_context`, `gl_program`.
- **Integration role**: Entry point used by Mesa pipeline code when in fixed-function vertex mode.
- **Risks**: Minimal; ABI/signature stability matters.
- **Study notes**: Pair with `_VPMode` assertions in implementation.

## FILE: `sources/graphics/mesa/src/mesa/main/fog.c`
- **Purpose**: Implements `glFog*` state setters and fog-state initialization.
- **Important symbols/config**:
  - `_mesa_Fogf/Fogi/Fogiv/Fogfv`: API entrypoints with conversion/validation.
  - `_mesa_init_fog()`: default fog state setup.
  - Updates packed fog mode fields (`_PackedMode`, `_PackedEnabledMode`) and triggers state dirtiness.
- **Dependencies**:
  - GL context state, extension checks, `_mesa_error`, `FLUSH_VERTICES`.
- **Integration role**:
  - Central mutator for fog state consumed later by fixed-function fragment/vertex program generation.
- **Risks / edge cases**:
  - Extension/version gating for `GL_FOG_COORDINATE_SOURCE_EXT` and `GL_FOG_DISTANCE_MODE_NV`.
  - Correct flush flags are critical (`_NEW_FOG`, `_NEW_FF_VERT_PROGRAM`, `_NEW_FF_FRAG_PROGRAM`).
- **Study notes**:
  - Compare which fog pnames cause FF vertex vs fragment program recompilation triggers.

## FILE: `sources/graphics/mesa/src/mesa/main/fog.h`
- **Purpose**: Fog module header.
- **Important symbols**: `_mesa_init_fog`.
- **Dependencies**: `gl_context`, GL types.
- **Integration role**: Included by context initialization paths.
- **Risks**: None significant.
- **Study notes**: Thin interface; behavior lives in `fog.c`.

## FILE: `sources/graphics/mesa/src/mesa/main/format_fallback.py`
- **Purpose**: Codegen script producing C helpers for format fallback mappings.
- **Important symbols/config**:
  - `get_unorm_to_srgb_map()`: maps sRGB formats to linear UNORM equivalents.
  - `get_intensity_to_red_map()`: maps intensity-style swizzle (`xxxx`) formats to red equivalents.
  - Mako `TEMPLATE` emits `_mesa_get_srgb_format_linear` and `_mesa_get_intensity_format_red`.
- **Dependencies**: `format_parser`, `mako`, CSV format metadata.
- **Integration role**: Build-time generator for runtime format canonicalization helpers used by upload/format matching.
- **Risks**:
  - Heuristic name replacement rules are string-based; naming changes can break asserts.
  - Hard asserts require every sRGB/intensity case to have expected pair.
- **Study notes**:
  - Validate CSV naming conventions before changing replacements.

## FILE: `sources/graphics/mesa/src/mesa/main/format_info.py`
- **Purpose**: Generates `format_info.h` table entries from CSV format metadata.
- **Important symbols/config**:
  - `get_gl_base_format`, `get_gl_data_type`, `get_channel_bits`.
  - Emits `struct mesa_format_info format_info[]` initializer.
- **Dependencies**: `format_parser`, format naming/layout conventions.
- **Integration role**: Core metadata generator backing many runtime format queries in `formats.c`.
- **Risks**:
  - Compressed-format bit approximations are policy-heavy and must align with GL query expectations.
  - `sys.exit` hard-fails generation on unknown patterns.
- **Study notes**:
  - Any new compressed layout needs updates in `get_channel_bits`.

## FILE: `sources/graphics/mesa/src/mesa/main/format_pack.h`
- **Purpose**: Inline wrappers to pack canonical row data into `mesa_format`.
- **Important symbols**:
  - `_mesa_pack_float_rgba_row`, `_mesa_pack_ubyte_rgba_row`, `_mesa_pack_uint_rgba_row`.
  - Depth/stencil pack helpers.
- **Dependencies**: Gallium `util_format_pack_*` APIs and `util_format_pack_description`.
- **Integration role**: Used by format conversion paths as fast pack backend.
- **Risks**:
  - Assumes `util_format` pack callbacks are valid for target format.
- **Study notes**:
  - `_mesa_pack_ubyte_rgba_row` uses function pointer table, unlike other pack wrappers.

## FILE: `sources/graphics/mesa/src/mesa/main/format_parser.py`
- **Purpose**: Shared parser/model for Mesa format CSV metadata; foundation for codegen scripts.
- **Important symbols/config**:
  - Domain model: `Channel`, `Swizzle`, `Format`.
  - Parsing entrypoint: `parse(filename)`.
  - Utility semantics: channel typing, normalization, swizzle composition/inversion, compressed/array helpers.
- **Dependencies**: CSV schema conventions; Python stdlib.
- **Integration role**: Powers multiple generators (`format_info.py`, `format_fallback.py`, likely others).
- **Risks**:
  - Strong reliance on implicit CSV field order.
  - Assertions can terminate generation for malformed/new patterns.
- **Study notes**:
  - `Format.has_channel()` compressed-path logic is subtle and impacts generated base-format/type decisions.

## FILE: `sources/graphics/mesa/src/mesa/main/format_unpack.h`
- **Purpose**: Inline wrappers to unpack `mesa_format` rows to normalized intermediate arrays.
- **Important symbols**:
  - `_mesa_unpack_rgba_row`, `_mesa_unpack_ubyte_rgba_row`, `_mesa_unpack_uint_rgba_row`.
  - Depth/stencil unpack helpers and 24_8 special function declarations.
- **Dependencies**: `util_format_unpack_*` APIs.
- **Integration role**: Read-side counterpart to `format_pack.h`, used by conversion and pixel transfer paths.
- **Risks**:
  - Correct casting between `mesa_format` and `pipe_format` must hold.
- **Study notes**:
  - Some helpers are declared extern (implemented elsewhere), not all inline.

## FILE: `sources/graphics/mesa/src/mesa/main/format_utils.c`
- **Purpose**: General color format conversion engine (mesa_format and mesa_array_format), including swizzle/rebase handling.
- **Important symbols/config**:
  - Canonical array formats: `RGBA32_FLOAT`, `RGBA8_UBYTE`, `BGRA8_UBYTE`, `RGBA32_UINT`, `RGBA32_INT`.
  - `_mesa_format_convert()`: top-level conversion with many fast paths + fallback intermediates.
  - `_mesa_swizzle_and_convert()`: core typed conversion kernel.
  - Rebase/swizzle helpers: `invert_swizzle`, `compute_*_component_mapping`.
- **Dependencies**:
  - Format metadata/query helpers (`glformats`, `formats`), pack/unpack wrappers, rounding/half-float utilities.
- **Integration role**:
  - Shared implementation for texture upload/download style conversions across Mesa paths.
- **Risks / edge cases**:
  - Correctness depends on signed/unsigned + normalized handling; many branch combinations.
  - Temporary full-image allocations (`malloc(width*height*...)`) can be large.
  - Rebase swizzle logic must match base-internal-format semantics exactly.
- **Study notes**:
  - Read in order: fast-path selection -> array/mesa format normalization -> integer/float/ubyte intermediate fallback.
  - Macro-based conversion loops are performance-tuned; changes need benchmarking.

## FILE: `sources/graphics/mesa/src/mesa/main/format_utils.h`
- **Purpose**: Public interface for format conversion and swizzle-convert utilities.
- **Important symbols**:
  - Constants: `RGBA32_FLOAT`, `RGBA8_UBYTE`, `RGBA32_UINT`, `RGBA32_INT`.
  - APIs: `_mesa_swizzle_and_convert`, `_mesa_compute_rgba2base2rgba_component_mapping`, `_mesa_format_convert`.
- **Dependencies**: format types/macros and utility headers.
- **Integration role**: Contract used by callers needing generic format conversion.
- **Risks**: API misuse (wrong format kind or swizzle assumptions) can cause corruption.
- **Study notes**: Pair with `format_utils.c` for behavior details.

## FILE: `sources/graphics/mesa/src/mesa/main/formatquery.c`
- **Purpose**: Implements `glGetInternalformativ` / `glGetInternalformati64v` for ARB_internalformat_query(2) and GLES3.
- **Important symbols/config**:
  - Validation gates: `_legal_parameters`, `_is_target_supported`, `_is_resource_supported`, `_is_internalformat_supported`.
  - Unsupported/default semantics: `_set_default_response`.
  - Driver delegation: `st_QueryInternalFormat`, `st_QueryTextureFormatSupport`, `st_ChooseTextureFormat`.
  - API entrypoints: `_mesa_GetInternalformativ`, `_mesa_GetInternalformati64v`.
- **Dependencies**:
  - Large set of GL capability checks, format helpers, texture/renderbuffer logic, state tracker callbacks.
- **Integration role**:
  - Spec-compliance hub for internal-format capability discovery; combines core rules + driver-reported support.
- **Risks / edge cases**:
  - Very branchy extension/version behavior; easy to regress compliance.
  - Different semantics for “error” vs “unsupported response” must be preserved.
  - 64-bit combined dimension packing/unpacking is subtle.
- **Study notes**:
  - Start with `_legal_parameters` and `_set_default_response` to understand contract.
  - Then trace each pname family and where driver answers are authoritative.

## FILE: `sources/graphics/mesa/src/mesa/main/formatquery.h`
- **Purpose**: Header for internal-format query utilities.
- **Important symbols**:
  - `_mesa_query_internal_format_default`.
  - `_mesa_is_multisample_target`.
- **Dependencies**: GL headers/config.
- **Integration role**: Used by core and drivers lacking full custom query implementation.
- **Risks**: Minimal; API contract consistency matters.
- **Study notes**: Default-query semantics are documented in `formatquery.c`.

## FILE: `sources/graphics/mesa/src/mesa/main/formats.c`
- **Purpose**: Runtime format metadata/query implementation for Mesa formats and array formats.
- **Important symbols/config**:
  - `struct mesa_format_info` and included generated `format_info.h`.
  - Core query APIs: name, bytes, bits, datatype, base format, block size, swizzle, color/depth/stencil properties.
  - Mapping helpers: `_mesa_format_to_array_format`, `_mesa_format_from_array_format`.
  - Classification helpers (`_mesa_is_format_*`) and utilities (`_mesa_get_uncompressed_format`, `image_size`, `row_stride`).
- **Dependencies**:
  - Generated format table, hash table utility, threading once-init, GL format helpers.
- **Integration role**:
  - Foundational format knowledge layer consumed by texture, FBO, conversion, and query code.
- **Risks / edge cases**:
  - Sparse enum handling (`MESA_FORMAT_*` gaps) requires null checks.
  - Endianness-specific channel flip path for packed array formats.
  - Huge switch tables (e.g., `_mesa_uncompressed_format_to_type`) must stay complete as formats evolve.
- **Study notes**:
  - Distinguish `mesa_format` vs `mesa_array_format` paths; many APIs accept both logically.
  - Generated metadata + manual helper logic together define behavior; validate both when adding formats.

