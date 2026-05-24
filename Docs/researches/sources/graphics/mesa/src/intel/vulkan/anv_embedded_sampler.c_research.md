# Research: sources/graphics/mesa/src/intel/vulkan/anv_embedded_sampler.c

Source group: `group-021554-ac0c56185125`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/anv_dgc_set.c`
- **Purpose**: Implements Vulkan `VK_EXT_device_generated_commands` indirect execution set lifecycle and descriptor materialization for Intel ANV (graphics push-constant descriptors, compute/RT execution-set entries).
- **Important symbols/configuration**:
  - `anv_vk_stage_to_dgc_stage`, `anv_vk_stages_to_generated_stages`: stage bit remapping between Vulkan and internal DGC enums.
  - `anv_write_gfx_indirect_descriptor`: populates graphics indirect descriptor, including per-stage push-constant slot metadata and mesh/task bindless inline dwords.
  - Workaround gates: `16011107343`, `22018402687`, `18019110168`; Gen9 draw param handling (`uses_firstvertex`, `uses_baseinstance`, `uses_drawid`).
  - `anv_Create/Destroy/UpdateIndirectExecutionSet*EXT`: object alloc/free and entry updates for compute and ray tracing bind points.
- **Dependencies**:
  - `anv_private.h`, `genX` descriptor writers, BRW prog-data helpers, relocation list utilities, BO allocator, Vulkan object helpers.
  - Hardware generation and workaround checks via `device->info`.
- **Integration role**:
  - Bridges compiled pipeline/shader metadata into GPU-consumable indirect execution set memory.
  - Feeds later command-buffer state flush paths (`cmd_buffer_flush_compute_state`, RT scratch sizing paths declared elsewhere).
- **Risks**:
  - Heavy reliance on `assert`/`UNREACHABLE`; malformed stage usage or bind maps could hard-fail in debug.
  - Descriptor final-command buffer size correctness depends on WA command size accounting.
  - Mixed compute/RT max scratch and ray query tracking must remain monotonic across updates.
- **Study notes**:
  - Follow data flow from `bind_map->push_ranges/inline_dwords` into `descriptor->push_constants`.
  - Cross-read with `genX(write_cs_descriptor)` and command-buffer compute flush code for end-to-end behavior.

## `sources/graphics/mesa/src/intel/vulkan/anv_embedded_sampler.c`
- **Purpose**: Device-global cache/refcount manager for “embedded samplers” emitted from pipeline bind maps.
- **Important symbols/configuration**:
  - Hash keying: `embedded_sampler_key_hash`, `embedded_sampler_key_equal`.
  - Lifetime: `anv_embedded_sampler_unref`, `anv_embedded_sampler_free`.
  - Device hooks: `anv_device_init_embedded_samplers`, `anv_device_finish_embedded_samplers`.
  - Lookup/build path: `anv_device_get_embedded_samplers` + `genX(emit_embedded_sampler)`.
- **Dependencies**:
  - Mesa hash table API, `simple_mtx` locking, dynamic state pool allocation/free, Vulkan allocators.
- **Integration role**:
  - Deduplicates sampler state objects shared across pipelines, reducing dynamic-state allocations and repeated sampler emission.
- **Risks**:
  - Error rollback loop appears suspicious: on allocation failure it unrefs `out_samplers[i]` inside `for (j < i)` instead of `out_samplers[j]`; likely cleanup bug risk.
  - Global lock covers allocation/emission path; can become contention hotspot under parallel pipeline creation.
- **Study notes**:
  - Verify `anv_embedded_sampler_ref` semantics and whether key memory is immutable after insertion.
  - Check callers’ ownership guarantees for `out_samplers[]`.

## `sources/graphics/mesa/src/intel/vulkan/anv_event.c`
- **Purpose**: Vulkan event object implementation (`Create/Destroy/Get/Set/Reset`) using dynamic-state memory as backing storage.
- **Important symbols/configuration**:
  - `anv_CreateEvent`: allocates event object + 64-bit state storage, initializes reset state.
  - `anv_GetEventStatus`: returns `VK_ERROR_DEVICE_LOST` if device lost, otherwise reads mapped 64-bit state.
  - `anv_SetEvent` / `anv_ResetEvent`: host-side writes to mapped state.
  - RMV instrumentation hooks: `ANV_RMV(event_create/resource_destroy, ...)`.
- **Dependencies**:
  - Vulkan object alloc/free helpers, ANV dynamic state pool.
- **Integration role**:
  - Provides lightweight host-visible synchronization primitive used by Vulkan command/control flow.
- **Risks**:
  - No explicit atomic ops/fences here; correctness relies on broader driver synchronization model.
  - Allocation failure of state pool is not separately checked after `anv_state_pool_alloc`.
- **Study notes**:
  - Confirm how event GPU-side signaling paths (if any) map to this state backing in other files.

## `sources/graphics/mesa/src/intel/vulkan/anv_formats.c`
- **Purpose**: Central format database and capability engine for ANV: VkFormat-to-ISL mapping, per-tiling feature bits, modifier handling, compatibility checks, and image/buffer/external-memory property queries.
- **Important symbols/configuration**:
  - Static format tables: `main_formats`, extension tables (`_4444_formats`, `ycbcr_formats`, `maintenance5_formats`, `_2plane_444_formats`), indexed via `anv_formats[]`.
  - Lookup/conversion: `anv_get_format`, `anv_get_format_plane`, `anv_get_format_aspect`.
  - Feature calculators:
    - `anv_get_image_format_features2` dispatcher.
    - `anv_get_color_format_features`, `anv_get_depth_stencil_format_features`, `get_buffer_format_features2`.
    - Atomic support logic `anv_format_supports_atomics`.
  - Modifier support and reporting: `anv_color_format_supports_drm_modifier_tiling`, `get_drm_format_modifier_properties_list(_2)`.
  - Compatibility/mutable-format handling: `anv_formats_are_compatible`, `anv_formats_gather_format_features`.
  - Public Vulkan entrypoints: `anv_GetPhysicalDeviceFormatProperties2`, `anv_GetPhysicalDeviceImageFormatProperties2`, sparse/external buffer property queries.
- **Dependencies**:
  - ISL format/layout APIs, DRM modifier info helpers, Vulkan format utilities/spec helpers, sparse-image helpers, external-memory/AHB helpers, device-info generation flags.
- **Integration role**:
  - Authoritative gatekeeper for what image/buffer formats and usage combinations are exposed and accepted across the driver.
  - Impacts feature advertisement, CTS behavior, image creation success/failure, and interop (DMA-BUF, AHB, modifiers).
- **Risks**:
  - High complexity and many policy branches (`tiling`, `usage`, `create_flags`, modifiers, compression, sparse, external handles) make regressions easy.
  - Numerous `FINISHME`/`TODO` notes indicate intentionally incomplete modifier/YUV/multiplanar paths.
  - Feature masking for emulated/NPOT/compressed formats is subtle; mistakes can expose unsupported usage or reject valid cases.
- **Study notes**:
  - Trace one format end-to-end: table entry → `anv_get_image_format_features2` → `anv_get_image_format_properties`.
  - Focus on modifier+aux+disjoint interactions and mutable-format `EXTENDED_USAGE` logic, as these are bug-prone.

## `sources/graphics/mesa/src/intel/vulkan/anv_gem.c`
- **Purpose**: KMD-dispatched GEM utility layer for real backends (i915/xe) plus PRIME fd/handle conversion helpers.
- **Important symbols/configuration**:
  - `anv_gem_wait/get_tiling/set_tiling`: switch on `device->info->kmd_type`.
  - `anv_gem_handle_to_fd`, `anv_gem_fd_to_handle`: DRM PRIME ioctls.
  - `anv_gem_import_bo_alloc_flags_to_bo_flags`: backend-specific BO flag translation.
  - `anv_stub_kmd_backend_get` weak/null here (real stub backend in separate file).
- **Dependencies**:
  - DRM ioctls, `intel_ioctl`, i915-specific implementations, backend vtable (`kmd_backend`).
- **Integration role**:
  - Thin abstraction between ANV memory code and kernel driver differences.
- **Risks**:
  - XE paths currently return sentinel failures for some ops (`wait/get_tiling`), so callers must tolerate unsupported operations.
  - Error style mixes negative errno and special values (`0` handle), requiring careful caller handling.
- **Study notes**:
  - Cross-check callers for consistent interpretation of return conventions per function.

## `sources/graphics/mesa/src/intel/vulkan/anv_gem_stubs.c`
- **Purpose**: Stub/fake KMD backend for non-real execution contexts (testing/fallback), providing dummy BO and queue ops.
- **Important symbols/configuration**:
  - Stub backend vtable in `anv_stub_kmd_backend_get`.
  - BO emulation via anonymous files: `stub_gem_create`, `stub_gem_create_userptr`, `stub_gem_mmap`, `stub_gem_close`.
  - Queue/submit stubs mostly return `VK_ERROR_UNKNOWN`; VM bind stubs return success.
  - Exported GEM APIs in this unit are mostly no-op or unreachable placeholders.
- **Dependencies**:
  - `util/anon_file.h`, POSIX fd/mmap/close, ANV backend interface types.
- **Integration role**:
  - Allows code paths expecting a backend interface to initialize/run without real kernel submission support.
- **Risks**:
  - Behavioral mismatch versus real KMD (e.g., always-success waits/tiling) can mask bugs.
  - `VK_ERROR_UNKNOWN` queue execution can trigger hard-to-diagnose failures if accidentally used in production-like paths.
- **Study notes**:
  - Verify build/runtime selection logic to ensure stub backend is never chosen for real GPU execution unintentionally.

## `sources/graphics/mesa/src/intel/vulkan/anv_genX.h`
- **Purpose**: Multi-include, generation-specialized declaration header for ANV `genX(...)` symbols, plus inline helpers/macros shared across gen-specific compilation units.
- **Important symbols/configuration**:
  - Large API surface for cmd-buffer flushing, state emission, descriptors, RT/compute helpers, workarounds, L3/URB setup, simple shader utilities.
  - Inline policy helpers:
    - `genX(push_constant_alloc_stages)` (forces FRAG and usually VERT).
    - Workaround toggles/checks (`cmd_buffer_ensure_wa_14018283232`, `need_wa_16014912113`, `cmd_buffer_set_coarse_pixel_active`, `cmd_buffer_post_dispatch_wa`, `cmd_buffer_rhwo_wa_14024015672`).
    - Push descriptor dirty handling `cmd_buffer_flush_push_descriptors`.
    - BTD timeout encoding `anv_get_btd_dispatch_timeout_counter`.
  - Gen-dependent macros for shader records/handlers (`anv_shader_get_bsr`, etc.) with `GFX_VERx10` branching.
- **Dependencies**:
  - Must be included via `anv_private.h`; depends on genxml structs, BRW prog-data, device info/workaround macros, ANV core structs.
- **Integration role**:
  - Contract boundary between common ANV logic and per-generation implementations; central to compile-time specialization.
- **Risks**:
  - Inline helpers mutate dirty-state bits and WA toggles; misuse/order bugs can cause subtle GPU state corruption.
  - Many compile-time branches (`#if INTEL_*`, `GFX_VERx10`) increase divergence across platforms.
- **Study notes**:
  - Treat as interface map: when tracing behavior, jump from declaration/inlines here to `genX` implementation files for target generation.

