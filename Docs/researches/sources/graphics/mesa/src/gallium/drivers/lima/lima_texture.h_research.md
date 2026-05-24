# Research: sources/graphics/mesa/src/gallium/drivers/lima/lima_texture.h

Source group: `group-021055-67d91e25384f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_screen.h`
- **Purpose:** Core driver “screen” interface/state definition for Lima Gallium driver; exposes driver-wide capabilities, memory/cache bookkeeping, and creation entrypoint.
- **Important symbols/configuration:**
  - Debug bitmask flags: `LIMA_DEBUG_*` (`GP`, `PP`, `DUMP`, `SINGLE_JOB`, `DISK_CACHE`, etc.) via global `lima_debug`.
  - Runtime tunables (externs): `lima_ctx_num_plb`, `lima_plb_max_blk`, `lima_ppir_force_spilling`, `lima_plb_pp_stream_cache_size`.
  - BO cache bucket sizing: `MIN_BO_CACHE_BUCKET` (4KB) to `MAX_BO_CACHE_BUCKET` (4MB), `NR_BO_CACHE_BUCKETS`.
  - Prebaked PP clear shader words: `PP_CLEAR_PROGRAM`.
  - `struct lima_screen` fields: FD/GPU identity, PP count, BO handle/flink tables, BO cache lists+locks, transfer slab pool, PP register allocator, shared PP buffer offsets, growable heap support flag, `disk_cache`.
- **Dependencies:** Gallium `pipe_screen`, Mesa util containers/locks/cache (`slab`, `list`, `disk_cache`, `u_thread`), renderonly path.
- **Integration role:** Central per-device object consumed by context/resource/job paths; anchors BO lifetime/cache policy and shared PP buffer layout used by draw/clear flows.
- **Risks:** Global debug/tuning variables can create hidden behavior coupling; BO cache correctness depends on lock discipline across users.
- **Study notes:** Track where `lima_screen_create()` initializes `bo_handles`, `bo_cache_buckets`, and `pp_buffer` offsets to understand memory ownership and teardown guarantees.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_state.c`
- **Purpose:** Implements Gallium context state callbacks (create/bind/delete/set) and wires them in `lima_state_init`.
- **Important symbols/configuration:**
  - Dirty-bit driven state tracking: `ctx->dirty |= LIMA_CONTEXT_DIRTY_*`.
  - `lima_set_framebuffer_state()` optionally forces flush under `LIMA_DEBUG_SINGLE_JOB`, copies FB state, invalidates `ctx->job`.
  - CSO wrappers for ZSA/rasterizer/blend/vertex elements store Gallium structs in Lima-specific containers.
  - Vertex buffers via `util_set_vertex_buffers_mask`; count from `util_last_bit(enabled_mask)`.
  - Viewport logic reconstructs left/right/top/bottom and depth range (`util_viewport_zmin_zmax`), honoring rasterizer clip flags.
  - Constant buffer path assumes `index == 0` and user-memory constants (`assert(!cb->buffer)`).
  - Sampler/sampler-view binding assumes `start == 0`; tracks compact `num_samplers`/`num_textures`.
- **Dependencies:** `lima_context.h`, `lima_screen.h`, `lima_format.h`, `lima_resource.h`, Gallium util helpers and state types.
- **Integration role:** Main bridge from Gallium frontend state changes to Lima backend compilation/command emission via dirty flags.
- **Risks:** Several hard assumptions enforced by `assert` (single CBUF slot, no nonzero start slots, user-only constants); `lima_set_polygon_stipple()` is a no-op.
- **Study notes:** Follow consumers of each dirty bit (likely draw/program/job code) to see actual hardware packet updates and validate unsupported-state behavior.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_texture.c`
- **Purpose:** Builds Lima texture descriptors from Gallium sampler/view/resource state and uploads descriptor lists for PP jobs.
- **Important symbols/configuration:**
  - `lima_texture_desc_set_res()` fills dimensions/format/layout/stride/mip addresses; applies `first_layer` and `mrt_idx` offset to mip0.
  - `pipe_wrap_to_lima()` maps Gallium wrap enums to Lima HW values, with nearest-filter workarounds for clamp variants.
  - `lima_update_tex_desc()` packs full sampler+resource descriptor:
    - target dimensionality/cubemap,
    - LOD min/max/bias and mip filter,
    - min/mag filter bits,
    - anisotropy,
    - wrap modes,
    - border color with linear->sRGB conversion when texture format is sRGB,
    - nearest+no-mip special LOD bias tweak.
  - Descriptor size currently fixed to `sizeof(struct lima_texture_descriptor_packed)`.
  - `lima_update_textures()`:
    - acquires current job,
    - flushes previous writers per bound texture,
    - adds texture BOs as `LIMA_SUBMIT_BO_READ`,
    - regenerates descriptor buffer only when `LIMA_CONTEXT_DIRTY_TEXTURES`.
  - `lima_tex_list_size` is 64-byte header area holding descriptor VA list entries.
- **Dependencies:** Lima job/context/resource/BO/format/pack utilities, Gallium util math/transfer/format helpers, DRM UAPI constants.
- **Integration role:** Critical bindless-like indirection layer from Gallium texture state to PP command stream memory consumed during fragment processing.
- **Risks:** Assumes sampler count constraints and compact slot usage; descriptor pointer arithmetic/layout coupling is fragile if packed struct format changes; state-update ordering must preserve flush-before-read hazards.
- **Study notes:** Cross-check descriptor fields with `genxml/lima_pack` definitions and PP parser dump output to verify exact bit semantics.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_texture.h`
- **Purpose:** Public interface for texture descriptor/resource setup and texture-state upload.
- **Important symbols/configuration:** Declares `lima_texture_desc_set_res()` and `lima_update_textures()`, includes `genxml/lima_pack.h` for descriptor struct types.
- **Dependencies:** Implicitly relies on `struct lima_context`, `struct pipe_resource`, and packed descriptor definitions.
- **Integration role:** Shared contract used by draw/program/job paths to materialize texture metadata.
- **Risks:** Header does not include forward declarations for all parameter types directly; depends on include order in consumers.
- **Study notes:** Verify all call sites pass coherent `first_level/last_level/layer/mrt_idx` semantics, especially for MRT and array textures.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_util.c`
- **Purpose:** Debug dump/logging helpers plus small geometry utility (`damage rect union`).
- **Important symbols/configuration:**
  - `struct lima_dump { FILE *fp; int id; }`.
  - Dump creation gated by `LIMA_DEBUG_DUMP`; output path from env `LIMA_DUMP_FILE` (default `lima.dump`).
  - Staging file naming: `*.staging.%04d`; finalized on free to `*.%04d` using frame counter.
  - Parse-backed dump routines for shader/VS/PLBU/RSW/texture descriptors call `lima_parser` decoders.
  - `_lima_dump_command_stream_print()` writes formatted prefix + hex/float blob.
  - `lima_damage_rect_union()` expands scissor bounds via min/max merges.
- **Dependencies:** `lima_parser`, `lima_screen` (for debug flag), Mesa util/debug/memory/box, Gallium state/defines, libc stdio/varargs/time.
- **Integration role:** Primary observability path for command stream introspection and debugging; used during job submission/dump instrumentation.
- **Risks:** Static counters (`dump_id`, `frame_count`) are process-global and not synchronized; rename failures only log to stderr.
- **Study notes:** Inspect where dump lifecycle starts/ends per frame/job to understand file naming and potential multi-context interleaving.

### `sources/graphics/mesa/src/gallium/drivers/lima/lima_util.h`
- **Purpose:** Utility API declarations and dump-print macro wrapper.
- **Important symbols/configuration:**
  - `LIMA_PAGE_SIZE 4096`.
  - Dump API declarations (`create/free`, parser-print helpers, command-stream printer macro).
  - Macro `lima_dump_command_stream_print` guards null `dump` before calling vararg backend.
  - Damage-rect union function prototype.
- **Dependencies:** `<stdint.h>`, `<stdbool.h>`, forward declaration of `pipe_scissor_state`.
- **Integration role:** Shared header used broadly by draw/job/texture paths for conditional debug output and rect tracking.
- **Risks:** Declares `lima_dump_next()` but implementation is not present in provided file set snippet (could be elsewhere or stale declaration).
- **Study notes:** Check for dead declarations and confirm whether `lima_dump_next()` is intentionally removed/unused.

### `sources/graphics/mesa/src/gallium/drivers/lima/meson.build`
- **Purpose:** Build manifest for Lima Gallium driver sources, generated NIR algebraic pass, and optional tools.
- **Important symbols/configuration:**
  - `files_lima`: explicit source list for IR passes, core driver modules, parser/util/texture/blit/fence, etc.
  - `custom_target('lima_nir_algebraic.c')` generated from `ir/lima_nir_algebraic.py`.
  - `liblima` static library links against `dep_libdrm`, NIR headers/utils, and `idep_lima_pack`.
  - `driver_lima` dependency exports `-DGALLIUM_LIMA` and links `liblima`, `liblimawinsys`, `libpanfrost_shared`.
  - Optional `lima_disasm` tool and `drm-shim` subdir gated by feature flags.
- **Dependencies:** Meson variables from parent build (`inc_*`, `idep_*`, `with_tools`, `prog_python`, etc.).
- **Integration role:** Defines how Lima compiles into Mesa Gallium and how auxiliary tooling is built/installed.
- **Risks:** Manual source list is maintenance-sensitive; missing new source files can silently exclude functionality from builds.
- **Study notes:** When adding modules, update `files_lima` and verify dependency edges (`idep_lima_pack`, panfrost shared linkage) remain minimal and correct.

