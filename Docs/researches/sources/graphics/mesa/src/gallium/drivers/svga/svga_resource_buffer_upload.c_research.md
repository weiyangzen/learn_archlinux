# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_buffer_upload.c

Source group: `group-021143-aba700e955ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_query.c`
- **Purpose:** Implements Gallium query lifecycle (`create/begin/end/get_result/destroy`), split across VGPU9 and VGPU10 paths, plus SVGA-internal HUD/stat queries.
- **Important symbols/config:** `struct svga_query`; VGPU9 helpers (`define_query_vgpu9`, `get_query_result_vgpu9`); VGPU10 shared query MOB allocator (`SVGA_QUERY_MEM_BLOCK_SIZE`, `SVGA_QUERY_MEM_SIZE`, `allocate_query*`); predication via `svga_render_condition`.
- **Dependencies:** `svga_context/screen/winsys`, `util_bitmask`, fence ops, command emitters (`SVGA3D_vgpu10_*`, `SVGA3D_*Query`).
- **Integration role:** Wires into `pipe_context` in `svga_init_query_functions`; streamout code reuses SO statistics queries from this module.
- **Risks:** Query memory block exhaustion/recycling complexity; recursive creation of occlusion predicate companion queries; fence/wait paths can stall; assertions rely on strict type/device capability invariants.
- **Study notes:** Track how `rebind.flags.query` is handled after context rebind; understand why occlusion counter gets an associated predicate query on DX10 hardware.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_rasterizer.c`
- **Purpose:** Creates/binds/deletes rasterizer state and translates Gallium rasterizer options to SVGA state objects.
- **Important symbols/config:** `svga_define_rasterizer_object`; translation helpers (`translate_fill_mode`, `translate_cull_mode`); fallback routing via `rast->need_pipeline` flags; SM5 v2 rasterizer command when multisample + GL4.3 capability.
- **Dependencies:** `svga_context/screen`, `util_bitmask`, `draw` fallback expectations, `SVGA3D_vgpu10_DefineRasterizerState` and `_v2`.
- **Integration role:** Populates `pipe.create/bind/delete_rasterizer_state`; sets dirty flags (`SVGA_NEW_RAST`, stipple/DSA related flags) consumed by state emission.
- **Risks:** Front/back fill-mode mismatches force software decomposition; wide lines/stipple/smooth behavior depends on caps and debug toggles; object ID handling depends on flush/retry recovery.
- **Study notes:** Follow interactions between `need_pipeline_*_str` reasons and draw-module fallback decisions.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_sampler.c`
- **Purpose:** Manages sampler states and sampler views at pipe level, including vgpu10 sampler object definition and per-stage binding.
- **Important symbols/config:** wrap/filter/comparison translators; `define_sampler_state_object` creates up to two IDs for compare/non-compare variants; `svga_set_sampler_views` maintains `flag_srgb`/`flag_1d`.
- **Dependencies:** `svga_resource_texture`, `svga_sampler_view`, format utilities, winsys command interface.
- **Integration role:** Updates `svga->curr.sampler*` and dirty bits (`SVGA_NEW_SAMPLER`, `SVGA_NEW_TEXTURE_BINDING`, `SVGA_NEW_TEXTURE_FLAGS`, optional framebuffer collision revalidation).
- **Risks:** Pre-VGPU10 only fragment-stage support; compare-mode dual-state logic can desync if ID lifecycle mishandled; resource collision path is subtle and performance-sensitive.
- **Study notes:** Validate sampler/view unbind behavior (`start=0,num=0` CSO quirk) and texture-const dirtying for RECT/BUFFER targets.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_streamout.c`
- **Purpose:** Implements stream-output object creation/binding/deletion and SO target management; also provides query-based workaround support for draw-auto cases.
- **Important symbols/config:** `svga_define_stream_output` chooses DX10 vs SM5 define/bind path; declaration-gap insertion via invalid register entries; SO query helpers (`svga_create/begin/end/get_primcount...`).
- **Dependencies:** shader metadata (`svga_shader`/TGSI semantics), buffer handles, query API from `svga_pipe_query`.
- **Integration role:** Binds SO state (`SetStreamOutput`, `SetSOTargets`), tracks current SO and stream masks, coordinates SO statistics queries during transitions/resume.
- **Risks:** Declaration construction is sensitive to offsets/components/stream indices; query start/stop ordering can regress primcount correctness; resumed targets (`offset=-1`) alter query behavior.
- **Study notes:** Pay attention to SM5-only multi-stream behavior and `buffer_stream` encoding used by draw-auto fallback paths.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_ts.c`
- **Purpose:** Tessellation stage state plumbing (TCS/TES create/bind/delete + default tess levels + patch vertex count).
- **Important symbols/config:** `svga_set_tess_state`, `svga_set_patch_vertices`, `svga_create_tcs_state`, `svga_create_tes_state`.
- **Dependencies:** common shader infrastructure (`svga_create_shader`, variants, `svga_set_shader`), `nir_to_tgsi`.
- **Integration role:** Registers tess callbacks in `pipe_context`; dirty flags (`SVGA_NEW_TCS`, `SVGA_NEW_TES`) drive later state emission.
- **Risks:** Delete paths assume parent-chain/variant invariants and must unbind currently bound hardware variants correctly.
- **Study notes:** Compare with VS/GS/FS shader modules for consistent variant lifetime handling.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_vertex.c`
- **Purpose:** Handles vertex buffer and vertex-element state setup, including format translation and fallback markers for unsupported fetch formats.
- **Important symbols/config:** `translate_vertex_format_to_decltype`; `define_input_element_object` (VGPU10 element layout); adjustment bitmasks (`adjust_attrib_*`, `attrib_is_pure_int`, etc.).
- **Dependencies:** format translation (`svga_translate_vertex_format_vgpu10`), bitmask IDs, command emit for element layouts.
- **Integration role:** Writes `SVGA_NEW_VBUFFER`/`SVGA_NEW_VELEMENT`; provides data used by draw/VS paths for hardware vs software vertex fetch handling.
- **Risks:** Unsupported formats silently shift to `need_swvfetch`; per-attribute adjustment flags must match shader-side fixups.
- **Study notes:** Cross-check `VF_*` flags usage with shader variant key generation.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_pipe_vs.c`
- **Purpose:** Vertex shader state lifecycle and draw-module shader object handling.
- **Important symbols/config:** `svga_create_vs_state`, `svga_bind_vs_state`, `svga_delete_vs_state`; dummy shader hook (`get_dummy_shader`); generated GS cleanup coupling.
- **Dependencies:** core shader framework, draw module (`draw_create/delete_vertex_shader`), streamout object cleanup.
- **Integration role:** Updates current VS and sampler-use flags; unbinds generated GS when switching VS to keep pipeline consistent.
- **Risks:** VS may own generated GS and stream-output objects; delete ordering matters to avoid leaks or stale hw bindings.
- **Study notes:** Trace how VS variants are keyed and bound relative to vertex declarations and streamout state.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_public.h`
- **Purpose:** Minimal public entrypoint header for creating an SVGA Gallium screen.
- **Important symbols/config:** `svga_screen_create(struct svga_winsys_screen *sws)`.
- **Dependencies:** forward declarations for `pipe_screen` and `svga_winsys_screen`.
- **Integration role:** External target-facing API boundary.
- **Risks:** None in-file; correctness depends on ABI stability of winsys interface.
- **Study notes:** Start here when tracing driver bring-up from target loaders.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource.c`
- **Purpose:** Top-level resource dispatch for create/import/cap-check and context/screen resource function initialization.
- **Important symbols/config:** `svga_resource_create`, `svga_resource_from_handle`, `svga_can_create_resource`, init functions for pipe/screen callbacks.
- **Dependencies:** buffer/texture modules, format translation, winsys `surface_can_create`.
- **Integration role:** Central `pipe_screen` resource hooks; increments failed-allocation HUD counter on create failure.
- **Risks:** format modifier handling is effectively ignored except debug print; unsupported format translation short-circuits create feasibility.
- **Study notes:** Use as map to resource submodules (`*_buffer*` and `*_texture*`).

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource.h`
- **Purpose:** Small header exposing resource init entrypoints.
- **Important symbols/config:** `svga_init_screen_resource_functions`, `svga_init_resource_functions`.
- **Dependencies:** forward declarations only.
- **Integration role:** Connects screen/context initialization code to resource subsystem.
- **Risks:** Minimal.
- **Study notes:** Useful for locating initialization call graph.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_buffer.c`
- **Purpose:** Buffer map/unmap/flush/readback/destroy/create logic, including transfer synchronization semantics.
- **Important symbols/config:** `svga_buffer_transfer_map/unmap/flush_region`; `need_buf_readback`; `svga_buffer_create` and `svga_user_buffer_create`; `svga_resource_destroy` buffer path.
- **Dependencies:** upload subsystem, host surface helpers, winsys map/unmap/fence/flush paths, mutex protection (`swc_mutex`).
- **Integration role:** Implements `pipe_context` buffer transfer hooks and contributes to resource destruction.
- **Risks:** Complex synchronization matrix (`DISCARD`, `UNSYNCHRONIZED`, `DONTBLOCK`, persistent/coherent); misordering can cause stalls/data hazards.
- **Study notes:** Read alongside `svga_resource_buffer_upload.c` to understand deferred DMA patch-and-flush model.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_buffer.h`
- **Purpose:** Core buffer data structures and inline helpers for buffer storage/state management.
- **Important symbols/config:** `struct svga_buffer`, `struct svga_buffer_surface`, range tracking (`SVGA_BUFFER_MAX_RANGES`), storage checks (`svga_buffer_has_hw_storage`), map/unmap helpers.
- **Dependencies:** screen/context/winsys types, pipe resource types.
- **Integration role:** Shared contract between map logic and upload/host-surface management modules.
- **Risks:** Reference/lifetime discipline is critical (pending DMA, list links, surface-state transitions).
- **Study notes:** Understand `bind_flags` superset semantics and multi-surface compatibility model.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_buffer_upload.c`
- **Purpose:** Deferred buffer upload engine: range coalescing, command reservation, DMA/UPDATE_GB_IMAGE patching, host-surface compatibility/recreation.
- **Important symbols/config:** `svga_buffer_add_range`, `svga_buffer_upload_command/flush`, `svga_buffer_handle`, `svga_buffer_validate_host_surface`, compatibility rules for bind flags.
- **Dependencies:** context command FIFO reserve/commit, surface cache create/destroy, list of dirty buffers, host vs guest-backed paths.
- **Integration role:** Bridges CPU writes to GPU-visible buffer content with minimal command overhead and late patching.
- **Risks:** High complexity around pending DMA ownership/context, range saturation behavior, incompatible bind transitions (e.g., SO vs constant/UAV).
- **Study notes:** Key module for debugging stale buffer data or unexpected readbacks; inspect `force_coherent` fast paths.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_buffer_upload.h`
- **Purpose:** Public prototypes for buffer upload/host-surface operations.
- **Important symbols/config:** APIs for create/destroy/recreate host surface, validate bind transitions, add/flush ranges.
- **Dependencies:** `svga_context`, `svga_screen`, `svga_buffer`.
- **Integration role:** Interface used by buffer map and command emission sites.
- **Risks:** Header typo in guard comment (`SVGA_BUFFER_H`) is cosmetic only.
- **Study notes:** Use as index of upload-related operations.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_texture.c`
- **Purpose:** Texture creation/import, transfer map/unmap (DMA/direct/upload-buffer), readback/update commands, mipmap generation, upload-buffer manager lifecycle.
- **Important symbols/config:** `svga_texture_transfer_map_*` trio; `svga_texture_create`; typeless-format selection rules; `svga_texture_generate_mipmap`; `svga_texture_transfer_map_can_upload`.
- **Dependencies:** winsys surface map/readback/transfer commands, format utilities, vmw surface layout helpers, upload manager (`u_upload`), backed-view propagation.
- **Integration role:** Implements texture transfer hooks and texture resource creation/destruction interactions with views/surfaces.
- **Risks:** Many mode branches (GB vs non-GB, coherent, imported, upload fallback) increase hazard for sync bugs; array/cube layer handling is subtle; typeless conversions affect bind compatibility.
- **Study notes:** Follow `surface_state` and dirty/rendered tracking carefully; it drives readback/update decisions and performance.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_resource_texture.h`
- **Purpose:** Texture resource/transfer structure definitions, inline dirty/rendered bookkeeping, and API declarations.
- **Important symbols/config:** `struct svga_texture`, `struct svga_transfer`, `SVGA_MAX_TEXTURE_LEVELS`, helpers like `svga_set_texture_dirty`, `svga_define_texture_level`.
- **Dependencies:** pipe/context types, surface cache key types.
- **Integration role:** Shared state model for texture mapping, view aging, and backing-surface management.
- **Risks:** `defined/dirty` arrays are face/slice indexed; incorrect indexing causes hard-to-find corruption.
- **Study notes:** Read inline helper semantics before touching transfer or view validation code.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_sampler_view.c`
- **Purpose:** Pre-VGPU10 sampler-view object creation/caching/validation/destruction with partial-mip views.
- **Important symbols/config:** `svga_get_tex_sampler_view`, `svga_validate_sampler_view`, `svga_destroy_sampler_view_priv`; one cached view per texture.
- **Dependencies:** texture view surface creation/copy helpers, mutexed texture cache access, debug reference system.
- **Integration role:** Supplies view handles for legacy path; validates/copied data when texture levels changed since view creation.
- **Risks:** Intentional no texture ref from view (to avoid cycles) requires strict external lifetime ordering.
- **Study notes:** Focus on `age/view_age` coherence and copy-on-validate mechanism.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_sampler_view.h`
- **Purpose:** Sampler-view struct and API declarations, including reference helper.
- **Important symbols/config:** `struct svga_sampler_view` fields (`min_lod/max_lod`, `age`, `handle`), `svga_sampler_view_reference`.
- **Dependencies:** pipe reference utilities, cache key types.
- **Integration role:** Contract between sampler code, texture code, and surface/view management.
- **Risks:** `svga_sampler_view_reference` assumes valid pointer semantics; misuse can break lifetime/debug reference tracking.
- **Study notes:** Keep in mind documented invariant: texture must outlive referenced sampler views.

