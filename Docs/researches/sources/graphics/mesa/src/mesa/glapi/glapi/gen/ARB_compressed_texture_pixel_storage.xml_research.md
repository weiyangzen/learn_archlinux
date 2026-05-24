# Research: sources/graphics/mesa/src/mesa/glapi/glapi/gen/ARB_compressed_texture_pixel_storage.xml

Source group: `group-021598-c39b56c5b56f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `AMD_depth_clamp_separate.xml`
- **Purpose:** Defines `GL_AMD_depth_clamp_separate` state tokens for independent near/far depth clamping.
- **Key symbols/config + dependencies/integration:** Enums `DEPTH_CLAMP_NEAR_AMD`, `DEPTH_CLAMP_FAR_AMD` with `Get` sizing metadata; consumed by Mesa GLAPI XML generator (`gl_API.dtd`) to expose constants/query metadata.
- **Risks/study notes:** No functions here, so runtime behavior depends on driver state handling elsewhere; check interaction with core `DEPTH_CLAMP`.

## `AMD_draw_buffers_blend.xml`
- **Purpose:** AMD aliases for per-draw-buffer blend control.
- **Key symbols/config + dependencies/integration:** Four functions (`*IndexedAMD`) aliased to ARB (`BlendEquationiARB`, etc.); generator maps AMD names to existing ARB implementations/dispatch.
- **Risks/study notes:** Alias correctness is critical; extension-string gating must avoid exposing AMD names without ARB-capable backend.

## `AMD_gpu_shader_int64.xml`
- **Purpose:** AMD/NV-named int64 uniform APIs mapped onto ARB int64 shader uniform support.
- **Key symbols/config + dependencies/integration:** Large uniform/program-uniform/get-uniform surface, all aliased to `*ARB`; includes vector `count_scale` metadata for marshalling validation.
- **Risks/study notes:** Many entry points increase mismatch risk (count scaling, signed/unsigned confusion); verify all aliases resolve to implemented ARB handlers.

## `AMD_performance_monitor.xml`
- **Purpose:** Exposes AMD performance monitor query/counter API.
- **Key symbols/config + dependencies/integration:** Group/counter discovery, monitor lifecycle, begin/end, result retrieval, and related enums (`COUNTER_TYPE_AMD`, `PERFMON_RESULT_*`); marked `es2="2.0"` for GLES exposure.
- **Risks/study notes:** Pointer-heavy APIs (`GLvoid *`, variable buffer sizes) are error-prone; backend must validate sizes and counter availability robustly.

## `ARB_ES2_compatibility.xml`
- **Purpose:** Brings ES2-style shader precision, binary, and float-depth APIs into desktop GL compatibility.
- **Key symbols/config + dependencies/integration:** Precision enums, shader binary/compiler functions, `ClearDepthf`/`DepthRangef`, plus ES/OES carry-ins (`FIXED`, read format enums, `type fixed`).
- **Risks/study notes:** Duplicate enum `FIXED` appears twice intentionally; ensure generator de-dup behavior is stable.

## `ARB_ES3_compatibility.xml`
- **Purpose:** Adds ES3-aligned enums to desktop GL.
- **Key symbols/config + dependencies/integration:** ETC2/EAC compressed format enums, `PRIMITIVE_RESTART_FIXED_INDEX`, conservative occlusion query enum, immutable levels enum.
- **Risks/study notes:** Enum-only file; feature readiness still depends on texture format/driver support paths elsewhere.

## `ARB_base_instance.xml`
- **Purpose:** Adds base-instance variants for instanced draw calls.
- **Key symbols/config + dependencies/integration:** Three draw functions with `marshal="custom"`, `exec="dlist"`, and `marshal_no_error`; integrates with GL threading/marshalling and display-list execution paths.
- **Risks/study notes:** Offset semantics (`baseinstance`/`basevertex`) can cause subtle index bugs; custom marshalling paths need tight validation.

## `ARB_bindless_texture.xml`
- **Purpose:** Defines bindless texture/image handles and related uniform/vertex attrib interfaces.
- **Key symbols/config + dependencies/integration:** 64-bit handle APIs, residency toggles, program/uniform handle setters, query functions, `UNSIGNED_INT64_ARB`, `uint64EXT`; several `no_error` fast-path entries.
- **Risks/study notes:** Residency lifetime/synchronization errors can crash or corrupt rendering; 64-bit ABI consistency is essential.

## `ARB_blend_func_extended.xml`
- **Purpose:** Dual-source blending and indexed fragment output binding.
- **Key symbols/config + dependencies/integration:** `BindFragDataLocationIndexed`, `GetFragDataIndex`, dual-source blend enums (`SRC1_*`, `ONE_MINUS_SRC1_*`, max buffer enum); includes string-length metadata for names.
- **Risks/study notes:** Shader output-location/index mapping is easy to misconfigure; ensure linker and API exposure stay aligned.

## `ARB_clear_buffer_object.xml`
- **Purpose:** Buffer clearing APIs for full/sub-range and DSA-style EXT names.
- **Key symbols/config + dependencies/integration:** `ClearBufferData/SubData` (`no_error`) plus `ClearNamedBuffer*EXT`; integrates with buffer storage and format/type validation logic.
- **Risks/study notes:** Internalformat/format/type compatibility checks are critical; `no_error` paths must still avoid undefined memory behavior internally.

## `ARB_clear_texture.xml`
- **Purpose:** Texture image/subimage clear operations.
- **Key symbols/config + dependencies/integration:** Enum `CLEAR_TEXTURE`; functions `ClearTexImage`, `ClearTexSubImage` with explicit region/format/type parameters.
- **Risks/study notes:** Region bounds and compressed/format compatibility are key failure points.

## `ARB_clip_control.xml`
- **Purpose:** Controls clip-space origin and depth mapping conventions.
- **Key symbols/config + dependencies/integration:** Enums for origin (`LOWER_LEFT/UPPER_LEFT`) and depth mode (`NEGATIVE_ONE_TO_ONE/ZERO_TO_ONE`), state query enums, `ClipControl` (`no_error`, `exec="dlist"`).
- **Risks/study notes:** Affects NDC/depth semantics globally; mismatches with projection conventions can cause subtle rendering regressions.

## `ARB_color_buffer_float.xml`
- **Purpose:** Floating-point color buffer behavior and clamping controls.
- **Key symbols/config + dependencies/integration:** Float/clamp enums and `ClampColorARB` aliasing core `ClampColor`.
- **Risks/study notes:** Alias path is simple, but color-clamp defaults can impact legacy rendering correctness.

## `ARB_compressed_texture_pixel_storage.xml`
- **Purpose:** Pixel store parameters for block-compressed data pack/unpack.
- **Key symbols/config + dependencies/integration:** `PACK_/UNPACK_COMPRESSED_BLOCK_*` enums only; consumed by tex upload/readback code for layout interpretation.
- **Risks/study notes:** Enum-only; correctness relies on pixel-store state plumbing in texture paths.

## `ARB_compute_shader.xml`
- **Purpose:** Core compute shader dispatch API and limits.
- **Key symbols/config + dependencies/integration:** Compute capability enums and `DispatchCompute`, `DispatchComputeIndirect` (`no_error`, `exec="dlist"`, ES 3.1).
- **Risks/study notes:** Indirect dispatch requires strict buffer bounds checks; barrier/synchronization responsibilities are external.

## `ARB_compute_variable_group_size.xml`
- **Purpose:** Variable local-size compute dispatch extension.
- **Key symbols/config + dependencies/integration:** Variable/fixed group limit enums and `DispatchComputeGroupSizeARB` (`no_error`).
- **Risks/study notes:** Must validate group dimensions against both fixed and variable limits; easy driver validation pitfall.

## `ARB_copy_buffer.xml`
- **Purpose:** GPU-side buffer-to-buffer copy API.
- **Key symbols/config + dependencies/integration:** `COPY_READ_BUFFER`, `COPY_WRITE_BUFFER`, and `CopyBufferSubData` (`es2=3.0`, `no_error`).
- **Risks/study notes:** Overlap/size handling and target binding correctness are core safety points.

## `ARB_copy_image.xml`
- **Purpose:** Direct image-to-image copy across textures/renderbuffers.
- **Key symbols/config + dependencies/integration:** `CopyImageSubData` with full source/dest coordinates, levels, targets; ES 3.2 + `no_error`.
- **Risks/study notes:** Format class compatibility and bounds checks are the primary risk areas.

## `ARB_debug_output.xml`
- **Purpose:** Debug message callback/filter/log API (pre-KHR_debug lineage).
- **Key symbols/config + dependencies/integration:** Rich debug enums and four functions, all aliased to core-style debug handlers (`DebugMessage*`, `GetDebugMessageLog`).
- **Risks/study notes:** Threading/reentrancy around callbacks is sensitive; aliasing to KHR-style backend must preserve ARB semantics.

## `ARB_depth_buffer_float.xml`
- **Purpose:** Float depth + depth-stencil format enums.
- **Key symbols/config + dependencies/integration:** `DEPTH_COMPONENT32F`, `DEPTH32F_STENCIL8`, `FLOAT_32_UNSIGNED_INT_24_8_REV`.
- **Risks/study notes:** Enum-only; actual format support varies by driver/hardware path.

## `ARB_depth_clamp.xml`
- **Purpose:** Enables depth clamping state token.
- **Key symbols/config + dependencies/integration:** Enum `DEPTH_CLAMP` with `Get` sizing metadata.
- **Risks/study notes:** Works with rasterization depth rules; interactions with vendor variants (AMD near/far split) should be checked.

## `ARB_direct_state_access.xml`
- **Purpose:** Massive DSA API surface to mutate/query objects without binding.
- **Key symbols/config + dependencies/integration:** Hundreds of functions spanning buffers/FBO/RBO/textures/VAO/samplers/pipelines/queries; heavy use of `no_error`, `marshal=async/custom`, `marshal_call_after`, and helper expressions (e.g., `_mesa_tex_param_enum_to_count`).
- **Risks/study notes:** High complexity and many marshalling fast paths make this a major regression hotspot; study by subsystem (buffer, texture, VAO, framebuffer) and trace helper callbacks used by glthread.

## `ARB_draw_buffers.xml`
- **Purpose:** Multiple color draw-buffer outputs (ARB + ATI namespace compatibility).
- **Key symbols/config + dependencies/integration:** Draw-buffer enums 0..15 and `DrawBuffersARB`/`DrawBuffersATI` aliasing `DrawBuffers`; includes `Get` sizes.
- **Risks/study notes:** Duplicate enum values under different suffixes are intentional; ensure namespace exposure matches extension string.

## `ARB_draw_buffers_blend.xml`
- **Purpose:** Per-render-target blend equation/function APIs.
- **Key symbols/config + dependencies/integration:** `BlendEquationiARB`, `BlendEquationSeparateiARB`, `BlendFunciARB`, `BlendFuncSeparateiARB` with `no_error`, `exec="dlist"`.
- **Risks/study notes:** Per-buffer state indexing and MRT limits are common bug sources.

## `ARB_draw_elements_base_vertex.xml`
- **Purpose:** Draw calls with base-vertex offset (including instanced/multi-draw variants).
- **Key symbols/config + dependencies/integration:** Four functions with custom marshalling, dlist execution, and public marshal structs for some entries.
- **Risks/study notes:** Base-vertex arithmetic with different index types is error-prone; custom marshalling must preserve pointer/count semantics.

## `ARB_draw_indirect.xml`
- **Purpose:** GPU indirect draw command APIs and multi-draw variants (ARB/EXT/AMD names).
- **Key symbols/config + dependencies/integration:** `Draw*Indirect`, `MultiDraw*Indirect`, plus alias wrappers (`EXT`, `AMD`) and buffer-binding enums.
- **Risks/study notes:** Indirect command stride/structure validation is critical; alias families should map to identical backend behavior.

## `ARB_draw_instanced.xml`
- **Purpose:** Instanced draw entry points and EXT aliases.
- **Key symbols/config + dependencies/integration:** `DrawArraysInstanced`, `DrawElementsInstanced` with custom marshalling/no-error metadata; EXT aliases for ES.
- **Risks/study notes:** Parameter naming differs (`primcount` vs `instance_count`) across entries; verify generator normalizes correctly.

## `ARB_framebuffer_no_attachments.xml`
- **Purpose:** Default framebuffer-parameter APIs for FBOs without attachments.
- **Key symbols/config + dependencies/integration:** Default size/layers/sample enums; `FramebufferParameteri`, `GetFramebufferParameteriv`, and EXT DSA variants.
- **Risks/study notes:** Semantic overlap with DSA framebuffer APIs; ensure EXT and core paths return consistent values.

## `ARB_framebuffer_object.xml`
- **Purpose:** Core FBO/RBO API foundation and large enum set.
- **Key symbols/config + dependencies/integration:** Extensive enums, GLX protocol metadata (`rop`, `vendorpriv`), ES version tags, glthread marshal hooks, and major framebuffer/renderbuffer functions.
- **Risks/study notes:** This is foundational and broad; legacy/ES/GLX interop and marshaling hooks make it high-risk for compatibility regressions.

## `ARB_get_program_binary.xml`
- **Purpose:** Program binary save/load and retrievable-hint controls.
- **Key symbols/config + dependencies/integration:** Enums for binary format support and `GetProgramBinary`, `ProgramBinary`, `ProgramParameteri` (`no_error`).
- **Risks/study notes:** Binary format portability is implementation-defined; callers need robust fallback to source recompilation.

## `ARB_get_texture_sub_image.xml`
- **Purpose:** Subregion texture readback APIs (compressed and uncompressed).
- **Key symbols/config + dependencies/integration:** `GetTextureSubImage` and `GetCompressedTextureSubImage` with async marshalling tied to pack-buffer state.
- **Risks/study notes:** Buffer size validation is essential; async pack path can hide synchronization bugs.

## `ARB_gl_spirv.xml`
- **Purpose:** SPIR-V shader specialization entry point.
- **Key symbols/config + dependencies/integration:** Enums `SHADER_BINARY_FORMAT_SPIR_V_ARB`, `SPIR_V_BINARY_ARB`; function `SpecializeShaderARB` with specialization-constant arrays.
- **Risks/study notes:** Entry-point string and constant index/value pair counts must be validated tightly.

## `ARB_gpu_shader5.xml`
- **Purpose:** Adds advanced shader capability limit enums (geometry invocation/interpolation offsets/vertex streams).
- **Key symbols/config + dependencies/integration:** Enum-only capability surface for shader compilers/runtime limits.
- **Risks/study notes:** No functions; behavior impact comes from compiler+state query plumbing elsewhere.

## `ARB_gpu_shader_fp64.xml`
- **Purpose:** Double-precision uniform/program-uniform API + type enums.
- **Key symbols/config + dependencies/integration:** Full `Uniform*d*`, matrix variants, `GetUniformdv`, and EXT DSA aliases to core `ProgramUniform*`; enums for double vectors/matrices.
- **Risks/study notes:** Count-scale matrix metadata is easy to get wrong; double path often diverges from float code and needs dedicated tests.

## `ARB_gpu_shader_int64.xml`
- **Purpose:** Native ARB 64-bit integer uniform/program-uniform/query APIs.
- **Key symbols/config + dependencies/integration:** Broad signed/unsigned 64-bit uniform API, `GetnUniform*` robust variants, int64 type/vector enums, dlist execution tags.
- **Risks/study notes:** Large API matrix creates maintenance burden; verify buffer-size-aware `Getn*` behavior and alias parity with AMD/NV names.

## `ARB_indirect_parameters.xml`
- **Purpose:** Adds draw-count-from-buffer variants for indirect multi-draw.
- **Key symbols/config + dependencies/integration:** Parameter buffer enums and `MultiDraw*IndirectCountARB` with `GLintptr` offsets, custom/public marshalling.
- **Risks/study notes:** Drawcount pointer/offset validation is critical to prevent out-of-bounds command reads.

## `ARB_instanced_arrays.xml`
- **Purpose:** Per-vertex-attribute divisor control for instancing.
- **Key symbols/config + dependencies/integration:** Divisor enum, `VertexAttribDivisorARB` alias to core, plus EXT DSA helper path with marshal callback.
- **Risks/study notes:** Divisor state interacts with VAO/binding model; verify compatibility-profile glthread shadow state.

## `ARB_internalformat_query.xml`
- **Purpose:** Introduces internalformat capability querying.
- **Key symbols/config + dependencies/integration:** Enum `NUM_SAMPLE_COUNTS` and `GetInternalformativ`.
- **Risks/study notes:** Query result validity depends on comprehensive format table coverage elsewhere.

## `ARB_internalformat_query2.xml`
- **Purpose:** Expands internalformat query properties with large enum taxonomy + 64-bit query function.
- **Key symbols/config + dependencies/integration:** Extensive property enums across renderability, image usage, view classes; `GetInternalformati64v`.
- **Risks/study notes:** Enum volume increases chance of partial implementation; cross-check unsupported properties return spec-compliant values.

## `ARB_invalidate_subdata.xml`
- **Purpose:** Explicit invalidation hints for texture/buffer/framebuffer regions.
- **Key symbols/config + dependencies/integration:** Six invalidation functions, mostly `no_error`, with ES3 framebuffer variants and attachment arrays.
- **Risks/study notes:** Semantics are performance hints, not guaranteed behavior changes; backend must avoid functional side effects.

## `ARB_map_buffer_range.xml`
- **Purpose:** Partial buffer mapping with fine-grained access flags.
- **Key symbols/config + dependencies/integration:** Mapping flag enums and `MapBufferRange`/`FlushMappedBufferRange` (`es2=3.0`, `no_error`).
- **Risks/study notes:** Flag combinations (`UNSYNCHRONIZED`, invalidate bits) can expose races if driver sync logic is weak.

## `ARB_multi_bind.xml`
- **Purpose:** Batch binding APIs for buffers/textures/samplers/images/vertex buffers.
- **Key symbols/config + dependencies/integration:** `BindBuffers*`, `BindTextures`, `BindSamplers`, `BindImageTextures`, `BindVertexBuffers`; many count-annotated arrays and `no_error`.
- **Risks/study notes:** Partial null-array handling and per-slot side effects must match spec exactly.

## `ARB_pipeline_statistics_query.xml`
- **Purpose:** Pipeline-stage statistics query target enums.
- **Key symbols/config + dependencies/integration:** Enum-only counters for vertices/primitives/shader invocations/clipping.
- **Risks/study notes:** No functions added; requires query backend to expose and accumulate these counters correctly.

## `ARB_program_interface_query.xml`
- **Purpose:** Unified shader program resource/interface reflection API.
- **Key symbols/config + dependencies/integration:** Interface/property enums and six query functions (`GetProgramInterfaceiv`, `GetProgramResource*`), ES 3.1 tags.
- **Risks/study notes:** Reflection completeness across all interface classes is complex; property-specific return rules are a common conformance trap.

## `ARB_robustness.xml`
- **Purpose:** Context reset status + bounded (“n”) query/readback APIs for robustness.
- **Key symbols/config + dependencies/integration:** Reset enums/flags, many `Getn*` functions across maps/pixels/textures/uniforms, some async marshalling and deprecated/skip entries.
- **Risks/study notes:** Security-sensitive area; strict buffer-size clamping and consistent reset reporting are mandatory.

## `ARB_sample_shading.xml`
- **Purpose:** Minimum per-sample shading control.
- **Key symbols/config + dependencies/integration:** Enums `SAMPLE_SHADING_ARB`, `MIN_SAMPLE_SHADING_VALUE_ARB`; function alias `MinSampleShadingARB -> MinSampleShading`.
- **Risks/study notes:** Alias-only file; correctness depends on multisample pipeline/state backend.

## `ARB_sampler_objects.xml`
- **Purpose:** Separate sampler object lifecycle/state APIs.
- **Key symbols/config + dependencies/integration:** Gen/delete/bind/is/get/set sampler functions with ES tags, dlist execution for setters, dynamic marshal counts for pname-dependent arrays.
- **Risks/study notes:** Sampler-vs-texture state separation must be preserved; pname-dependent count helpers are a frequent validation hotspot.

## `ARB_seamless_cube_map.xml`
- **Purpose:** Global seamless cube map sampling state token.
- **Key symbols/config + dependencies/integration:** Enum `TEXTURE_CUBE_MAP_SEAMLESS` with `Get` size metadata.
- **Risks/study notes:** Enum-only; runtime impact is in sampler/rasterization implementation.

## `ARB_separate_shader_objects.xml`
- **Purpose:** Program pipelines and direct `ProgramUniform*` updates without binding current program.
- **Key symbols/config + dependencies/integration:** Pipeline object lifecycle/use/validate/query APIs plus very large `ProgramUniform*` family, stage bit enums, ES 3.1 tagging, many `exec="dlist"` and `no_error`.
- **Risks/study notes:** Extremely broad surface; pipeline validation, stage mask handling, and uniform routing are common interop failure areas.

## `ARB_shader_atomic_counters.xml`
- **Purpose:** Atomic counter buffer capability/state enums and block query API.
- **Key symbols/config + dependencies/integration:** Atomic counter buffer enums and `GetActiveAtomicCounterBufferiv`.
- **Risks/study notes:** Enum overlaps with other files are expected; backend must keep per-stage limits and reflection data coherent.

## `ARB_shader_image_load_store.xml`
- **Purpose:** Image unit binding plus memory barrier API and related enums.
- **Key symbols/config + dependencies/integration:** Large enum set for barrier bits, image types, limits; functions `BindImageTexture` (`no_error`) and `MemoryBarrier`.
- **Risks/study notes:** Barrier misuse yields subtle data hazards; implementation must map bitmasks correctly to backend synchronization.

## `ARB_shader_storage_buffer_object.xml`
- **Purpose:** Shader storage buffer object (SSBO) enums and binding API.
- **Key symbols/config + dependencies/integration:** SSBO limits/binding/offset/alignment enums and `ShaderStorageBlockBinding` (`no_error`).
- **Risks/study notes:** File is mostly enum declarations; correctness depends on linker reflection and binding-range validation elsewhere.

## `ARB_shader_subroutine.xml`
- **Purpose:** Shader-stage subroutine reflection and selection API.
- **Key symbols/config + dependencies/integration:** Query/index/name APIs, `UniformSubroutinesuiv`, stage query function `GetProgramStageiv`, and related enums.
- **Risks/study notes:** Stage-specific indexing and compatibility-subroutine reporting are complex and often under-tested.

## `ARB_shading_language_include.xml`
- **Purpose:** Named string repository and include-based shader compilation.
- **Key symbols/config + dependencies/integration:** Named string create/delete/query/get APIs and `CompileShaderIncludeARB`; explicit length/count metadata.
- **Risks/study notes:** String lifetime, encoding, and include path resolution semantics need careful conformance handling.

## `ARB_sparse_buffer.xml`
- **Purpose:** Sparse buffer page commitment API.
- **Key symbols/config + dependencies/integration:** `BufferPageCommitmentARB`, EXT/ARB named-buffer variants, and sparse storage/page-size enums.
- **Risks/study notes:** Commit/decommit granularity must match page size; misuse can cause undefined reads if not validated.

## `ARB_sparse_texture.xml`
- **Purpose:** Sparse texture page commitment and sparse texture capability enums.
- **Key symbols/config + dependencies/integration:** `TexPageCommitmentARB`, DSA-like `TexturePageCommitmentEXT`, and virtual page/sparse limits enums.
- **Risks/study notes:** Coordinate/page alignment rules are strict; cube/array/full-mipmap sparse behavior needs targeted tests.

## `ARB_spirv_extensions.xml`
- **Purpose:** Exposes discoverability of SPIR-V extension strings/count.
- **Key symbols/config + dependencies/integration:** Enums `SPIR_V_EXTENSIONS`, `NUM_SPIR_V_EXTENSIONS` only.
- **Risks/study notes:** Query data source must stay synchronized with actual accepted SPIR-V capabilities.

## `ARB_sync.xml`
- **Purpose:** Fence sync objects and 64-bit sync queries/waits.
- **Key symbols/config + dependencies/integration:** GL types (`int64/uint64/sync`), sync enums, and lifecycle/wait/query functions (`FenceSync`, `ClientWaitSync`, `WaitSync`, `GetSynciv`, `GetInteger64v`), with ES 3.0 tags.
- **Risks/study notes:** Timeout units/handling and cross-thread sync object lifetime are common bug areas.

## `ARB_tessellation_shader.xml`
- **Purpose:** Tessellation stage enums plus patch parameter APIs.
- **Key symbols/config + dependencies/integration:** Extensive tessellation capability/state enums; `PatchParameteri/PatchParameterfv` and EXT/OES aliases.
- **Risks/study notes:** Patch parameter count helper usage must align with pname; alias exposure across ARB/EXT/OES requires consistent dispatch.

## `ARB_texture_barrier.xml`
- **Purpose:** Texture feedback barrier API.
- **Key symbols/config + dependencies/integration:** Single function alias `TextureBarrier -> TextureBarrierNV`.
- **Risks/study notes:** Alias-only entry; actual hazard prevention depends on backend memory dependency handling.

## `ARB_texture_buffer_object.xml`
- **Purpose:** Buffer-backed texture target and bind API.
- **Key symbols/config + dependencies/integration:** TBO-related enums and `TexBufferARB` alias to core `TexBuffer`.
- **Risks/study notes:** Format/buffer size validation and alignment are handled elsewhere; alias mapping is straightforward.

## `ARB_texture_buffer_range.xml`
- **Purpose:** Sub-range binding for texture buffers.
- **Key symbols/config + dependencies/integration:** Offset/size/alignment enums; `TexBufferRange` (ES 3.2) and EXT DSA variant.
- **Risks/study notes:** Offset alignment and range bounds checks are critical for correctness/safety.

## `ARB_texture_compression_rgtc.xml`
- **Purpose:** RGTC compressed texture format enums.
- **Key symbols/config + dependencies/integration:** Four RGTC format enums (signed/unsigned, 1/2 channel).
- **Risks/study notes:** Enum-only; decoder/format support must exist in texture backend.

## `ARB_texture_cube_map_array.xml`
- **Purpose:** Cube-map array texture/sampler enum exposure.
- **Key symbols/config + dependencies/integration:** Texture target/binding/proxy and sampler/int/uint sampler enums for cube-map arrays.
- **Risks/study notes:** Enum-only; layer-face indexing logic is implemented elsewhere.

## `ARB_texture_float.xml`
- **Purpose:** Floating-point texture internal formats and component type enums.
- **Key symbols/config + dependencies/integration:** Float format enums (16f/32f variants), component type enums, ARB-suffixed `UNSIGNED_NORMALIZED_ARB`.
- **Risks/study notes:** Contains legacy luminance/intensity formats; backend/profile compatibility handling matters.

## `ARB_texture_gather.xml`
- **Purpose:** Texture gather offset capability enums.
- **Key symbols/config + dependencies/integration:** Min/max gather offset enums and ARB-only max component enum.
- **Risks/study notes:** No functions; compiler/runtime limits must agree on gather support.

## `ARB_texture_multisample.xml`
- **Purpose:** Multisample texture targets, limits, and APIs.
- **Key symbols/config + dependencies/integration:** Multisample enums and functions `TexImage*Multisample`, `GetMultisamplefv`, `SampleMaski` (ES tags, `no_error` on `SampleMaski`).
- **Risks/study notes:** Sample count/format limits and fixed-sample-location semantics are frequent compatibility issues.

## `ARB_texture_rg.xml`
- **Purpose:** Red/RG texture formats and compressed equivalents.
- **Key symbols/config + dependencies/integration:** Enum-only list spanning normalized, float, signed/unsigned integer R/RG formats.
- **Risks/study notes:** Enum-only; swizzle/default-channel semantics must be handled correctly in texture pipeline.

## `ARB_texture_rgb10_a2ui.xml`
- **Purpose:** Adds unsigned integer `RGB10_A2UI` internal format enum.
- **Key symbols/config + dependencies/integration:** Single enum definition.
- **Risks/study notes:** Minimal file; support depends on format tables and shader image/texture compatibility code.

## `ARB_texture_storage.xml`
- **Purpose:** Immutable texture storage allocation APIs.
- **Key symbols/config + dependencies/integration:** Enum `TEXTURE_IMMUTABLE_FORMAT`; `TexStorage1D/2D/3D` with ES tags and `no_error`.
- **Risks/study notes:** Immutable-state transitions must be enforced; level count/size validation is critical.

## `ARB_texture_storage_multisample.xml`
- **Purpose:** Immutable multisample texture storage APIs (core + EXT DSA forms).
- **Key symbols/config + dependencies/integration:** `TexStorage2D/3DMultisample` (ES tags) and `TextureStorage*MultisampleEXT`.
- **Risks/study notes:** Sample/location invariants and target restrictions are common validation pitfalls.

## `ARB_texture_view.xml`
- **Purpose:** Creates texture views into existing texture storage.
- **Key symbols/config + dependencies/integration:** `TextureView` (`no_error`) with level/layer window parameters and target/internalformat reinterpretation.
- **Risks/study notes:** Compatibility-class checks are crucial; invalid reinterpretation can break rendering subtly.

## `ARB_uniform_buffer_object.xml`
- **Purpose:** Uniform block reflection/binding API and UBO enums.
- **Key symbols/config + dependencies/integration:** Extensive UBO/limit/reflection enums and APIs (`GetUniformIndices`, `GetActiveUniformsiv`, block queries, `UniformBlockBinding`).
- **Risks/study notes:** Note likely typo enum name `UNFIROM_BLOCK_NAME_LENGTH`; confirm intentional legacy spelling vs potential bug/compat artifact.

## `ARB_vertex_array_object.xml`
- **Purpose:** VAO object lifecycle/binding API.
- **Key symbols/config + dependencies/integration:** `VERTEX_ARRAY_BINDING` enum and `Bind/Delete/Gen/IsVertexArray` with ES 3.0 tags and glthread marshal callbacks.
- **Risks/study notes:** VAO state shadowing across threaded dispatch is a regression-sensitive path.

## `ARB_vertex_attrib_64bit.xml`
- **Purpose:** 64-bit vertex attribute specification/query APIs.
- **Key symbols/config + dependencies/integration:** `VertexAttribL*` scalar/vector forms, pointer setup (`VertexAttribLPointer` async/no_error), query function, and EXT DSA offset variant.
- **Risks/study notes:** Pointer format packing for 64-bit attributes must stay consistent with VAO/buffer binding model.

## `ARB_vertex_attrib_binding.xml`
- **Purpose:** Separates vertex attribute format from buffer binding (modern VAO model).
- **Key symbols/config + dependencies/integration:** Binding/format/divisor APIs plus EXT DSA counterparts; many marshal callbacks updating glthread shadow state; related binding/stride limit enums.
- **Risks/study notes:** Cross-interaction with instancing divisors and legacy attrib pointer APIs is a key integration risk.

## `ARB_vertex_type_2_10_10_10_rev.xml`
- **Purpose:** Packed 2_10_10_10 vertex/specification convenience APIs.
- **Key symbols/config + dependencies/integration:** Enum `INT_2_10_10_10_REV`; large set of packed immediate-mode/deprecated entry points plus `VertexAttribP*` modern forms.
- **Risks/study notes:** Many deprecated compat-profile paths; normalization/type interpretation bugs are common in packed formats.

## `ARB_viewport_array.xml`
- **Purpose:** Multi-viewport/scissor/depth-range state and indexed query APIs.
- **Key symbols/config + dependencies/integration:** Capability/state enums and functions (`ViewportArrayv`, `ScissorArrayv`, `DepthRangeArrayv`, indexed setters/getters) with dlist/no_error usage.
- **Risks/study notes:** Array count scaling metadata must match component counts; indexed state tracking affects layered rendering correctness.

## `EXT_EGL_image_storage.xml`
- **Purpose:** Allocate texture storage from EGLImage objects.
- **Key symbols/config + dependencies/integration:** `EGLImageTargetTexStorageEXT` (ES3 desktop-enabled) and `EGLImageTargetTextureStorageEXT`; depends on EGL interop layer and attribute-list parsing.
- **Risks/study notes:** External image lifetime/ownership and attribute validation are key interop risk points.

