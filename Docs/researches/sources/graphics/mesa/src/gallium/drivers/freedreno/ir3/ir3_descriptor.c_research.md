# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_descriptor.c

Source group: `group-021044-9604fffcb9a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_cache.c`
- **Purpose:** Runtime cache mapping `(shader state objects + ir3_shader_key + extra program-state bits)` to backend `ir3_program_state` objects.
- **Important symbols/config:** `key_hash()` (`XXH32` over full `ir3_cache_key`), `key_equals()` (`memcmp` full key), `ir3_cache_lookup()`, `ir3_cache_invalidate()`, `ir3_cache_funcs::{create_state,destroy_state}` callbacks.
- **Dependencies:** Mesa hash table (`_mesa_hash_table_*`), ralloc, `ir3_get_shader()`, `ir3_shader_variant()`, `ir3_trim_constlen()`, `ir3_shader_passthrough_tcs()`, binning-vs selection (`ir3_has_binning_vs`).
- **Integration role:** Central join point between Gallium shader CSOs and per-gen program state creation; ensures variant selection/safe-constlen handling happens once per unique key.
- **Risks:** Key hashing/equality over full struct relies on stable struct layout/padding; `ir3_cache_invalidate()` removes only first matching entry then returns (verify whether multiple cached entries can reference same `stobj`, else stale entries/UAF risk); cache is in-memory only and unbounded by policy here.
- **Study notes:** Lookup flow is two-pass variant resolution (`safe_constlen=false` then selective `true`), plus separate binning VS rules on a6xx+ to match const-state compatibility.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_cache.h`
- **Purpose:** Public cache API and key/state contracts for IR3 program-state caching.
- **Important symbols/config:** `struct ir3_cache_key` (5 stage CSO pointers + `ir3_shader_key` + `clip_plane_enable` + `patch_vertices`), base `struct ir3_program_state` carrying key copy, `struct ir3_cache_funcs`.
- **Dependencies:** `pipe/p_state.h` (`PIPE_MAX_CLIP_PLANES`), `ir3_shader.h` types.
- **Integration role:** Defines backend extension point: each GPU-gen program object subclasses `ir3_program_state` and plugs create/destroy callbacks.
- **Risks:** Key includes raw pointers, so lifetime and invalidation correctness are critical; bitfield width tied to Gallium compile-time constant.
- **Study notes:** The “copy key into state” pattern is mandatory because callers pass stack keys into lookup.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_const.h`
- **Purpose:** Shared inline/template logic for emitting shader constants, UBO/image metadata, driver params, immediates, and streamout addresses into command stream.
- **Important symbols/config:** Required per-gen hooks (`is_stateobj`, `emit_const_user`, `emit_const_bo`, `emit_const_ptrs`), core emitters (`ir3_emit_user_consts`, `ir3_emit_ubos`, `ir3_emit_immediates`, `ir3_emit_driver_params`, `ir3_emit_cs_driver_params`, `emit_common_consts`), `ring_wfi()` barrier behavior.
- **Dependencies:** Deep freedreno state (`fd_context`, `fd_ringbuffer`, `fd_resource`, uploaders, `mem_to_mem`), `ir3_const_state()` allocations, NIR/IR3 metadata (`ubo_state`, immediate state, driver-param structs).
- **Integration role:** This is the main CPU-side constant binding path used by per-gen draw/dispatch emit code; enforces compiler-driver ABI for const register layout.
- **Risks:** Many alignment/size truncation assumptions (`vec4` alignment, `constlen` bounds); pre-a6xx vs a6xx+ divergent behavior (UBO ptrs vs UBO state); incorrect dirty-bit handling can leave stale state when using draw-state objects.
- **Study notes:** Read alongside compiler constant-allocation code (`IR3_CONST_ALLOC_*`) to understand why offsets/ranges are computed and how “safe constlen” variants avoid overflow.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_descriptor.c`
- **Purpose:** NIR lowering pass that rewrites bindful SSBO/image intrinsics to IR3 bindless descriptor accesses.
- **Important symbols/config:** `lower_intrinsic()`, descriptor base offsets (`IR3_BINDLESS_SSBO_OFFSET`, `IR3_BINDLESS_IMAGE_OFFSET`), modulo clamp by `IR3_BINDLESS_DESC_COUNT`, `nir_bindless_resource_ir3`.
- **Dependencies:** NIR builder/pass infra, descriptor layout helpers from `ir3_descriptor.h`.
- **Integration role:** Applied during shader creation (gen >= 6 in this code set) before backend compile; normalizes IO model for hardware descriptor path.
- **Risks:** Assumes driver controls descriptor-set space and `shader->info.uses_bindless == false`; modulo prevents OOB faults but silently remaps invalid indices, which can mask app bugs.
- **Study notes:** `store_ssbo` source-index special case is easy to miss; buffer source is operand 1 there, 0 for other handled intrinsics.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_descriptor.h`
- **Purpose:** Defines bindless descriptor layout limits and stage→descriptor-set mapping.
- **Important symbols/config:** `IR3_BINDLESS_SSBO_COUNT=32`, `IR3_BINDLESS_IMAGE_COUNT=32`, combined `IR3_BINDLESS_DESC_COUNT`, `ir3_shader_descriptor_set()` mapping (graphics stages 0..4, compute/kernel 0).
- **Dependencies:** `ir3_shader.h` for `mesa_shader_stage`.
- **Integration role:** Shared contract between NIR lowering and compiler/screen options (including FB-read descriptor reservation in FS set).
- **Risks:** Hardcoded 32-slot limits are tied to state object masks (`uint32_t`); increasing requires broader plumbing changes.
- **Study notes:** Fragment stage reserves top image slot(s) for framebuffer-read descriptors via screen init options, so “32 images” is not fully app-usable in FS.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_gallium.c`
- **Purpose:** Gallium-facing IR3 shader lifecycle: create/delete shader CSOs, async initial variant compilation, NIR finalization hooks, compiler/screen init, and a few runtime helpers.
- **Important symbols/config:** `ir3_shader_state` wrapper with `util_queue_fence ready`; `initial_variants_synchronous()` decision (`debug_message`, `SHADERDB`, `SERIALC`); `create_initial_variants*`; `ir3_shader_variant()` wrapper clearing unused key bits; screen options (`lower_base_vertex`, `push_ubo_with_preamble`, bindless FB-read slot).
- **Dependencies:** Gallium/NIR/TGSI conversion, freedreno screen/context/util_queue/BO APIs, IR3 compiler/shader/cache/descriptor passes.
- **Integration role:** Entry point wiring for `pipe_context` shader callbacks and `pipe_screen` shader compile controls; bridges API shaders to IR3 variants and uploaded GPU binaries.
- **Risks:** Async compile requires strict lifetime handling (mitigated via `util_queue_drop_job` + fence); variant BO cleanup spans main + binning variants; correctness depends on cache invalidation on CSO delete.
- **Study notes:** Critical runtime path is `ir3_get_shader()` blocking on fence before variant use; `ir3_fixup_shader_state()` marks dirty stages when key transitions imply variant switch, preventing mismatched pipeline state.

### `sources/graphics/mesa/src/gallium/drivers/freedreno/ir3/ir3_gallium.h`
- **Purpose:** Public Gallium-side IR3 interface declarations and small shader utility helpers.
- **Important symbols/config:** creation/deletion APIs, `ir3_get_shader()`, `ir3_fixup_shader_state()`, screen/prog init/fini, `ir3_point_sprite()` helper for FS input classification.
- **Dependencies:** IR3 shader types, Gallium `pipe_*`, freedreno utility macros/annotations (`assert_dt`).
- **Integration role:** Header boundary used by freedreno pipeline code to interact with IR3 shader objects without exposing internals.
- **Risks:** `ir3_point_sprite()` relies on slot conventions (`VARYING_SLOT_TEX0..7`, `VARYING_SLOT_PNTC`); mismatched caller expectations could mis-handle coord replacement.
- **Study notes:** Keep in mind `struct ir3_shader_state` is intentionally opaque; callers must go through `ir3_get_shader()` to synchronize async compilation before dereference.

