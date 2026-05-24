# Research: sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_vs_vertex_conversion.c

Source group: `group-021643-8ba0f77f2417`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_module.h`
- **Purpose:** Core DXIL IR/module construction API and state container used by Mesa’s NIR→DXIL backend.
- **Important symbols/configuration:** `struct dxil_module` (types, globals, funcs, metadata, signatures, dependency tables, emitted bitcode blocks), `struct dxil_features`, `dxil_shader_kind`, opcode enums (`dxil_bin_opcode`, `dxil_cast_opcode`, `dxil_cmp_pred`), and emit/build APIs (`dxil_emit_*`, `dxil_module_get_*`).
- **Dependencies:** `dxil_buffer.h`, `dxil_signature.h`, Mesa util lists/rb trees, NIR types/intrinsics in function signatures.
- **Integration role:** Central object shared across lowering/emission/signature analysis; consumes NIR-derived info and emits final DXIL module blob.
- **Risks:** Many fixed-size arrays (`DXIL_SHADER_MAX_IO_ROWS`, `*mappings x4`) and manual mapping/indexing; correctness depends on synchronized IO/signature bookkeeping.
- **Study notes:** Track lifecycle (`dxil_module_init`/`release`), then follow type/value interning and instruction emission APIs to see how IR is serialized.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir.c`
- **Purpose:** Large collection of NIR lowering/cleanup passes tailored to DXIL constraints and D3D12 validator/runtime behavior.
- **Important symbols/configuration:** Key passes include constant→temp lowering, array flattening, bit-size legalization, scratch/shared lowering, SSBO deref lowering, clip/cull split, system-value rewrites, typed sampler splitting, discard/terminate lowering, IO dependency analysis, image format inference, coherent load/store lowering, undefined varying/output pruning, tess signature padding.
- **Dependencies:** NIR builder/passes/worklists, GLSL type helpers, Vulkan descriptor intrinsics, DXIL module/signature structures.
- **Integration role:** Mid/late compiler pipeline that normalizes NIR into forms expected by DXIL emission and validator; also computes PSV IO dependency tables.
- **Risks:** Heavy reliance on assumptions/asserts (flattened arrays, inlined funcs, constant indices, stage-specific invariants). Subtle cross-stage linkage logic (TCS/TES/FS) can regress pipeline compatibility.
- **Study notes:** Best read pass-by-pass with call sites in pipeline order; many functions encode driver workarounds, so comments are part of behavior contract.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir.h`
- **Purpose:** Public declarations for DXIL-specific NIR passes and helper transforms.
- **Important symbols/configuration:** Prototypes for conversion/algebraic passes, IO sorting/reassignment, tessellation split/fixups, subgroup/system-value lowerings, signature/dependency/image/coherent/varying management.
- **Dependencies:** `nir.h`, `nir_builder.h`, forward decl of `struct dxil_module`.
- **Integration role:** Contract surface between pass implementations and the higher-level NIR→DXIL pipeline driver.
- **Risks:** Header/API drift risk if implementations change semantics without updating consumers/comments.
- **Study notes:** Use as pass inventory and ordering checklist.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_algebraic.py`
- **Purpose:** Codegen script producing algebraic NIR passes that remove unsupported DXIL 8/16-bit conversion patterns and small canonical rewrites.
- **Important symbols/configuration:** `remove_unsupported_casts`, generated passes `dxil_nir_lower_8bit_conv`, `dxil_nir_lower_16bit_conv`, `dxil_nir_algebraic`; explicit half pack/unpack rewrites.
- **Dependencies:** `nir_algebraic` generator framework.
- **Integration role:** Build-time generator for C pass code consumed by DXIL backend pipeline.
- **Risks:** Pattern-based rewrites can miss edge forms or alter rounding/signedness if new op patterns appear upstream.
- **Study notes:** Validate generated output when changing cast semantics or introducing new bit-size legalization patterns.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_int_cubemaps.c`
- **Purpose:** Lowers integer cubemap sampler/image operations to 2D array equivalents, including coordinate/face remapping and gather edge handling.
- **Important symbols/configuration:** `type_needs_lowering`, `lower_cube_coords`, `handle_cube_gather`, remap tables in `handle_cube_edge`, and final pass `dxil_nir_lower_int_cubemaps`.
- **Dependencies:** NIR builder/tex/image intrinsics, GLSL sampler/image type constructors.
- **Integration role:** Compatibility lowering for DXIL paths that cannot directly use integer cubemap semantics.
- **Risks:** Complex face-edge remap logic is correctness-sensitive; sampler op coverage is explicit and incomplete by design (`UNREACHABLE` on unsupported ops).
- **Study notes:** Compare math against cube sampling conventions and test seams/gather across all faces/arrays.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_int_cubemaps.h`
- **Purpose:** Minimal API declaration for integer cubemap lowering pass.
- **Important symbols/configuration:** `dxil_nir_lower_int_cubemaps(nir_shader*, bool lower_samplers)`.
- **Dependencies:** `nir.h`.
- **Integration role:** Allows pipeline to selectively lower images-only vs images+samplers.
- **Risks:** Behavior controlled by a single flag; misuse can leave unsupported ops.
- **Study notes:** Check caller policy for `lower_samplers` per target/runtime.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_int_samplers.c`
- **Purpose:** Emulates integer texture sampling via `txf` path with explicit LOD, wrap, border-color, offset, and optional state-driven behavior.
- **Important symbols/configuration:** `dxil_wrap_sampler_state`, wrap functions (`wrap_*`), `evalute_active_lod`, `create_txf_from_tex`, entry pass `dxil_lower_sample_to_txf_for_integer_tex`.
- **Dependencies:** NIR builder/builtin helpers, texture/sampler state structs from header.
- **Integration role:** Critical workaround for DirectX restriction on filtered sampling from integer textures.
- **Risks:** LOD/wrap emulation correctness and precision; state mismatch with frontend sampler state can cause visible artifacts.
- **Study notes:** Validate against GL/VK sampling spec corners (bias clamp, non-normalized coords, border swizzle, cube-array emulation).

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_int_samplers.h`
- **Purpose:** Defines sampler emulation state structures/enums and pass API.
- **Important symbols/configuration:** `dxil_texture_swizzle_state`, `enum dxil_tex_wrap`, `dxil_wrap_sampler_state`, `dxil_lower_sample_to_txf_for_integer_tex(...)`.
- **Dependencies:** `nir.h`.
- **Integration role:** ABI between state setup code and lowering implementation.
- **Risks:** Bitfield layout and enum-value agreement must stay stable across producer/consumer.
- **Study notes:** Ensure wrap enum mapping matches Gallium/pipe sampler state translation.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_lower_vs_vertex_conversion.c`
- **Purpose:** Lowers/emulates vertex input formats (notably packed RGB10A2 and scaled integer formats) for VS `load_deref` inputs.
- **Important symbols/configuration:** format dispatch in `lower_vs_vertex_conversion_impl`, helpers `from_10_10_10_2_*`, `lshift_rgba/bgra`, per-attribute `target_formats[var->driver_location]`.
- **Dependencies:** NIR builder, `pipe_format` utilities.
- **Integration role:** Ensures vertex fetch data represented as generic ints is converted to shader-expected values before DXIL emission.
- **Risks:** Format-specific math/sign extension and channel ordering (RGBA/BGRA) are easy regression points.
- **Study notes:** Cross-check expected GL/VK unpack semantics for SNORM/UNORM/SSCALED/USCALED cases.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_nir_tess.c`
- **Purpose:** Tessellation-specific transformations, especially splitting TCS into main HS + patch-constant function and domain-dependent tess-level fixups.
- **Important symbols/configuration:** `dxil_nir_split_tess_ctrl`, loop synthesis around `load_invocation_id`, barrier handling (`is_memory_barrier_tcs_patch`), `dxil_nir_fixup_tess_level_for_domain`, `dxil_nir_set_tcs_patches_in`.
- **Dependencies:** NIR CF/SSA utilities, DXIL NIR APIs.
- **Integration role:** Bridges GLSL/NIR tess model to HLSL/DXIL hull/domain model and validator expectations.
- **Risks:** Control-flow surgery and SSA repair are delicate; assumptions about legal barrier placement are strict.
- **Study notes:** Verify patch-constant function behavior across barriers and per-domain tess-level component counts.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_signature.c`
- **Purpose:** Builds DXIL input/output/patch signatures and PSV metadata tables from NIR IO variables; allocates and fills dependency tables.
- **Important symbols/configuration:** `semantic_info`, semantic-name/kind mapping helpers, `fill_signature_element`, `fill_psv_signature_element`, `preprocess_signatures`, `get_signatures`, `prepare_dependency_tables`.
- **Dependencies:** `dxil_signature.h`, `dxil_module.h`, `dxil_enums.h`, GLSL/NIR type and IO metadata.
- **Integration role:** Converts NIR IO layout into serialized DXIL signature/PSV structures consumed by validators and linkage.
- **Risks:** Complex stage-specific semantic mapping and fractional/compact packing; subtle mismatch causes pipeline creation/validation failures.
- **Study notes:** Trace one stage end-to-end (e.g., TCS/TES or PS) from variable sorting to signature rows and PSV semantic tables.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_signature.h`
- **Purpose:** Defines on-wire/in-memory DXIL signature and PSV runtime info structures plus signature preprocessing APIs.
- **Important symbols/configuration:** `dxil_signature_element`, `dxil_signature_record`, `dxil_psv_signature_element`, `dxil_psv_runtime_info_{0..3}`, `preprocess_signatures`, `get_signatures`.
- **Dependencies:** `dxil_enums.h`, NIR, string buffer utils.
- **Integration role:** Shared schema between signature builder and module emitter.
- **Risks:** Struct layout/field semantics must match DXIL container expectations exactly.
- **Study notes:** Treat as binary contract; changes require compatibility audit with validator/runtime.

### `sources/graphics/mesa/src/microsoft/compiler/dxil_validator.cpp`
- **Purpose:** Windows DXIL validation/disassembly wrapper around DXC COM APIs (`DXIL.dll`/`dxcompiler.dll`).
- **Important symbols/configuration:** `struct dxil_validator`, DLL loading fallback (`load_dxil_mod`), version detection/filtering (`get_filtered_validator_version`), `dxil_validate_module`, `dxil_disasm_module`.
- **Dependencies:** Win32 APIs, COM interfaces (`IDxcValidator`, `IDxcLibrary`, `IDxcCompiler`), Mesa debug/ralloc utilities.
- **Integration role:** Post-emission validation gate and optional diagnostics/disassembly tooling.
- **Risks:** Platform/DLL version variability, partial diagnostics when `dxcompiler.dll` missing, hardcoded known-bad version downgrade logic.
- **Study notes:** Distinguish hard requirements (`DXIL.dll` + validator) from optional diagnostics path; useful for debugging validator-specific failures.

