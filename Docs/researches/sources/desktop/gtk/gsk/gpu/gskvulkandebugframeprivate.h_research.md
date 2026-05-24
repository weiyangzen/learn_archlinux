# Research: sources/desktop/gtk/gsk/gpu/gskvulkandebugframeprivate.h

Source group: `group-010502-d1b8f91f3581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderer.h`
- **Purpose:** Public type declaration for `GskGpuRenderer`, a `GskRenderer` subclass.
- **Important symbols/config:** `GSK_TYPE_GPU_RENDERER`, cast/check macros, `gsk_gpu_renderer_get_type()`, autoptr cleanup macro.
- **Dependencies:** `gdk/gdk.h`, `gsk/gskrenderer.h`, GObject type system.
- **Integration role:** Public API boundary used by backend-specific GPU renderers.
- **Risks:** Minimal here; most behavior is private/virtualized elsewhere.
- **Study notes:** Start here to map public vs private renderer surfaces.

## `sources/desktop/gtk/gsk/gpu/gskgpurendererprivate.h`
- **Purpose:** Internal class/instance layout and renderer backend vfunc contract.
- **Important symbols/config:** `GskGpuRendererClass` fields `frame_type`, `profile_frame_type`, `optimizations`; vfuncs `get_device`, `create_context`, `make_current`, `save_current`, `restore_current`, `get_backbuffer`.
- **Dependencies:** `gskgputypesprivate.h`, `gskrendererprivate.h`.
- **Integration role:** Connects generic GPU renderer logic to GL/Vulkan device/context implementations.
- **Risks:** ABI-sensitive internal layout; optimization flags “not overridable” requires subclass discipline.
- **Study notes:** Central place to understand renderer backend responsibilities.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderpass.c`
- **Purpose:** Core GPU render-pass state machine: transforms, clipping/scissoring, clip masks, blend/opacity/global-uniform updates.
- **Important symbols/config:** `EPSILON`, `GSK_GPU_MIN_SCALE`, `GskGpuRenderPass` lifecycle (`new/free`), global dirty bits (`pending_globals`), transform push/pop, clip mask fallback path.
- **Dependencies:** Many GPU ops (`globals`, `scissor`, `blend`, `color`, `border`, `texture`), clip/transform utilities, GDK color state, Graphene, Cairo.
- **Integration role:** High-level orchestration layer that decides whether clipping can stay cheap (scissor/rect) or must render mask offscreen.
- **Risks:** Complex state transitions (clip+mask+opacity+transform), precision/rounding edge cases, fallback correctness, offscreen growth/scale heuristics.
- **Study notes:** Trace `push_*`/`pop_*` symmetry and `pending_globals` mutations first; then study `gsk_gpu_render_pass_draw_clip_mask()` as the fallback hub.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderpassop.c`
- **Purpose:** Defines begin/end render-pass ops for command stream, with GL and Vulkan execution.
- **Important symbols/config:** `GskGpuRenderPassOp`, `GskGpuFramePassEndOp`, Vulkan load-op mapping, Vulkan layout mapping by `GskRenderPassType`.
- **Dependencies:** GPU op framework, GL image/framebuffer binding, Vulkan command/state/image helpers.
- **Integration role:** Bridges logical pass boundaries from `gskgpurenderpass.c` into backend command buffers.
- **Risks:** Vulkan barrier/layout transitions must match shader reads/writes; GL `flip_y` handling must stay consistent with scissor and globals.
- **Study notes:** Compare begin/end op behavior across GL vs Vulkan to understand backend invariants.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderpassopprivate.h`
- **Purpose:** Private declarations for render-pass begin/end op emitters.
- **Important symbols/config:** `gsk_gpu_render_pass_begin_op()`, `gsk_gpu_render_pass_end_op()`.
- **Dependencies:** `gskgputypesprivate.h`, `gsktypes.h`.
- **Integration role:** API used by render-pass manager to enqueue pass boundary ops.
- **Risks:** Caller must provide valid clear color when `LOAD_OP_CLEAR`.
- **Study notes:** Thin header; behavior lives in `gskgpurenderpassop.c`.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderpassprivate.h`
- **Purpose:** Private struct/API for render-pass mutable state and push/pop storage objects.
- **Important symbols/config:** `GskGpuGlobals` bitmask, `struct _GskGpuRenderPass` fields (`blend`, `opacity`, `offset`, `projection`, `scale`, `modelview`, clip/scissor/mask).
- **Dependencies:** GPU clip, transform, graphene, cairo, GDK/GSK types.
- **Integration role:** Shared contract used by node processors and op emitters during pass recording.
- **Risks:** State corruption if push/pop storage is misused or not restored.
- **Study notes:** Use this header as index for all pass operations and storage semantics.

## `sources/desktop/gtk/gsk/gpu/gskgpuscissorop.c`
- **Purpose:** Command op that updates scissor rectangle on GPU backend.
- **Important symbols/config:** `GskGpuScissorOp`, backend commands `vkCmdSetScissor` / `glScissor` with GL `flip_y` adjustment.
- **Dependencies:** GPU op framework, frame command state.
- **Integration role:** Emitted when render-pass scissor changes (`GSK_GPU_GLOBAL_SCISSOR`).
- **Risks:** Coordinate flip mismatch can clip wrong area in GL.
- **Study notes:** Very focused op; useful for debugging clip/scissor regressions.

## `sources/desktop/gtk/gsk/gpu/gskgpuscissoropprivate.h`
- **Purpose:** Private declaration for scissor op emission.
- **Important symbols/config:** `gsk_gpu_scissor_op(frame, rect)`.
- **Dependencies:** `gskgputypesprivate.h`.
- **Integration role:** Called by render-pass global preparation path.
- **Risks:** None beyond caller rectangle validity.
- **Study notes:** Pair with `gskgpuscissorop.c`.

## `sources/desktop/gtk/gsk/gpu/gskgpushaderflagsprivate.h`
- **Purpose:** Bit-packing helpers for shader variant flags.
- **Important symbols/config:** `gsk_gpu_shader_flags_create()`, getters for clip mode, clip mask flag, external texture flags, shader ops.
- **Dependencies:** `GskGpuShaderFlags` layout constants from `gskgputypesprivate.h`.
- **Integration role:** Determines program/pipeline specialization and texture handling.
- **Risks:** Bit-shift coupling to enum widths (`GSK_GPU_SHADER_CLIP_SHIFT`, `GSK_GPU_SHADER_OP_SHIFT`) is fragile.
- **Study notes:** Keep this in sync with shader generation and pipeline cache keys.

## `sources/desktop/gtk/gsk/gpu/gskgpushaderop.c`
- **Purpose:** Shared implementation for shader draw ops, including op merging and backend command emission.
- **Important symbols/config:** `MAX_MERGE_OPS`, `gsk_gpu_shader_op_alloc()`, GL/Vulkan command paths, state-change minimization, merge rules.
- **Dependencies:** Frame vertex storage, shader flags, GL program binding, Vulkan descriptor sets/pipelines.
- **Integration role:** Main draw submission primitive for most GPU node rendering.
- **Risks:** Merge correctness depends on strict equivalence checks; descriptor/pipeline binding mismatches can render wrong resources.
- **Study notes:** Learn `gsk_gpu_shader_op_alloc()` first, then compare GL/Vulkan merge and draw loops.

## `sources/desktop/gtk/gsk/gpu/gskgpushaderopprivate.h`
- **Purpose:** Internal shader-op data/class definitions and function declarations.
- **Important symbols/config:** `struct _GskGpuShaderOp` (images/samplers/flags/variation/vertex range), `struct _GskGpuShaderOpClass` (shader metadata, hooks).
- **Dependencies:** GPU op/type/color-state headers, `gdkcolorprivate.h`.
- **Integration role:** Contract for concrete shader ops (color, texture, gradients, etc.).
- **Risks:** Incorrect class metadata (`vertex_size`, `n_textures`, VAO setup) breaks rendering pipeline.
- **Study notes:** Reference for implementing new shader op classes.

## `sources/desktop/gtk/gsk/gpu/gskgputransform.c`
- **Purpose:** Lightweight GPU-transform representation and composition for simple transform categories.
- **Important symbols/config:** `gsk_gpu_transform_transform()` returns `FALSE` for complex transforms; rect transform/inverse; string formatting helpers.
- **Dependencies:** GSK transform category APIs, dihedral helpers, graphene rect math.
- **Integration role:** Fast-path transform arithmetic used before falling back to full matrix/modelview paths.
- **Risks:** Scale/division assumptions (`scale > 0`) and dihedral math correctness are critical.
- **Study notes:** Useful for understanding when renderer can stay on cheap transform paths.

## `sources/desktop/gtk/gsk/gpu/gskgputransformprivate.h`
- **Purpose:** Private transform struct/API declarations.
- **Important symbols/config:** `GskGpuTransform { dihedral, scale, offset }`, `GSK_GPU_TRANSFORM_IDENTITIY` macro (note spelling in code).
- **Dependencies:** GDK dihedral, graphene, GSK transform internals.
- **Integration role:** Shared transform state object across GPU pass logic.
- **Risks:** Typoed macro name is easy to miss when grepping.
- **Study notes:** Header documents intended invariants (`scale` must be > 0).

## `sources/desktop/gtk/gsk/gpu/gskgputypesprivate.h`
- **Purpose:** Central private type forward declarations and GPU enums/flags.
- **Important symbols/config:** image flags, conversion enum, sampler enum, shader clip/flag bit widths, blend modes, pass/load ops, optimization bits, pattern types + static asserts.
- **Dependencies:** GDK memory format internals, GSK enums.
- **Integration role:** Foundational shared vocabulary across entire GPU backend.
- **Risks:** Enum value coupling (static asserts for blend-mode offsets) must remain aligned with public enums.
- **Study notes:** Keep this file open while reading any GPU module; many “magic values” originate here.

## `sources/desktop/gtk/gsk/gpu/gskgpuuploadop.c`
- **Purpose:** Upload ops for textures and Cairo-rendered content into GPU images (GL/Vulkan backends).
- **Important symbols/config:** GL/VK upload helpers with area/full variants, `GskGpuUploadTextureOp`, `GskGpuUploadCairoOp`, DMABUF/format handling, mipmap LOD upload path.
- **Dependencies:** GPU frame/image/buffer APIs, GL/Vulkan image APIs, GDK texture/color-state/memory layout, Cairo.
- **Integration role:** Data ingress path from CPU/GDK textures into GPU render graph resources.
- **Risks:** Format/stride/plane handling is error-prone; upload barriers/layout transitions must be correct; CPU fallback paths may be expensive.
- **Study notes:** Follow per-backend upload sequence (map/fill/barrier/copy) and profiling counters (`n_uploads`, `upload_pixels`).

## `sources/desktop/gtk/gsk/gpu/gskgpuuploadopprivate.h`
- **Purpose:** Private upload-op API and callback typedefs.
- **Important symbols/config:** `GskGpuCairoFunc`, `GskGpuCairoPrintFunc`, texture/cairo upload entry points.
- **Dependencies:** GPU op types and GSK public types.
- **Integration role:** Declares upload services consumed by higher-level node processors.
- **Risks:** Callback ownership/lifetime handled via `user_destroy`; misuse can leak or UAF.
- **Study notes:** Good starting point for where upload ops are invoked.

## `sources/desktop/gtk/gsk/gpu/gskgpuutils.c`
- **Purpose:** GPU utility conversions: color-state conversion mapping and gradient stop packing for shaders.
- **Important symbols/config:** `gsk_gpu_color_state_get_conversion()`, `gsk_gpu_color_state_apply_conversion()`, `gsk_gpu_color_stops_to_shader()`.
- **Dependencies:** GDK color state/CICP internals, hue interpolation helper, graphene vectors.
- **Integration role:** Normalizes color metadata and gradient uniforms for shader execution.
- **Risks:** CICP matrix/range assumptions; unsupported conversions return `NULL` and need caller handling.
- **Study notes:** Critical for color correctness when importing non-sRGB or YUV-like sources.

## `sources/desktop/gtk/gsk/gpu/gskgpuutilsprivate.h`
- **Purpose:** Private declarations for GPU utility helpers.
- **Important symbols/config:** conversion APIs plus inline `gsk_gpu_mipmap_levels()`.
- **Dependencies:** GPU types, render-node internals.
- **Integration role:** Shared helpers for upload, shader setup, and image creation sizing.
- **Risks:** `gsk_gpu_mipmap_levels()` relies on bit math assumptions for dimensions.
- **Study notes:** Simple but frequently used utility surface.

## `sources/desktop/gtk/gsk/gpu/gskvulkanbuffer.c`
- **Purpose:** Vulkan implementation of `GskGpuBuffer` with allocator-backed memory binding.
- **Important symbols/config:** `GskVulkanBuffer` fields (`VkBuffer`, allocator/allocation), constructors for vertex/storage/read/write usage flags.
- **Dependencies:** Vulkan device/memory allocator abstractions.
- **Integration role:** Base buffer resource used by Vulkan frame submission and upload paths.
- **Risks:** Lifetime ordering (destroy buffer, free allocation, unref allocator/device) must stay strict; map/unmap semantics assume persistently mapped host-visible memory.
- **Study notes:** Read with allocator implementation to understand memory type selection and fragmentation behavior.

## `sources/desktop/gtk/gsk/gpu/gskvulkanbufferprivate.h`
- **Purpose:** Private Vulkan buffer type declaration and constructor prototypes.
- **Important symbols/config:** `GSK_TYPE_VULKAN_BUFFER`, new buffer helpers, `gsk_vulkan_buffer_get_vk_buffer()`.
- **Dependencies:** GPU buffer base type, Vulkan device header.
- **Integration role:** Interface used by Vulkan frame/device modules.
- **Risks:** None beyond misuse of wrong constructor for intended usage.
- **Study notes:** Thin wrapper header.

## `sources/desktop/gtk/gsk/gpu/gskvulkandebugframe.c`
- **Purpose:** Debug/profiling Vulkan frame that records per-node CPU/GPU timings, pixel counts, and upload/offscreen stats.
- **Important symbols/config:** `GskVulkanDebugEntry`, query pools (timestamp + fragment invocations), node tree tracking with `NO_ITEM`, replay-based profile node injection.
- **Dependencies:** Vulkan frame/op APIs, render node/replay/debug profile types, GTK inspector integration.
- **Integration role:** Instrumented alternative frame class used for profiling and diagnostics.
- **Risks:** Query pool sizing/recreation complexity; profiling overhead; correctness depends on node/op ID synchronization.
- **Study notes:** Key file for understanding performance observability pipeline into GTK Inspector.

## `sources/desktop/gtk/gsk/gpu/gskvulkandebugframeprivate.h`
- **Purpose:** Private type declaration for debug Vulkan frame.
- **Important symbols/config:** `GSK_TYPE_VULKAN_DEBUG_FRAME`, final type macro.
- **Dependencies:** `gskvulkanframeprivate.h`.
- **Integration role:** Enables construction/casting of debug frame subclass.
- **Risks:** None directly.
- **Study notes:** Behavior is fully in `.c` file.

## `sources/desktop/gtk/gsk/gpu/gskvulkandevice.c`
- **Purpose:** Vulkan GPU-device implementation: setup, resource factories, descriptor/sampler/pipeline-layout/render-pass cache, allocator management.
- **Important symbols/config:** descriptor-pool ring, render-pass cache keyed by format/load/layout transitions, sampler presets by `GskGpuSampler`, allocator selection via required/desired memory flags.
- **Dependencies:** GDK display Vulkan handles, GPU device base, Vulkan image/buffer/ycbcr helpers.
- **Integration role:** Core Vulkan backend service provider for frames, images, pipelines, descriptors, and memory.
- **Risks:** Cache/resource lifetime management and thread assumptions; descriptor pool exhaustion/fragmentation; layout/cache-key correctness affects render-pass reuse.
- **Study notes:** Central Vulkan backend anchor; map its APIs before reading Vulkan image/pipeline code.

## `sources/desktop/gtk/gsk/gpu/gskvulkandeviceprivate.h`
- **Purpose:** Private API surface for Vulkan device internals and convenience result-check macro.
- **Important symbols/config:** getters for Vulkan handles/caches, descriptor alloc/free, render-pass and sampler accessors, allocator helpers, `GSK_VK_CHECK`.
- **Dependencies:** GPU device, Vulkan memory/debug/clip types, GDK Vulkan context/display internals.
- **Integration role:** Shared internal contract across Vulkan backend modules.
- **Risks:** `GSK_VK_CHECK` logs warnings but doesn’t enforce hard failure; callers must handle non-success outcomes where needed.
- **Study notes:** Keep open while tracing Vulkan call chains.

## `sources/desktop/gtk/gsk/gpu/gskvulkanframe.c`
- **Purpose:** Vulkan frame execution pipeline: command buffer/fence lifecycle, begin/submit flow, texture interop upload paths, semaphore wiring.
- **Important symbols/config:** frame private resources (`vk_command_buffer`, acquire semaphore, fence), submit path with optional timeline semaphore `pNext`, backend-specific texture import fast paths (DMABUF/GL, D3D12 on Win32).
- **Dependencies:** Vulkan device/image/buffer ops, GDK draw/vulkan/gl interop, GPU frame base class.
- **Integration role:** Per-frame executor that consumes recorded GPU ops and submits to Vulkan queue.
- **Risks:** Synchronization correctness (fences/semaphores/stages), external texture import compatibility, no globals buffer path (`create_globals_buffer` returns `NULL`) relies on push constants design.
- **Study notes:** Study `submit()` and interop `upload_texture()` branches first; they define runtime behavior and perf-critical synchronization.

## `sources/desktop/gtk/gsk/gpu/gskvulkanframeprivate.h`
- **Purpose:** Private class declaration for `GskVulkanFrame` and semaphore helper API.
- **Important symbols/config:** class vfunc `submit_ops`, semaphore helper functions.
- **Dependencies:** GPU frame/op headers and Vulkan device internals.
- **Integration role:** Extensibility point used by debug frame subclass to override op submission.
- **Risks:** Legacy GType-style macros and manual casts require careful type discipline.
- **Study notes:** Use with `.c` to understand base-vs-debug frame override surface.

