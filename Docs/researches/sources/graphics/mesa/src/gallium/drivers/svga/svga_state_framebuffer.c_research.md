# Research: sources/graphics/mesa/src/gallium/drivers/svga/svga_state_framebuffer.c

Source group: `group-021144-c55382e8097a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_screen.c`
- **Purpose:** Creates/initializes `pipe_screen` for SVGA, advertises Gallium caps/shader caps/compute caps, wires fence/query/logging hooks, and handles screen teardown.
- **Important symbols/config:** `svga_screen_create`, `svga_init_screen_caps`, `svga_init_shader_caps`, `svga_get_compiler_options`; NIR option sets (`COMMON_OPTIONS`, `VGPU10_OPTIONS`); env/debug toggles (`SVGA_DEBUG`, `SVGA_GL43`, `SVGA_MSAA`, `SVGA_NO_LOGGING`, `SVGA_EXTRA_LOGGING`, surface/sampler-view debug flags).
- **Dependencies:** Strongly depends on winsys (`svga_winsys_screen` callbacks: `get_cap`, `surface/shader/fence` ops, `host_log`, `get_hw_version`), Gallium `pipe_screen`, NIR, SVGA3D capability enums/constants.
- **Integration role:** Root capability gate for the whole driver; decides VGPU9 vs VGPU10/SM5/GL4.3 paths, shader IR support, limits, and runtime behavior (format support function pointer swap, depth-format selection).
- **Risks:** Many fallback defaults if cap queries fail; mismatched host/device caps can misreport features. GL4.3 enablement is additionally forced off if `forcedSampleCount < 4`. Static `name[100]` string in `svga_get_name` is shared storage.
- **Study notes:** Read this first when debugging “feature missing” or “wrong GLSL level”; this file defines the top-level policy and most environment-controlled behavior.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_screen.h`
- **Purpose:** Defines `struct svga_screen` (driver-private `pipe_screen` subclass) and key persistent per-screen state.
- **Important symbols/config:** Capability fields (`haveProvokingVertex`, `max_const_buffers`, `ms_samples`, etc.), debug bitfields, depth format remap slots, cache object (`svga_host_surface_cache`), HUD counters, mutexes.
- **Dependencies:** Includes Gallium `pipe_screen`, threading utilities, and `svga_screen_cache.h`.
- **Integration role:** Shared state hub used by initialization, resource management, shader setup, and runtime state emission.
- **Risks:** Bitfield-heavy debug/cap layout can be easy to misuse if new features are added without careful initialization.
- **Study notes:** Keep this header aligned with `svga_screen_create` initialization paths; many invariants are established there.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_screen_cache.c`
- **Purpose:** Implements host surface cache for reusing freed surfaces/buffers and reducing create/destroy churn.
- **Important symbols/config:** `svga_surface_size`, cache lookup/add/shrink/flush lifecycle; lists (`empty`, `validated`, `invalidated`, `unused`) and hash buckets; limit constants enforced from header.
- **Dependencies:** Winsys surface/fence APIs, list/mutex helpers, format sizing (`svga_format_size`), SVGA command path for `InvalidateGBSurface`.
- **Integration role:** Called from resource create/destroy paths; also participates during context flush (`svga_screen_cache_flush`) to move entries between state lists and issue invalidations.
- **Risks:** Concurrency/list integrity critical; relies on fence signaling correctness. Special-case “buffer size=0 in accounting” intentionally excludes VBO/IBO from cache-byte limit, which can skew memory pressure behavior.
- **Study notes:** Understand entry state machine (documented in header) before changing eviction/invalidation logic; flush-time behavior can impact command buffer pressure.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_screen_cache.h`
- **Purpose:** Declares surface cache key/entry/cache structures and public cache APIs.
- **Important symbols/config:** `SVGA_HOST_SURFACE_CACHE_BYTES` (16 MiB), `SVGA_HOST_SURFACE_CACHE_SIZE` (1024 entries), `SVGA_HOST_SURFACE_CACHE_BUCKETS` (256), `svga_host_surface_cache_key` bitfields.
- **Dependencies:** SVGA register headers, Gallium list/thread primitives.
- **Integration role:** Contract between resource code and cache implementation for cacheable surface lifecycle.
- **Risks:** Key bitfield packing and `memcmp`/hashing semantics require deterministic initialization; stale/undefined bits can cause misses or incorrect hits.
- **Study notes:** Any key schema change must keep hashing/comparison behavior safe and fully initialized.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_shader.c`
- **Purpose:** Core shader utility and lifecycle code: generic mask/remap helpers, compile-key common population, variant lookup/creation/definition/bind/destruction, shader rebinding.
- **Important symbols/config:** `svga_init_shader_key_common`, `svga_compile_shader`, `svga_define_shader`, `svga_set_shader`, `svga_rebind_shaders`; format return-type/swizzle handling; UAV/raw-buffer key metadata population.
- **Dependencies:** TGSI/NIR conversion (`nir_to_tgsi`), shader info scan helpers, winsys shader create/destroy and command emit APIs, bitmask allocator.
- **Integration role:** Central bridge between high-level shader state and SVGA bytecode objects (legacy define or GB/DX define+bind).
- **Risks:** Key-building complexity is high (sampler dedup, compare-in-shader, image/UAV indexing); subtle mismatch causes shader-variant cache misses or wrong codegen. Error paths must clear IDs/resources correctly.
- **Study notes:** For rendering bugs tied to textures/UAVs/samplers, inspect `svga_init_shader_key_common` first; many behavior switches are encoded there.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_shader.h`
- **Purpose:** Declares shader data model: compile key, token key, shader/variant structs, shader info, and helper APIs/inlines.
- **Important symbols/config:** `struct svga_compile_key` (large cross-stage variant key), `svga_shader_variant`, stage-specific variant wrappers, `svga_shader_info`, `svga_shader_too_large`, `svga_shader_type`.
- **Dependencies:** Context/state headers, TGSI scan types, shader enums, streamout types.
- **Integration role:** ABI for all stage emitters and compiler paths; variant identity is `memcmp` over full compile key.
- **Risks:** `memcmp` equality on full struct means every bit must be initialized; padding or partially-set fields can create nondeterministic variant behavior.
- **Study notes:** When adding key fields, ensure all constructors zero-initialize and all relevant paths populate fields consistently.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_shader_buffer.c`
- **Purpose:** Manages shader storage/atomic buffer bindings, UAV creation, resource validation, and optional SRV-raw binding path for SSBO-like usage.
- **Important symbols/config:** `svga_set_shader_buffers`, `svga_set_hw_atomic_buffers`, `svga_validate_shader_buffer_resources`, `svga_shader_buffer_bind_srv`, `svga_shader_buffer_unbind_srv`, `svga_create_uav_buffer`.
- **Dependencies:** GL4.3-capable path only (`svga_have_gl43`), UAV manager (`svga_create_uav`, `svga_destroy_uav`), buffer handle functions, command context rebinding.
- **Integration role:** Feeds per-stage shader buffer state used later by shader-key generation and tracked-state emission.
- **Risks:** Uses bitmasks and per-stage counts; off-by-one/start/num mistakes can leave stale bindings. Marks buffers as UAV for readback semantics, affecting sync behavior.
- **Study notes:** This file sets CPU-side binding state; actual device emission occurs in tracked-state code.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_shader_buffer.h`
- **Purpose:** Declares shader buffer state struct and public functions for init/cleanup/validation/UAV/SRV raw operations.
- **Important symbols/config:** `struct svga_shader_buffer` with `desc`, `resource`, `handle`, `uav_index`, `writeAccess`.
- **Dependencies:** Consumed by context/state/shader code.
- **Integration role:** Shared type contract across buffer binding logic and shader key/emission logic.
- **Risks:** `uav_index` sentinel usage (`-1` in unsigned field) depends on consistent interpretation.
- **Study notes:** Keep sentinel handling consistent across all call sites.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state.c`
- **Purpose:** State tracker orchestrator: defines tracked-atom pipelines by hardware generation, runs dirty-state updates, and emits static initial device state.
- **Important symbols/config:** Atom lists (`hw_draw_state_vgpu9/vgpu10/sm5/gl43`, `compute_state`), `svga_update_state`, `svga_update_compute_state`, `svga_init_tracked_state`.
- **Dependencies:** `svga_tracked_state` atoms from many modules; hwtnl flush and retry macros.
- **Integration role:** Central scheduler ensuring state emission order and dependency handling before draws/dispatch.
- **Risks:** Atom ordering is correctness-critical; wrong ordering can cause stale bindings or compile keys built from outdated state.
- **Study notes:** For “state changed but not reflected” bugs, inspect dirty-bit flow here and chosen atom list for current capability level.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state.h`
- **Purpose:** Declares tracked-state interface, dirty-level constants, and public state-update/reemit APIs.
- **Important symbols/config:** `struct svga_tracked_state { name, dirty, update }`, `SVGA_STATE_*` levels, extern declarations for all atoms.
- **Dependencies:** Shared by all state modules.
- **Integration role:** Registry-like contract that lets `svga_state.c` compose pipeline-specific atom arrays.
- **Risks:** Missing/incorrect extern or dirty mask declarations can silently break state scheduling.
- **Study notes:** Use this as the index of where each dirty bit is consumed.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_constants.c`
- **Purpose:** Emits shader constants/constant-buffers and extra synthesized constants (prescale, clip planes, unnormalized texcoord scales, image sizes, etc.).
- **Important symbols/config:** `emit_consts_vgpu9`, `emit_consts_vgpu10`, `emit_constbuf_vgpu10`, `emit_constbuf`; raw-buffer SRV path (`svga_emit_rawbuf`, `svga_need_rawbuf_srv` atom).
- **Dependencies:** Current shader variants (`extra_const_start`, compile key fields), upload manager, buffer mapping, DX constant buffer commands/SRV commands.
- **Integration role:** Connects shader variant expectations to actual bound constants/resources; drives both draw and compute constant paths.
- **Risks:** Alignment constraints (16/256-byte), size clamping, and rawbuf-vs-constbuf dual binding are easy failure points. Incorrect offset/size can yield subtle shader misreads.
- **Study notes:** Most cross-feature constant bugs (UBO/raw buffer/images/prescale) converge here; inspect per-stage “extra constant” builders.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_cs.c`
- **Purpose:** Compute-shader tracked atom: builds CS compile key, compiles/looks up variant, binds/unbinds compute shader.
- **Important symbols/config:** `make_cs_key`, `emit_hw_cs`, atom `svga_hw_cs`.
- **Dependencies:** `svga_init_shader_key_common`, grid dispatch state (`grid_info`), optional indirect-grid readback via buffer map.
- **Integration role:** Compute equivalent of VS/FS/GS state emitters; triggers `SVGA_NEW_CS_VARIANT` on shader switch.
- **Risks:** Indirect dispatch reads CPU-side buffer during key creation; synchronization assumptions matter.
- **Study notes:** CS variant churn/perf issues often come from key fields (`grid_size`, `mem_size`, resource bindings).

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_framebuffer.c`
- **Purpose:** Emits framebuffer/render target/depth bindings, viewport/scissor/clip-plane state, and rebind/paging paths.
- **Important symbols/config:** `emit_fb_vgpu9`, `emit_fb_vgpu10`, `svga_reemit_framebuffer_bindings`, `svga_rebind_framebuffer_bindings`, `get_viewport_prescale`, atoms `svga_hw_framebuffer`, `svga_hw_viewport`, `svga_hw_scissor`, `svga_hw_clip_planes`.
- **Dependencies:** Surface/view validation, propagation helpers, SVGA render-target and viewport commands, rasterizer/primitive state.
- **Integration role:** Core raster pipeline state emission; also computes prescale constants consumed by shader-constant emission.
- **Risks:** Backed/alternate view lifecycle and propagation on unbind are subtle; viewport prescale math is complex and bug-prone for flips/clamps/degenerate cases.
- **Study notes:** For coordinate-space/render-target mismatch bugs, study `get_viewport_prescale` and vgpu9/vgpu10 divergence.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_fs.c`
- **Purpose:** Fragment shader state atom: builds FS compile key, handles fallback dummy shader, compiles/binds variants, and rebind logic.
- **Important symbols/config:** `make_fs_key`, `emit_hw_fs`, `svga_reemit_fs_bindings`, `svga_get_compiled_dummy_fragment_shader`.
- **Dependencies:** Current VS/GS/TES outputs, raster/depth/blend/framebuffer/sampler state, shader-common key init.
- **Integration role:** Determines final FS variant identity from many pipeline toggles (twoside, alpha-test, sprite coord, shadow compare quirks, white-fragment workaround).
- **Risks:** Key complexity is high; small state changes may trigger many variants. Dummy fallback mutates shader token pointer, so ownership/lifetime assumptions are sensitive.
- **Study notes:** If FS recompiles too often or shading is wrong under specific blend/depth formats, inspect `make_fs_key` decisions.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_gs.c`
- **Purpose:** Geometry shader state atom: builds GS key, manages stream-output selection, compiles/binds variants.
- **Important symbols/config:** `make_gs_key`, `emit_hw_gs`, `svga_get_compiled_dummy_geometry_shader` (currently stubbed dummy).
- **Dependencies:** VS outputs, raster sprite/clip settings, prescale state, streamout helpers.
- **Integration role:** Optional mid-pipeline shader stage for VGPU10+; also handles point/wide-point and viewport-index-related key fields.
- **Risks:** Dummy GS fallback is effectively unavailable (`get_dummy_geometry_shader` returns `NULL`), so GS compile failure has less graceful recovery than FS.
- **Study notes:** GS behavior is tightly coupled to transform/streamout setup done elsewhere (`svga_need_tgsi_transform` atom).

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_need_swtnl.c`
- **Purpose:** Decides whether to use software TNL/pipeline assistance via tracked atoms.
- **Important symbols/config:** `update_need_swvfetch`, `update_need_pipeline`, `update_need_swtnl`; atoms `svga_update_need_*`.
- **Dependencies:** Vertex element capabilities, rasterizer flags, primitive type, VS/FS semantics, VGPU generation checks.
- **Integration role:** Feeds foundational dirty bits (`SVGA_NEW_NEED_*`) that alter downstream atom behavior and shader/vdecl paths.
- **Risks:** Decision logic mixes multiple conditions and debug overrides (`force_swtnl`, `no_swtnl`), so mode flapping can happen if state transitions are not coherent.
- **Study notes:** First stop when diagnosing unexpected software fallback or performance regressions.

### `sources/graphics/mesa/src/gallium/drivers/svga/svga_state_rss.c`
- **Purpose:** Emits blend/depth-stencil/rasterizer/render-state (RSS) to hardware; supports both legacy VGPU9 render states and VGPU10 state objects.
- **Important symbols/config:** `emit_rss_vgpu9`, `emit_rss_vgpu10`, macros `EMIT_RS/EMIT_RS_FLOAT`, helper state-object selectors (`get_no_cull_rasterizer_state`, `get_no_depth_stencil_test_state`, alt forced-sample rasterizer IDs).
- **Dependencies:** Current blend/depth/raster/framebuffer/primitive state; state object IDs; command emit APIs.
- **Integration role:** Final fixed-function state programming before draw; handles rasterizer-discard, integer-RT blending disable, and no-attachment multisample forcedSampleCount path.
- **Risks:** VGPU9 cached RS shadow must stay coherent with command success/failure; forced alternate rasterizer object creation can fail and block draws.
- **Study notes:** For culling/depth/blend mismatches, compare vgpu9 dynamic RS diffing vs vgpu10 object binding paths.

