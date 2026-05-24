# Research: sources/graphics/mesa/src/amd/vulkan/layers/radv_annotate_layer_gen.py

Source group: `group-020780-0df2683d99b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/layers/meson.build`
- **Purpose:** Defines build-time generation of `radv_annotate_layer.c`.
- **Important symbols/config:** `custom_target('radv_annotate')`, inputs `radv_annotate_layer_gen.py` + `vk_api_xml`, flag `--beta` from `with_vulkan_beta`.
- **Dependencies:** Python generator (`prog_python`), Vulkan XML, `vk_dispatch_table_gen_depend_files`.
- **Integration role:** Keeps annotate layer wrappers in sync with Vulkan API XML during Meson builds.
- **Risks:** Regeneration correctness depends on XML + helper deps being complete; stale dispatch-dependency wiring would generate outdated wrappers.
- **Study notes:** Trace where `radv_annotate_layer.c` is compiled and how `layer_dispatch.annotate` table is populated.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_annotate_layer_gen.py`
- **Purpose:** Generates C wrappers for Vulkan command-buffer commands that annotate command execution.
- **Important symbols/config:** `EXCLUDED_COMMANDS`, `TEMPLATE`, filter logic (`Cmd*`, non-alias, `void` return), suffix stripping (`EXT`/`KHR`/`2`) for dedup.
- **Dependencies:** `mako`, Vulkan XML parser helper `get_entrypoints_from_xml` from `../../../vulkan/util/vk_entrypoints.py`.
- **Integration role:** Produces wrappers that call `radv_cmd_buffer_annotate(...)` then forward to `device->layer_dispatch.annotate.*`.
- **Risks:** Dedup by stripped names may collapse distinct variants; manual exclude list can drift as API evolves.
- **Study notes:** Verify which commands are intentionally excluded and whether suffix-based dedup matches RADV dispatch conventions.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_app_workarounds.c`
- **Purpose:** Game-specific Vulkan behavior workarounds kept outside core driver logic.
- **Important symbols/config:**  
  - `metro_exodus_GetSemaphoreCounterValue`: ignores NULL semaphore and returns success.  
  - `no_mans_sky_CreateImageView`: zeroes D/S descriptor for illegal sampled/storage/input usage combination.  
  - `quantic_dream_UnmapMemory2`: no-op unmap for repeated map/unmap pattern.  
  - `rage2_CmdBeginRenderPass`: forces renderArea to framebuffer dimensions.  
  - `strange_brigade_CmdPipelineBarrier2`: patches broken barrier access mask before present.
- **Dependencies:** RADV handle helpers, `radv_device`, `radv_cmd_buffer`, `radv_image_view`, `vk_framebuffer`, app dispatch table (`layer_dispatch.app`).
- **Integration role:** Interposes selected Vulkan entrypoints for known problematic titles.
- **Risks:** Intentionally deviates from strict Vulkan behavior; one workaround mutates `pDependencyInfo` contents via cast; WA scope correctness depends on external app-selection logic.
- **Study notes:** Locate where each workaround function is conditionally installed by application detection.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_app_workarounds.h`
- **Purpose:** Declares app-workaround layer entrypoints.
- **Important symbols/config:** Prototypes for Metro Exodus, No Man’s Sky, Quantic Dream, RAGE2, Strange Brigade hooks.
- **Dependencies:** Vulkan core headers.
- **Integration role:** Interface used by dispatch-table setup code.
- **Risks:** Prototype drift if C implementations change.
- **Study notes:** Cross-check registration code that maps these symbols into `layer_dispatch.app`.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_ctx_roll_layer.c`
- **Purpose:** Context-roll diagnostic layer hooks around submit/present.
- **Important symbols/config:**  
  - `ctx_roll_QueuePresentKHR`: closes `device->ctx_roll_file` under `ctx_roll_mtx`.  
  - `ctx_roll_QueueSubmit2`: dumps submitted cmd streams (`cs_dump(..., RADV_CS_DUMP_TYPE_CTX_ROLLS)`).
- **Dependencies:** `radv_queue`, `radv_cmd_buffer`, device WS `cs_dump`, mutex utilities, `layer_dispatch.ctx_roll`.
- **Integration role:** Produces per-submit context-roll dumps and resets capture on present.
- **Risks:** File I/O in submit path can be expensive; capture lifecycle depends on external file-open logic.
- **Study notes:** Inspect who opens `ctx_roll_file` and when this layer is enabled.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_rmv_layer.c`
- **Purpose:** Emits RMV memory-trace tokens from selected Vulkan operations.
- **Important symbols/config:** Hooks for `QueuePresentKHR`, `FlushMappedMemoryRanges`, `InvalidateMappedMemoryRanges`, `SetDebugUtilsObjectNameEXT`.
- **Dependencies:** `vk_rmv_*` token APIs, `device->vk.memory_trace_data` enable flag + mutex, `layer_dispatch.rmv`.
- **Integration role:** Adds timeline/resource-name metadata to RMV traces while preserving app-facing success semantics.
- **Risks:** Name-buffer ownership depends on RMV token consumer; silent failure on OOM may reduce trace completeness; debug assert on `sType`.
- **Study notes:** Confirm token lifetime/free path for `token.name` in RMV backend.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_rra_layer.c`
- **Purpose:** Captures and tracks acceleration-structure/ray-history data for RRA tracing.
- **Important symbols/config:**  
  - Capture trigger/save in `rra_QueuePresentKHR` (writes `/tmp/<proc>_<timestamp>.rra`).  
  - Tracking structures created in `rra_CreateAccelerationStructureKHR` and cleaned in `rra_DestroyAccelerationStructureKHR`.  
  - `handle_accel_struct_write(...)` inserts barriers/events, tracks VA/size/type, optionally copies AS bytes into per-AS buffers (`copy_after_build`).  
  - Build/copy hooks: `rra_CmdBuildAccelerationStructuresKHR`, `rra_CmdCopyAccelerationStructureKHR`, `rra_CmdCopyMemoryToAccelerationStructureKHR`.  
  - Submit hook `rra_QueueSubmit2KHR` aggregates ray-history chunks and optionally dumps BVH stats.
- **Dependencies:** Hash tables/sets/dynarrays, RADV AS internals, events, memory/buffer allocation helpers, dispatch `layer_dispatch.rra`.
- **Integration role:** Interposes RT build/copy/submit/present to gather reproducible RRA artifacts.
- **Risks:** Frequent `DeviceWaitIdle` can stall heavily; assumes hash lookups always succeed in some paths; complex ownership of copied AS buffers and deferred-dead entries.
- **Study notes:** Map `device->rra_trace` lifecycle fields and lock discipline (`data_mtx`) across create/write/destroy/present/submit.

## `sources/graphics/mesa/src/amd/vulkan/layers/radv_sqtt_layer.c`
- **Purpose:** SQTT/RGP instrumentation layer: command markers, queue timing events, and pipeline/code-object registration.
- **Important symbols/config:**  
  - Marker emitters: general API/event/user/barrier/layout markers (`radv_write_*`, `radv_describe_*`).  
  - Submit/present hooks: `sqtt_QueueSubmit2`, `sqtt_QueuePresentKHR`, plus WSI path `radv_sqtt_wsi_submit` that injects timed command buffers.  
  - Pipeline registration: `radv_register_pipeline`, `radv_register_rt_pipeline`, `radv_unregister_records`, graphics shader relocation via `radv_sqtt_reloc_graphics_shaders`.  
  - Massive wrapper surface using `EVENT_MARKER*` and `API_MARKER*` macros around Vulkan commands.
- **Dependencies:** RADV pipeline/shader/cmd-buffer internals, `ac_sqtt`/`ac_rgp`, dynarray/list/mutex utilities, debug marker/debug utils entrypoints, dispatch `layer_dispatch.rgp`.
- **Integration role:** Produces profiler-consumable GPU/CPU correlation, command timeline markers, and shader/code-object metadata for RGP.
- **Risks:** High runtime overhead (extra cmd buffers, timestamp objects, locks, allocations); complicated error paths and state transitions (`sqtt_enabled`, `sqtt_triggered`, `trace_per_submit`); debug assertions enforce strict sequencing.
- **Study notes:** Follow capture state machine end-to-end, then validate record lifetimes for PSO correlation/loader/code-object lists during pipeline create/destroy.

