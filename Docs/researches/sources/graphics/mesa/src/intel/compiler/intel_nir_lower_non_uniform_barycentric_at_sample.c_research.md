# Research: sources/graphics/mesa/src/intel/compiler/intel_nir_lower_non_uniform_barycentric_at_sample.c

Source group: `group-021470-ca774240992e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/brw_device_sha1_gen_c.py`
- **Purpose:** Generates `brw_device_sha1_gen.c` with `brw_device_blake3_update()` that hashes selected `intel_device_info` fields for compiler/device identity.
- **Important symbols/config:** `Template(template)`, `compiler_fields = [field ... if field.compiler_field]`, `member.ray_tracing_field` guarded by `devinfo->has_ray_tracing`.
- **Dependencies:** `mako`, local `../dev/intel_device_info.py` via `sys.path` injection.
- **Integration role:** Build-time codegen step (wired by Meson custom target) so runtime code can hash a consistent subset of device info.
- **Risks:** Broad `except:` masks root failures; comment/script naming is stale (`sha1`/`blake3`, `intel_device_serialize_c.py` mention), which can mislead maintenance.
- **Study notes:** Confirm how `compiler_field` and `ray_tracing_field` are annotated in `intel_device_info` schema.

## `sources/graphics/mesa/src/intel/compiler/brw_list.h`
- **Purpose:** Intrusive doubly-linked list implementation with head/tail sentinels and C/C++ APIs.
- **Important symbols/config:** `brw_exec_node`, `brw_exec_list`, sentinel checks (`next == NULL` tail, `prev == NULL` head), typed iteration macros (`brw_foreach_*`, `brw_exec_node_data`).
- **Dependencies:** `assert.h`, `util/ralloc.h`, `offsetof`/C++ offset workaround.
- **Integration role:** Core container utility used broadly in Intel compiler code for allocation-friendly list manipulation.
- **Risks:** Invariant-sensitive API (invalid pointers if node reused/removed incorrectly), not realloc-safe for containing structs, macro iteration safety differs by variant.
- **Study notes:** Distinguish safe vs non-safe iteration macros before mutating lists during traversal.

## `sources/graphics/mesa/src/intel/compiler/intel_gfx_ver_enum.h`
- **Purpose:** Encodes GPU generation/version families as bitmask enum values and maps `devinfo->verx10` to one enum.
- **Important symbols/config:** `enum gfx_ver`, `GFX_LT/GFX_GE/GFX_LE` mask macros, `gfx_ver_from_devinfo()`.
- **Dependencies:** `util/macros.h` (`UNREACHABLE`), `dev/intel_device_info.h`.
- **Integration role:** Compact capability/range checks against generation sets in compiler logic.
- **Risks:** Any new `verx10` requires switch update; unmatched version hits `UNREACHABLE`.
- **Study notes:** `GFX10` exists in enum but no `case 100`; verify whether intentional or stale.

## `sources/graphics/mesa/src/intel/compiler/intel_nir.c`
- **Purpose:** Shared small NIR helpers for Intel passes.
- **Important symbols/config:** `intel_nir_split_conversions_cb()` returns intermediate bit-size (`32`) for unsupported direct conversions; `intel_nir_pulls_at_sample()` scans for `nir_intrinsic_load_barycentric_at_sample`.
- **Dependencies:** NIR instruction metadata (`nir_op_infos`, `nir_foreach_*` traversals).
- **Integration role:** Used as callbacks/queries in pass pipelines to apply hardware conversion constraints and sampling behavior detection.
- **Risks:** Rules are hardware-doc-specific; missing cases can cause illegal instruction selection or precision/rounding issues.
- **Study notes:** Conversion logic intentionally forces float/int 32-bit intermediates to preserve semantics in edge conversions.

## `sources/graphics/mesa/src/intel/compiler/intel_nir.h`
- **Purpose:** Public header for Intel-specific NIR transformation passes and helper macro.
- **Important symbols/config:** `intel_nir_tess_field(...)` bitfield extraction helper, prototypes for all lowering/optimization passes.
- **Dependencies:** `nir.h`, forward decl `struct intel_device_info`.
- **Integration role:** Central pass API surface used by Intel compiler pipeline assembly.
- **Risks:** Macro relies on `INTEL_TESS_CONFIG_*` constants being visible from include graph; include-order mistakes can break builds.
- **Study notes:** Treat this as pass catalog; actual pass ordering constraints are documented in individual `.c` files.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_blockify_uniform_loads.c`
- **Purpose:** Two related passes: (1) rebase constant-offset uniform-block UBO loads for broader CSE; (2) rewrite eligible loads into Intel uniform-block forms.
- **Important symbols/config:** `rebase_const_offset_ubo_loads_intr`, `brw_nir_rebase_const_offset_ubo_loads`, `intel_nir_blockify_uniform_loads_intr`, checks on `devinfo->ver`, `has_lsc`, divergence, bit-size, alignment.
- **Dependencies:** `dev/intel_device_info.h`, `isl/isl.h`, `nir_builder.h`.
- **Integration role:** Improves memory access efficiency (cacheline/block loads, global CSE/vectorization opportunities) while respecting hardware message constraints.
- **Risks:** Aggressive widening/rebasing must not force split loads; correctness depends on metadata/divergence assumptions and backend dropping unused components.
- **Study notes:** The detailed design comment is key for intended pass sequencing around CSE/vectorization.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_clamp_image_1d_2d_array_sizes.c`
- **Purpose:** Workaround pass (`Wa_1806565034`) for array-size queries on Gfx12+ where array metadata can report zero incorrectly.
- **Important symbols/config:** `intel_nir_clamp_image_1d_2d_array_sizes_instr`, handles intrinsic + `txs`, clamps last component with `max(size,1)` while preserving null-texture zero behavior.
- **Dependencies:** `nir_builder`, image/tex NIR intrinsics and GLSL type helpers.
- **Integration role:** Corrects observable shader query results for array image sizes.
- **Risks:** Logic assumes last component is array/depth component; any shape mismatch in future intrinsics could mis-handle.
- **Study notes:** The OR-of-leading-components trick is specifically to distinguish null textures (`0x0x0`) from valid arrays.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_clamp_per_vertex_loads.c`
- **Purpose:** Prevent out-of-bounds per-vertex input deref indices and lower patch-vertex-count intrinsics for TCS/TES.
- **Important symbols/config:** `clamp_per_vertex_loads_instr`, `nir_umin(index, load_patch_vertices_in-1)`, `intel_nir_lower_patch_vertices_in`, `intel_nir_lower_patch_vertices_tes`.
- **Dependencies:** `intel_shader_enums.h`, `nir_builder.h`, `nir_deref.h`, ralloc temp context.
- **Integration role:** Protects against hangs on Gfx12.5+ and normalizes patch-vertex queries to explicit values/config fields.
- **Risks:** Only first array deref in path is clamped (intentional but limited); must run before input derefs are lowered.
- **Study notes:** Stage assertions enforce usage context (`TESS_CTRL` / `TESS_EVAL`).

## `sources/graphics/mesa/src/intel/compiler/intel_nir_lower_non_uniform_barycentric_at_sample.c`
- **Purpose:** Lowers divergent sample-id barycentric interpolation patterns into uniformized loop/first-invocation form.
- **Important symbols/config:** Two transforms: `intel_nir_lower_non_uniform_interpolated_input_instr` and `intel_nir_lower_non_uniform_barycentric_at_sample_instr`; uses `pass_flags` to avoid double-lowering.
- **Dependencies:** Divergence analysis (`nir_divergence_analysis`), NIR control-flow builder ops.
- **Integration role:** Keeps optimization stable against later passes (comment mentions GCM undoing similar lowering) while preserving correctness for non-uniform sample fetches.
- **Risks:** Control-flow insertion complexity; relies on prior divergence data and pass-flag discipline.
- **Study notes:** This is intentionally similar to generic `nir_lower_non_uniform_access()` but localized for Intel sequencing needs.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_lower_non_uniform_resource_intel.c`
- **Purpose:** Rematerializes `resource_intel` intrinsics close to resource-consuming uses, then cleans unnecessary wrappers.
- **Important symbols/config:** `find_resource_intel`, `intel_nir_lower_non_uniform_intrinsic`, `intel_nir_lower_non_uniform_tex`, `intel_nir_cleanup_resource_intel`.
- **Dependencies:** `nir_builder.h`, `util/u_dynarray.h`, ralloc.
- **Integration role:** Helps backend accurately pick resource access mode (binding table/bindless) by keeping resource annotation adjacent to use.
- **Risks:** Graph walk via dynamic array can be expensive on large DAGs; ordering requirement is explicit (cleanup must not run first).
- **Study notes:** Handles both intrinsic memory ops and texture handle/heap-offset sources; cleanup preserves needed `resource_intel` uses.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_lower_printf.c`
- **Purpose:** Lowers NIR printf buffer intrinsics into relocatable constants.
- **Important symbols/config:** `nir_intrinsic_load_printf_buffer_address`, `nir_intrinsic_load_printf_buffer_size`, relocation IDs `BRW_SHADER_RELOC_PRINTF_*`.
- **Dependencies:** `intel_shader_enums.h`, `nir_builder.h`.
- **Integration role:** Bridges frontend printf intrinsics to backend relocation patching path.
- **Risks:** Reloc ID contract must stay synced with backend patcher/runtime upload.
- **Study notes:** Address is reconstructed as 64-bit from two 32-bit reloc consts.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_lower_shading_rate_output.c`
- **Purpose:** Converts primitive shading-rate I/O between SPIR-V bitfield form and Intel packed `2xfp16` representation in VUE header dword 0.
- **Important symbols/config:** Matches `VARYING_SLOT_PRIMITIVE_SHADING_RATE`; transforms on load/store and per-primitive variants.
- **Dependencies:** `nir_builder.h`, Intel NIR API.
- **Integration role:** Aligns shader-visible shading rate semantics with hardware payload format.
- **Risks:** Read-after-write behavior is assumed invariant in implementation (as noted in comment); this assumption should stay true.
- **Study notes:** Store path packs powers-of-two sizes; load path reverses via unpack/bitfield reconstruction.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_lower_sparse.c`
- **Purpose:** Lowers sparse image/texture operations into hardware-supported instruction combinations, including residency reconstruction.
- **Important symbols/config:** `lower_sparse_image_load`, `split_tex_residency`, `lower_is_sparse_texels_resident`, `lower_sparse_residency_code_and`, `jay` mode branching.
- **Dependencies:** NIR tex/intrinsic builders and subgroup ops.
- **Integration role:** Works around dataport residency limitations by pairing regular loads with sampler-based residency queries.
- **Risks:** Complex op rewriting across bindless/cube-array/tg4/compare cases; high regression risk if component counts or source layouts change.
- **Study notes:** `jay` toggles Intel-specific sparse residency op variants and ballot interpretation path.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_opt_peephole_ffma.c`
- **Purpose:** Peephole fusion of `fmul` + `fadd` chains into `ffma`.
- **Important symbols/config:** `are_all_uses_fadd`, `get_mul_for_src` (tracks swizzle/neg/abs), `any_alu_src_is_a_constant`, `intel_nir_opt_peephole_ffma_instr`.
- **Dependencies:** NIR ALU inspection/building.
- **Integration role:** Improves instruction efficiency while respecting `no-contract` semantics and avoiding harmful over-fusion.
- **Risks:** Transformation correctness depends on precise swizzle/modifier propagation and use-graph restrictions.
- **Study notes:** Constant-usage heuristic intentionally avoids losing constant-propagation opportunities.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_opt_peephole_imul32x16.c`
- **Purpose:** Converts eligible 32-bit integer multiplies to narrower-source `imul32x16/umul32x16`.
- **Important symbols/config:** `signed_integer_range_analysis`, `replace_imul_instr`, `root_operation` scoring to prefer sources without expensive modifiers.
- **Dependencies:** NIR scalar/range helpers, hash table (`_mesa_pointer_hash_table_create`).
- **Integration role:** Targets backend-friendly multiply forms for better codegen.
- **Risks:** Range analysis returns conservative contiguous ranges; missed optimization is possible, and correctness relies on conservative bounds.
- **Study notes:** Vector path mostly handles constants; non-constant range optimization is restricted to scalar multiplies.

## `sources/graphics/mesa/src/intel/compiler/intel_nir_tcs_workarounds.c`
- **Purpose:** Implements `WaPreventHSTessLevelsInterference` workaround for TCS quads partitioning issue (Gfx7-8 behavior described in PRM comment).
- **Important symbols/config:** `emit_quads_workaround`, reads tess factors from outputs, conditionally bumps inner factors `<=1.0` to `2.0`.
- **Dependencies:** `nir_builder`, Intel tess config conventions.
- **Integration role:** Inserts postamble-like fixups in predecessor blocks of shader end block.
- **Risks:** Relies on expected tess-factor output layout/components; wrong offsets/components would silently mis-fix data.
- **Study notes:** Handles spec nuance where effective inner factors are clamped, so compare uses `<= 1.0` not `== 1.0`.

## `sources/graphics/mesa/src/intel/compiler/intel_prim.h`
- **Purpose:** Defines Intel 3D primitive topology opcode constants.
- **Important symbols/config:** `_3DPRIM_*` values, `_3DPRIM_PATCHLIST(n)` with runtime assert (`1..32`).
- **Dependencies:** `assert` required by macro usage context.
- **Integration role:** Shared numeric mapping for command encoding and topology selection.
- **Risks:** `_3DPRIM_PATCHLIST` uses GNU statement-expression extension; portability depends on compiler mode.
- **Study notes:** Constants include legacy/reverse/adjacency forms and backface variants.

## `sources/graphics/mesa/src/intel/compiler/intel_shader_enums.h`
- **Purpose:** Central Intel shader enums, bitfields, configuration packing helpers, VUE layout metadata, and relocation IDs/types.
- **Important symbols/config:** `intel_sometimes`, tess/FS config bit ranges, `intel_tess_config()`, `intel_fs_config()` and dynamic helpers, `intel_vue_map`, `intel_shader_reloc_id/type`.
- **Dependencies:** `shader_enums.h`, `util/bitscan.h`, `util/enum_operators.h`, `<stdint.h>` (non-OpenCL).
- **Integration role:** Contract layer between compiler IR decisions and hardware packet/payload/relocation programming.
- **Risks:** Bitfield packing is dense; any offset/size mismatch propagates widely. Dynamic FS path relies on strict assertions about valid state combinations.
- **Study notes:** Barycentric remapping logic for dynamic per-sample dispatch is subtle and payload-layout-driven; worth tracing with backend consumers.

## `sources/graphics/mesa/src/intel/compiler/meson.build`
- **Purpose:** Build wiring for Intel compiler NIR static library and generated sources in this directory.
- **Important symbols/config:** `libintel_compiler_nir_files`, `static_library('intel_compiler_nir', ...)`, custom target `brw_device_sha1_gen.c`, conditional subdirs (`brw`, `jay`, `elk`).
- **Dependencies:** Python generator script + `../dev/intel_device_info.py`, Meson deps (`idep_nir_headers`, `idep_intel_dev`, etc.).
- **Integration role:** Defines compilation unit boundaries and codegen pipeline participation.
- **Risks:** Generated-file naming (`sha1` label vs blake3 code) and stale generator comments can cause confusion; `build_by_default : false` means inclusion depends on parent targets.
- **Study notes:** The custom target explicitly binds generator input ABI to Intel device info schema changes.

