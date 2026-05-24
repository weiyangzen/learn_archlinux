# Research: sources/gaming/wine/dlls/wined3d/gl_compat.c

Source group: `group-019732-09df10f2bafe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/wined3d/ffp_hlsl.c`
- **Purpose:** Generates HLSL source that emulates D3D fixed-function vertex/pixel pipeline behavior, then compiles it to SM2 (`vs_2_a` / `ps_2_a`) bytecode via vkd3d-shader.
- **Important symbols/config:**
  - VS generation: `ffp_hlsl_generate_vertex_shader()`, `generate_lighting()`, `generate_lighting_footer()`.
  - PS generation: `ffp_hlsl_generate_pixel_shader()`, `generate_fragment_op()`, `get_fragment_op_arg()`.
  - Compile path: `compile_hlsl_shader()`, public entrypoints `ffp_hlsl_compile_vs()` / `ffp_hlsl_compile_ps()`.
  - Behavior is driven by `wined3d_ffp_vs_settings` / `ffp_frag_settings` and many `WINED3D_TOP_*`, `WINED3DTA_*`, texgen/fog enums.
- **Dependencies:** `wined3d_string_buffer` codegen helpers, constant-layout sync with `wined3d_ffp_vs_constants`, `vkd3d_shader_compile()`.
- **Integration role:** Core compatibility layer when apps use legacy fixed-function states; translates runtime FFP state into shader programs consumed by modern backends.
- **Risks/edge cases:**
  - Multiple `FIXME`/default branches for unhandled texgen, ops, sampler/texture types.
  - Constant struct layout must stay in sync with C-side structs; mismatch would corrupt shader inputs.
  - Lighting code contains explicit branching to avoid `pow()` on negative values / NaN propagation; compiler behavior sensitivity is acknowledged in comments.
- **Study notes:** This file is effectively a “state-to-shader compiler”; understanding starts with settings structs and how each flag toggles emitted source.

### FILE: `sources/gaming/wine/dlls/wined3d/gl_compat.c`
- **Purpose:** Installs runtime wrappers that emulate missing GL extensions on old drivers (`ARB_multitexture`, `EXT_fog_coord`).
- **Important symbols/config:**
  - Hook installer: `install_gl_compat_wrapper()`.
  - Multitexture shims: `wine_glMultiTexCoord*`, `wine_glActiveTexture`, `wine_glGet*` overrides.
  - Fog emulation hooks: `wine_glFogi/Fogf/Fog*v`, `wine_glEnable/Disable`, vertex/color/fogcoord interceptors.
  - Uses stored `old_*` function pointers to chain to original GL entrypoints.
- **Dependencies:** Current GL context via `wined3d_context_gl_get_current()`, GL ops tables in `wined3d_gl_info`, context-side fog state fields.
- **Integration role:** Safety net for capability gaps so higher-level D3D behavior keeps functioning instead of hard-failing on missing legacy GL features.
- **Risks/edge cases:**
  - Multitexture emulation only supports `GL_TEXTURE0`; use of higher units logs error and is unsupported.
  - Fog emulation is explicitly “not perfect” (documented interactions with shaders/texturing/lighting).
  - Fog blend computes `(fog_end - coord)/(fog_end - fog_start)` with no explicit zero-denominator guard.
- **Study notes:** This is function-pointer interception plus state tracking; read with `wined3d_gl_info` initialization to see when wrappers are selected.

### FILE: `sources/gaming/wine/dlls/wined3d/palette.c`
- **Purpose:** Implements `wined3d_palette` lifetime and palette entry management for paletted rendering paths.
- **Important symbols/config:**
  - Refcount/lifetime: `wined3d_palette_incref()`, `wined3d_palette_decref()`, `wined3d_palette_destroy_object()`.
  - Data access: `wined3d_palette_get_entries()`, `wined3d_palette_set_entries()`, `wined3d_palette_apply_to_dc()`.
  - Creation: `wined3d_palette_create()` + `wined3d_palette_init()`.
  - Flag-sensitive behavior: `WINED3D_PALETTE_8BIT_ENTRIES`, `WINED3D_PALETTE_ALLOW_256`.
- **Dependencies:** Device command stream (`wined3d_cs_finish/destroy_object`), Win32 `SetDIBColorTable()`.
- **Integration role:** Bridges DDraw/D3D palette APIs to internal color tables and GDI DC application.
- **Risks/edge cases:**
  - `set_entries()` does not validate `flags/start/count` bounds in this function (unlike `get_entries()`), so it relies on caller discipline.
  - `wined3d_cs_finish()` before updates can stall and affect performance.
  - When `ALLOW_256` is absent, entries 0 and 255 are forcibly overwritten (behavioral surprise if caller expects exact preservation).
- **Study notes:** Pay attention to 8-bit-entry mode semantics: only `rgbRed` is treated as index payload.

### FILE: `sources/gaming/wine/dlls/wined3d/query.c`
- **Purpose:** Full query/fence subsystem for both GL and Vulkan backends (event, occlusion, timestamp, SO stats, pipeline stats).
- **Important symbols/config:**
  - Common query API: `wined3d_query_get_data()`, `wined3d_query_issue()`, per-type `wined3d_query_ops`.
  - GL fence/query path: `wined3d_fence_*`, `*_query_ops_issue/poll()` implementations.
  - GL query-buffer optimization: `wined3d_query_buffer_queue_result()` with persistent mapped `GL_QUERY_BUFFER`.
  - Vulkan pooling path: `wined3d_query_pool_vk_*`, `wined3d_query_vk_issue/poll/destroy()`, specialized VK ops for event/timestamp.
  - Creation routing: `wined3d_query_gl_create()` / `wined3d_query_vk_create()`.
- **Dependencies:** GL extensions (`ARB_SYNC`, `ARB_OCCLUSION_QUERY`, `ARB_TIMER_QUERY`, etc.), Vulkan query/event APIs, command-stream flushing, context acquire/reacquire model.
- **Integration role:** Backend-specific implementation behind unified D3D-style query interface; heavily tied to command submission and cross-thread context ownership.
- **Risks/edge cases:**
  - Wrong-thread handling sometimes returns synthetic values (e.g., pretend signalled / nonzero), prioritizing robustness over exactness.
  - Extensive extension gating; unsupported capabilities return `WINED3DERR_NOTAVAILABLE`.
  - Query result timing relies on flush behavior and command-buffer lifecycle; subtle race/order issues are possible.
- **Study notes:** Start from `wined3d_query_get_data()` state machine, then trace per-backend `query_ops` and how `poll_in_cs` changes polling thread.

### FILE: `sources/gaming/wine/dlls/wined3d/resource.c`
- **Purpose:** Base resource object logic: validation, initialization, memory accounting, mapping utilities, draw-binding selection, and generic helpers shared by textures/buffers.
- **Important symbols/config:**
  - Lifecycle: `resource_init()`, `resource_cleanup()`, `resource_unload()`.
  - CPU memory: `wined3d_resource_prepare_sysmem()`, `wined3d_resource_free_sysmem()`.
  - Map helpers: `wined3d_resource_gl_storage_flags()`, `wined3d_resource_gl_map_flags()`, `resource_offset_map_pointer()`.
  - Format/bounds helpers: `wined3d_resource_check_box_dimensions()`, `wined3d_resource_get_sample_count()`.
  - Vulkan barrier helpers: `vk_access_mask_from_bind_flags()`, `vk_pipeline_stage_mask_from_bind_flags()`.
- **Dependencies:** Format capability tables (`format->caps/attrs`), device memory accounting APIs, CS object destruction, GL/VK enums.
- **Integration role:** Foundational validation and behavior contract for all concrete resource types; central to correctness of usage/access/bind combinations.
- **Risks/edge cases:**
  - Zero-sized resource logs error but does not fail immediately.
  - Strict compatibility checks can reject unusual but app-issued flag combos.
  - `wined3d_resource_memory_colour_fill()` has complex bpp paths; the 8/12/16-byte branch writes via `map->data` rather than the precomputed `dst`, worth auditing.
- **Study notes:** This is the policy layer; backend-specific resource files depend on these invariants being correct.

### FILE: `sources/gaming/wine/dlls/wined3d/resource.rc`
- **Purpose:** Resource script embedding multiple compute-shader HLSL files as `RCDATA`.
- **Important symbols/config:** Entries for UAV clear variants by dimension/type (`buffer`, `1d/2d/3d`, `array`, `float`/`uint`).
- **Dependencies:** Windows resource compiler/build pipeline; runtime code that loads these embedded blobs by name.
- **Integration role:** Packages shader source assets into the `wined3d` module for internal clear operations.
- **Risks/edge cases:**
  - Name mismatches between `.rc` entries and loader expectations break runtime shader retrieval.
  - Adding/removing HLSL files requires synchronized updates to this manifest.
- **Study notes:** Treat as an asset registry, not logic; cross-check with code that requests these resource IDs.

### FILE: `sources/gaming/wine/dlls/wined3d/sampler.c`
- **Purpose:** Sampler object abstraction and backend implementations (GL sampler objects / texture-state fallback, Vulkan `VkSampler` creation).
- **Important symbols/config:**
  - Lifetime/API: `wined3d_sampler_create()`, `wined3d_sampler_incref/decref()`, `wined3d_sampler_get_parent()`.
  - Common init: `wined3d_sampler_init()`.
  - GL path: `wined3d_sampler_gl_cs_init()`, `wined3d_sampler_gl_bind()`.
  - VK path: `wined3d_sampler_vk_cs_init()`, enum conversion helpers (`vk_filter_from_wined3d()`, etc.).
- **Dependencies:** Adapter ops for create/destroy, GL extension checks (`ARB_SAMPLER_OBJECTS`, anisotropy, minmax), Vulkan sampler/filter-minmax support.
- **Integration role:** Converts D3D sampler descriptors into backend-native sampler state and applies/binds at draw time.
- **Risks/edge cases:**
  - Vulkan path only maps a small fixed set of border colors; others hit `FIXME` fallback.
  - `mip_base_level` and `srgb_decode` are partially unsupported on Vulkan (`FIXME` paths).
  - GL fallback path (without sampler objects) mutates texture object state, which is more stateful/error-prone.
- **Study notes:** Descriptor translation coverage is key; compare D3D sampler capabilities vs backend feature gates to find behavior gaps.

