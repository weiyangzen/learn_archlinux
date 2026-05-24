# Research: sources/gaming/wine/dlls/wined3d/vertexdeclaration.c

Source group: `group-019737-bbe1f6ff2a17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/wined3d/texture_gl.c`

**Purpose**
- OpenGL texture backend for wined3d: location management (sysmem/GL texture/renderbuffer/drawable), clears, uploads/downloads, GL texture object setup, and blitter chain implementations (FFP, raw `ARB_copy_image`, FBO).

**Important symbols / configuration**
- Blitter chain nodes: `wined3d_ffp_blitter_create()`, `wined3d_raw_blitter_create()`, `wined3d_fbo_blitter_create()` with per-node `*_clear`, `*_blit`, `*_destroy`.
- Core location ops: `wined3d_texture_gl_prepare_location()`, `wined3d_texture_gl_load_location()`, `wined3d_texture_gl_unload_location()`.
- Clear logic: `wined3d_rendertarget_view_is_full_clear()`, `ffp_blitter_clear_rendertargets()`, delayed-zero clear handling via `WINED3D_LOCATION_CLEARED`.
- Storage/upload paths: mutable vs immutable allocation (`ARB_TEXTURE_STORAGE`), compressed/uncompressed upload (`wined3d_texture_gl_upload_bo()`), format conversion/decompression/alpha-fixup in `wined3d_texture_gl_upload_data()`.
- Feature/quirk gates: `ARB_COPY_IMAGE`, `ARB_FRAMEBUFFER_SRGB`, `ARB_ES2_COMPATIBILITY`, `EXT_STENCIL_TWO_SIDE`, `EXT_TEXTURE_ARRAY`, `EXT_TEXTURE3D`, `ARB_TEXTURE_MULTISAMPLE`, `WINED3D_QUIRK_FBO_TEX_UPDATE`.
- Sampler/state setup: `wined3d_texture_gl_bind()`, `wined3d_texture_gl_apply_sampler_desc()`, swizzle via `wined3d_gl_texture_swizzle_from_color_fixup()`.

**Dependencies**
- Heavy use of `wined3d_private.h` state/resource APIs and `wined3d_gl.h` extension dispatch (`gl_info->supported[]`, `gl_ops`, `fbo_ops`).
- Depends on context lifecycle (`context_acquire/release/restore`) and location validity/invalidation contract across resource subresources.

**Integration role**
- Acts as the GL backend implementation behind common `wined3d_texture_ops`.
- Bridges D3D semantics (RT/DS clears, typeless-ish behavior, FVF-era assumptions) onto GL primitives (FBO blits, scissor clears, texture swizzles, PBO upload/download).
- Uses chained blitters to progressively fall back when an operation is unsupported by a faster path.

**Risks**
- Many `FIXME`/partial paths: multisample upload/download, depth-stencil drawable copies, format/box/pitch edge cases, some array/converted download cases.
- Complex location transitions can desync if validate/invalidate ordering is wrong.
- Typeless resolve via temporary textures is correct but expensive.
- Legacy/driver-specific behavior (NPOT, sRGB clears without `ARB_framebuffer_sRGB`, quirks) can cause subtle rendering differences.

**Study notes**
- Track one operation end-to-end by watching location bits before/after `load_location()` + blitter call.
- Compare fast path selection order: raw copy-image vs FBO blit vs fallback.
- Focus on full-clear optimization and when data is loaded vs only prepared.

---

## `sources/gaming/wine/dlls/wined3d/texture_vk.c`

**Purpose**
- Vulkan texture backend for wined3d: image/view creation, upload/download via transfer commands, layout/barrier management, delayed clear handling, and Vulkan blitter implementation.

**Important symbols / configuration**
- Texture view/swizzle: `wined3d_vk_swizzle_from_color_fixup()`, `wined3d_texture_vk_get_default_image_info()`.
- Image lifecycle: `wined3d_texture_vk_prepare_texture()` creates VkImage with usage/layout based on bind flags.
- Location ops: `wined3d_texture_vk_prepare_location()`, `wined3d_texture_vk_load_location()`, `wined3d_texture_vk_unload_location()`.
- Data transfer: `wined3d_texture_vk_upload_data()/download_data()` with per-plane helpers for planar formats.
- Clear path: `wined3d_texture_vk_clear()` and delayed clear in `vk_blitter_clear_rendertargets()` by marking `WINED3D_LOCATION_CLEARED`.
- Synchronization/layout: `wined3d_layout_from_bind_mask()`, `wined3d_texture_vk_barrier()`, `wined3d_texture_vk_make_generic()`.
- Blitter: `wined3d_vk_blitter_create()` and `vk_blitter_blit()` supporting raw copy, blit, and multisample resolve (including typeless/format-mismatch staging images).

**Dependencies**
- Vulkan helpers in `wined3d_vk.h`: command buffers, render-pass/framebuffer cache, buffer/image barrier utilities, format mappings.
- Same core resource/location framework from `wined3d_private.h`.

**Integration role**
- Vulkan-side implementation of generic texture ops and blitter chain node, providing GPU-native copies/clears with explicit synchronization.
- Converts D3D bind usage into Vulkan image layouts and access masks for correctness/perf.

**Risks**
- Several unsupported cases guarded by `FIXME`: multi-aspect conversions, many partial-box/offset conversions, multisample upload/download.
- Barrier/layout logic is subtle; wrong `bind_mask` tracking can cause hazards or unnecessary transitions.
- Typeless resolve fallback allocates temporary images; correctness-focused but can hurt performance.
- Delayed clears are format-sensitive (typeless/nonzero cases forced immediate), so clear behavior depends on view/resource format.

**Study notes**
- Read with a synchronization lens: every transfer path does pre/post image barriers plus BO barriers.
- Map how `texture_vk->layout` and `bind_mask` evolve across draw/blit/clear calls.
- Compare Vulkan delayed-clear strategy with GL immediate clear behavior for backend differences.

---

## `sources/gaming/wine/dlls/wined3d/vertexdeclaration.c`

**Purpose**
- Implements vertex declaration objects: creation/destruction/refcounting, validation/static analysis, and conversion from legacy FVF codes to modern declaration elements.

**Important symbols / configuration**
- Lifetime API: `wined3d_vertex_declaration_incref()/decref()`, deferred destroy via command stream.
- Validation helpers: `declaration_element_valid_ffp()` (FFP-compatible usage/format checks).
- Init path: `vertexdeclaration_init()` resolves formats, computes derived flags (`position_transformed`, `texcoords`, `diffuse`, etc.), enforces alignment and buffer-capability checks.
- FVF translation: `convert_fvf_to_declaration()` and `wined3d_vertex_declaration_create_from_fvf()` using `append_decl_element()`.

**Dependencies**
- Uses adapter format database (`wined3d_get_format`) and format capability bits (`WINED3D_FORMAT_CAP_VERTEX_ATTRIBUTE`).
- Depends on core threading/object-destruction infra (`wined3d_mutex`, CS destroy queue).

**Integration role**
- Normalizes vertex input layout metadata for downstream draw/input-assembler code.
- Preserves compatibility with legacy D3D FVF pipelines by converting to the same declaration model.

**Risks**
- Strict rejection (`E_INVALIDARG`) for unsupported formats or misalignment can break borderline apps.
- FVF conversion is table-driven and legacy-heavy; uncommon FVF combinations may be fragile.
- `declaration_element_valid_ffp()` is a compatibility gate and may lag obscure hardware/app expectations.

**Study notes**
- For debugging vertex input bugs, inspect generated offsets/alignment and `input_slot` stream usage first.
- Compare app-provided declaration vs FVF-converted declaration to spot semantic mismatches quickly.

