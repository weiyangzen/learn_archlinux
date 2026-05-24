# Research: sources/graphics/mesa/src/vulkan/runtime/vk_meta_copy_fill_update.c

Source group: `group-021829-f7d415e9ed12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_instance.c`
- Purpose: Implements core Vulkan instance lifecycle/runtime glue: init/finish, extension enumeration, proc-address resolution, physical-device discovery, loader ICD negotiation, and optional RenderDoc capture control.
- Important symbols/config:
  - `vk_instance_init` validates API version rules, enables requested instance extensions, installs common entrypoints, sets debug callback lists/mutexes, and parses trace env vars (`MESA_VK_TRACE`, `MESA_VK_TRACE_PER_SUBMIT`, `MESA_VK_TRACE_FRAME`, `MESA_VK_TRACE_TRIGGER`).
  - `vk_instance_get_proc_addr` enforces Vulkan dispatch visibility rules (instance/extensions/API version) and serves ICD helper symbols (`vk_icd*`).
  - Physical device path: `enumerate_physical_devices*`, fallback to DRM via `drmGetDevices2` + `try_create_for_drm`.
  - Loader interface negotiation via `vk_icdNegotiateLoaderICDInterfaceVersion`, with global `vk_icd_version` default `7`.
- Dependencies: Vulkan runtime tables (`vk_dispatch_*`), debug utilities/report, physical-device trampolines, libdrm, optional RenderDoc (`dlopen/dlsym`), optional GLSL singleton.
- Integration role: This is the instance “hub” connecting loader-facing entrypoints with driver dispatch tables and platform enumeration.
- Risks:
  - Multiple early-return paths in init: generally cleaned, but maintenance risk if future fields need teardown wiring.
  - RenderDoc path assumes successful `dlopen`/`dlsym`/API fetch before dereference; weak defensive checks.
  - Loader version global state (`vk_icd_version`) is process-global and mutable.
- Study notes: Follow call chain from `vkCreateInstance` wrapper into `vk_instance_init`, then map how `enabled_extensions`/`app_info.api_version` gate `vkGet*ProcAddr`.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_instance.h`
- Purpose: Defines base `vk_instance` structure and public runtime helpers used by drivers.
- Important symbols/config:
  - `struct vk_instance`: allocator, app info, supported/enabled extension tables, dispatch table, debug callback state, physical-device management callbacks, tracing flags, optional RenderDoc fields.
  - Physical device callback contract: `enumerate`, `try_create_for_drm`, `destroy`.
  - `enum vk_trace_mode` currently includes `VK_TRACE_MODE_RMV`.
- Dependencies: debug report/utils types, dispatch tables, extension tables, threading/mutex/list utilities.
- Integration role: Shared ABI-like base struct for Mesa Vulkan drivers to reuse common instance behavior.
- Risks:
  - Contract-heavy callbacks: incorrect driver implementations can break enumeration/destruction invariants.
  - Thread-safety depends on correct use of embedded mutexes across drivers.
- Study notes: Read this with `vk_instance.c`; most fields map directly to init/finish behavior and loader-entrypoint filtering.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_limits.h`
- Purpose: Central compile-time limits for common Vulkan runtime/meta paths.
- Important symbols/config:
  - Pipeline/layout/meta limits (`MESA_VK_MAX_*`), notably `MESA_VK_MAX_COLOR_ATTACHMENTS=8`, `MESA_VK_MAX_PUSH_CONSTANT_RANGES=14`.
  - Limits are justified with spec/VUID notes and observed ecosystem data comments.
- Dependencies: basic integer macros/types only.
- Integration role: Shared constants used across meta pipeline construction and runtime bounds assumptions.
- Risks:
  - Hard-coded limits must stay aligned with evolving Vulkan features/extensions.
  - Comments indicate empirical assumptions (gpuinfo snapshots); may age.
- Study notes: Track usages of `MESA_VK_MAX_COLOR_ATTACHMENTS` and push-constant range limits in meta files.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_log.c`
- Purpose: Implements Vulkan runtime logging/error reporting bridging Mesa logs, `VK_EXT_debug_utils`, and `VK_EXT_debug_report`.
- Important symbols/config:
  - `__vk_log_impl`: normalizes object/instance context, emits to Mesa logging by severity, constructs callback payloads, forwards to debug utils/report callbacks.
  - `vk_object_for_error`: maps error domain to best object scope (instance/physical/device/object).
  - `__vk_errorv`/`__vk_errorf`: standardized warning-level error emission with `VkResult` strings.
- Dependencies: object model (`vk_object_base`), queue/cmd-buffer labels, enum-to-string helpers, ralloc, Mesa logging.
- Integration role: Shared diagnostics path for runtime and drivers using `vk_log*`/`vk_error*` macros.
- Risks:
  - Assumes object metadata validity (`client_visible`, `device` links); bad object lifetime can corrupt logging path.
  - Mixed debug/report callback behavior can hide issues in non-debug builds unless `enable_debug_logging` is set.
- Study notes: Trace how `VK_LOG_OBJS` macros feed object arrays here; understand callback data assembly for labels/object names.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_log.h`
- Purpose: Declares logging/error APIs and provides macros that auto-inject file/line/object context.
- Important symbols/config:
  - `VK_LOG_OBJS(...)`, `VK_LOG_NO_OBJS(instance)` argument-packing helpers.
  - Severity/type wrappers: `vk_logd/i/w/e`, `vk_perf`.
  - Error wrappers: `vk_error`, `vk_errorf`.
  - `vk_debug_ignored_stype` helper for pNext unknown-struct diagnostics.
- Dependencies: `vk_instance.h`, enum string helpers, Mesa logging.
- Integration role: Front door used broadly by runtime/driver code for consistent diagnostics.
- Risks:
  - Macro-heavy API can hide argument misuse at compile-time (especially object lifetime/type expectations).
- Study notes: Pair with `vk_log.c` to understand how object count + pointer array conventions are interpreted.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta.c`
- Purpose: Core meta-object cache and common object/pipeline creation helpers for internal meta operations.
- Important symbols/config:
  - Cache keying by `(VkObjectType + opaque key bytes)` via hash table/mutex.
  - `vk_meta_lookup_object` / `vk_meta_cache_object` implement lock-protected deduplicated caching with race handling.
  - Helpers to create/get samplers, descriptor set layouts, pipeline layouts, graphics/compute pipelines, and temporary cmd-scoped buffers/views.
  - Rectangle-list pipeline path injects generated NIR VS/GS and dynamic viewport/scissor.
- Dependencies: device dispatch table, NIR creation helpers, hash table, stack-array macros, vk_meta object destroy helpers.
- Integration role: Shared infrastructure consumed by clear/blit/copy/fill/update meta implementations.
- Risks:
  - Cache race behavior destroys loser object; correctness depends on robust `vk_meta_destroy_object`.
  - In `vk_meta_create_graphics_pipeline`, color blend fallback sets `cb_info.sType` to multisample enum (looks suspicious/likely typo).
- Study notes: Understand cache key design first; all meta ops rely on stable key schemas for pipeline/object reuse.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta.h`
- Purpose: Public interface/types for Vulkan meta operations (clear/blit/copy/resolve/fill/update helpers).
- Important symbols/config:
  - `struct vk_meta_device`: cache, pipeline cache, behavior flags (`use_layered_rendering`, `use_gs_for_layer`, etc.), function hooks (`cmd_bind_map_buffer`, draw helpers), buffer WG tuning table.
  - Key namespace `enum vk_meta_object_key_type` (core + driver offset space).
  - `struct vk_meta_copy_image_properties` and `struct vk_meta_rendering_info` shape copy/rendering behaviors.
- Dependencies: internal extension defs, limits, object/util headers, shader enums.
- Integration role: Contract between common runtime meta code and per-driver setup/callback implementations.
- Risks:
  - Several behaviors depend on driver-populated knobs/callbacks; wrong initialization can silently degrade correctness/perf.
- Study notes: Use as index of available meta operations and required driver hooks before diving into implementation files.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_blit_resolve.c`
- Purpose: Implements image blit and resolve via generated fragment shaders + dynamic rendering, including depth/stencil and multisample resolve modes.
- Important symbols/config:
  - `vk_meta_blit_key`/`vk_meta_blit_push_data` define pipeline cache identity + shader transform inputs.
  - `build_blit_shader` dynamically builds NIR for color/depth/stencil sampling and resolve (`SAMPLE_ZERO`, `AVERAGE`, `MIN`, `MAX`).
  - `do_blit` sets push descriptors, creates src/dst internal views, configures rendering attachments, binds pipeline, draws volume rects.
  - Handles stencil export fallback via iterative discard (`stencil_as_discard`) when direct stencil export unavailable.
- Dependencies: meta pipeline/layout cache helpers, vk_format helpers, dynamic rendering, NIR builder.
- Integration role: Backend for `vk_meta_blit_image*`, `vk_meta_resolve_image*`, and rendering resolve path.
- Risks:
  - Complex aspect combinations and stencil fallback loops are correctness-sensitive.
  - Per-region/per-aspect internal view creation can add overhead if caching misses are frequent.
- Study notes: Start with `vk_meta_resolve_image2` defaults/flags, then trace into `do_blit` to see actual rendering execution model.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_clear.c`
- Purpose: Implements meta clear operations for attachments and images using generated fragment shaders and draw-based clears.
- Important symbols/config:
  - `vk_meta_clear_key` encodes render state + cleared aspects for pipeline caching.
  - `build_clear_shader` emits outputs only for cleared color attachments, push-constant-driven clear colors.
  - `vk_meta_clear_attachments` chooses rect/volume draw strategy; sorts many rects by layer for cache friendliness.
  - Image clear flow: create internal image views per subresource/layer, begin rendering, invoke attachment clear path.
- Dependencies: meta draw hooks, dynamic rendering, image/view helpers, NIR builder.
- Integration role: Shared clear backend for dynamic rendering clears and image clear commands.
- Risks:
  - In `vk_meta_clear_rendering`, stencil clear assignment uses `depthStencil.depth` for stencil value (appears likely bug).
  - Several error paths mark TODO instead of explicit command-buffer error propagation.
- Study notes: Compare `vk_meta_clear_rendering` vs `clear_image_level_layers`; same clear primitive reused in two contexts.

## FILE: `sources/graphics/mesa/src/vulkan/runtime/vk_meta_copy_fill_update.c`
- Purpose: Implements meta copy/update/fill for buffer↔buffer, image↔buffer, image↔image using generated compute/fragment shaders and per-format conversion logic.
- Important symbols/config:
  - Key structs: `vk_meta_copy_buffer_key`, `vk_meta_copy_buffer_image_key`, `vk_meta_copy_image_key`, plus push-constant payload structs.
  - NIR helpers for tex/image derefs, format conversion (`nir_format_pack/unpack`), depth/stencil component placement, coordinate trimming across view types.
  - Two execution paths for some ops: graphics draw path and compute dispatch path (`bind_point`-selected).
  - Workgroup sizing and region alignment logic (`copy_id_range`, tile-based WG selection, chunk-size selection for buffer copies).
  - Validation helpers for aspect-mask legality, including multi-planar YCbCr constraints.
- Dependencies: command/device/pipeline/image/buffer runtime layers, NIR format conversion, util format descriptions.
- Integration role: Heavy-lift data movement engine used by meta-level copy/fill/update commands, relying on `vk_meta_device` tuning/hooks.
- Risks:
  - High complexity in format/aspect/view handling; subtle bugs likely in edge formats (DS interleaving, multiplane, non-1D/2D cases).
  - Performance is sensitive to tile/workgroup heuristics and cache key granularity.
  - Correctness depends on robust format compatibility assumptions (`format_is_supported` only RGB/SRGB in some paths).
- Study notes: Study by operation family in order: buffer copy/fill, buffer-image, image-image; each has distinct pipeline/layout/descriptor/push-constant setup patterns.

