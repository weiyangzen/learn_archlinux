# Research: sources/desktop/gtk/gsk/gpu/gskgpunodeprocessorprivate.h

Source group: `group-010501-b77665cabf2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gsk/gpu/gskgpuframe.c`
- **Purpose:** Core per-frame GPU command recorder/submission object. Owns op stream, transient buffers (vertex/globals/storage), node tracking, texture upload/download, and sync/wait lifecycle.
- **Important symbols/config:** `DEFAULT_VERTEX_BUFFER_SIZE`, `DEFAULT_STORAGE_BUFFER_SIZE`, `DEFAULT_N_GLOBALS_SIZE`; private fields `ops`, `first_op/last_op`, buffer pointers, `node_stack`; stage sorting via `gsk_gpu_frame_sort_render_pass()` and `gsk_gpu_frame_sort_ops()`.
- **Dependencies:** Device/cache/buffer/image ops, node processor, upload/download ops, renderer context (`GdkDrawContext`), DMABUF helpers.
- **Integration role:** Called by renderer each frame: `begin -> render(record/process) -> submit -> end/sync -> wait/cleanup`; exposes backend vfunc hooks for buffer creation, submit, upload, sync, profiling.
- **Risks:** Manual mapped-buffer state transitions are error-prone; op sorting rewires linked list pointers and assumes valid stage nesting; storage buffer rollover asserts `offset > 0`; cleanup correctness depends on `finish()` for each op.
- **Study notes:** Track the exact timeline in `gsk_gpu_frame_render()` and `gsk_gpu_frame_download_texture()`; these are the two main execution paths.

## `sources/desktop/gtk/gsk/gpu/gskgpuframeprivate.h`
- **Purpose:** Internal class contract for `GskGpuFrame`.
- **Important symbols/config:** `GskGpuFrameClass` vfunc table (`is_busy`, `wait`, `begin/end/sync`, upload, buffer creation, `submit`, node tracking, profile).
- **Dependencies:** `gskgpurenderer.h`, `gskgputypesprivate.h`, debug profile type.
- **Integration role:** Backend implementations (GL/Vulkan/profile variants) plug into this ABI.
- **Risks:** Behavior is heavily backend-defined; mismatched vfunc expectations can break frame lifecycle invariants.
- **Study notes:** Use this header as the API map before reading backend-specific frame classes.

## `sources/desktop/gtk/gsk/gpu/gskgpuglobalsop.c`
- **Purpose:** Defines an op that updates per-draw global shader state (scale/MVP/clip/mask rect).
- **Important symbols/config:** `GskGpuGlobalsOp { id, instance }`; op class stage `GSK_GPU_STAGE_COMMAND`; GL path binds UBO range by `id`; Vulkan path pushes constants.
- **Dependencies:** Frame allocator, device alignment query, print helpers, GL buffer APIs, Vulkan pipeline layout.
- **Integration role:** Emitted by node/render pass code to switch global uniforms for subsequent draw ops.
- **Risks:** Cross-backend divergence (push constants vs UBO slice) means layout/alignment mismatches are high-impact.
- **Study notes:** `gsk_gpu_frame_add_globals()` + `id * globals_size` is the key link between op recording and backend bind.

## `sources/desktop/gtk/gsk/gpu/gskgpuglobalsopprivate.h`
- **Purpose:** Declares global-uniform payload layout and op entrypoint.
- **Important symbols/config:** `struct _GskGpuGlobalsInstance` (MVP, scale, color volume, clip fields, padding); `G_STATIC_ASSERT(sizeof % 32 == 0)`.
- **Dependencies:** GPU op base types, graphene, rounded-rect.
- **Integration role:** Shared binary layout between CPU fill code and shaders/backend bindings.
- **Risks:** Any struct field/order change is ABI-sensitive for shader-side consumption.
- **Study notes:** Treat this struct as a packed contract, not a casual C struct.

## `sources/desktop/gtk/gsk/gpu/gskgpuimage.c`
- **Purpose:** Base GPU image object metadata/lifecycle (format, size, flags, conversion, shader op, projection matrix policy).
- **Important symbols/config:** Private fields `flags/conversion/shader_op/format/width/height`; default ortho projection; toggle-ref mechanism with texture ownership.
- **Dependencies:** GObject lifecycle, graphene matrix, GDK texture/memory format/shader op enums.
- **Integration role:** Common abstraction used by frame ops, node processor, cache, renderer.
- **Risks:** Toggle-ref logic is subtle (`dispose` manipulates refcount/toggle refs); sampler support gates many fast paths and fallback copies.
- **Study notes:** `gsk_gpu_image_supports_sampler()` explains why mipmap/copy paths trigger elsewhere.

## `sources/desktop/gtk/gsk/gpu/gskgpuimageprivate.h`
- **Purpose:** Internal type/class declaration and image API surface.
- **Important symbols/config:** `GskGpuImageClass::get_projection_matrix` vfunc plus metadata getters/setters.
- **Dependencies:** `gskgputypesprivate.h`, graphene.
- **Integration role:** Backend image subclasses override projection behavior while reusing common metadata.
- **Risks:** Incorrect projection override can break coordinate mapping for target textures.
- **Study notes:** Pair with `gskgpuimage.c` for full ownership/sampler semantics.

## `sources/desktop/gtk/gsk/gpu/gskgpumipmapop.c`
- **Purpose:** Op that generates mip levels for an image.
- **Important symbols/config:** `GskGpuMipmapOp { image }`; stage `GSK_GPU_STAGE_PASS`; sets `GSK_GPU_IMAGE_MIPMAP` flag after enqueue.
- **Dependencies:** Frame allocator, image flags, GL `glGenerateMipmap`, Vulkan barriers/blits.
- **Integration role:** Used by texture and texture-scale paths when trilinear sampling is needed.
- **Risks:** Vulkan barrier sequencing/layout transitions are correctness-critical; GL path assumes 2D texture binding compatibility.
- **Study notes:** Assert ensures only `CAN_MIPMAP` and not yet `MIPMAP` before scheduling.

## `sources/desktop/gtk/gsk/gpu/gskgpumipmapopprivate.h`
- **Purpose:** Private declaration for mipmap op entrypoint.
- **Important symbols/config:** `gsk_gpu_mipmap_op(frame, image)`.
- **Dependencies:** GPU op base header.
- **Integration role:** Minimal callable hook from node processor/texture handling.
- **Risks:** None in header; semantics enforced in `.c`.
- **Study notes:** Tiny header; behavior lives entirely in op implementation.

## `sources/desktop/gtk/gsk/gpu/gskgpunodeprocessor.c`
- **Purpose:** Main render-node compiler: transforms `GskRenderNode` trees into GPU ops/render passes/images with many fast paths and fallbacks.
- **Important symbols/config:** Coordinate-system model comment; `nodes_vtable[]` dispatch; as-image flags (`SAMPLED_OUT_OF_BOUNDS`, `EXACT_SIZE`); optimization constants (`EPSILON`, occlusion thresholds).
- **Dependencies:** Nearly all GPU ops (color/gradient/mask/blend/convert/etc.), cache subsystems (glyph/fill/stroke/tile), render-pass state stack, color-state conversion, node type internals.
- **Integration role:** Called by frame record path to render both present/export passes; also used for conversion and offscreen composition.
- **Risks:** Very high complexity; many branchy fallback paths; color-space and premultiply correctness is delicate; heavy temporary image creation can impact memory/perf.
- **Study notes:** Best reading order: `gsk_gpu_node_processor_process()` -> `gsk_gpu_node_processor_add_node_untracked()` -> `nodes_vtable` handlers -> texture/color-conversion helpers.

## `sources/desktop/gtk/gsk/gpu/gskgpunodeprocessorprivate.h`
- **Purpose:** Private API for invoking node processing and image conversion.
- **Important symbols/config:** `gsk_gpu_node_processor_process`, `gsk_gpu_node_processor_convert_image`, and helper for first-node untracked add.
- **Dependencies:** GPU/private type headers.
- **Integration role:** Used by frame and occlusion modules.
- **Risks:** Thin API; risks are in implementation complexity.
- **Study notes:** Treat as facade over large internal pipeline.

## `sources/desktop/gtk/gsk/gpu/gskgpuocclusion.c`
- **Purpose:** Occlusion-culling orchestrator that partitions clip regions and tries opaque-node short-circuit rendering.
- **Important symbols/config:** `GskGpuOcclusion` state (transform, clip region, pass, background info); threshold constants; `gsk_gpu_occlusion_run()` and `gsk_gpu_occlusion_render_node()`.
- **Dependencies:** Frame, render-pass, clear op, node processor, render-node `occlusion` vfuncs, cairo region ops.
- **Integration role:** Entry path in node processor when rendering color-space-compatible target; can reduce work by rendering only needed opaque-covered rectangles first.
- **Risks:** Region/transform math and clip shrinking can be subtle; heuristics may trade correctness/perf if assumptions regress.
- **Study notes:** Focus on `try_node_untracked` + fallback path to transparent pass to understand conservative behavior.

## `sources/desktop/gtk/gsk/gpu/gskgpuocclusionprivate.h`
- **Purpose:** Private interface for occlusion engine and transitional helper hooks.
- **Important symbols/config:** begin-rendering variants, transform push/pop, node try APIs, legacy “REMOVE ONCE REFACTORING DONE” hooks.
- **Dependencies:** render-pass, transform, color/private GDK types.
- **Integration role:** Consumed by node processor and render-node class methods.
- **Risks:** Transitional API indicates ongoing refactor surface.
- **Study notes:** The “remove once refactoring done” section marks technical debt boundaries.

## `sources/desktop/gtk/gsk/gpu/gskgpuop.c`
- **Purpose:** Tiny dispatcher wrappers for op virtual methods (`finish`, `print`, backend command emit).
- **Important symbols/config:** `gsk_gpu_op_finish/print/gl_command` (+ Vulkan variant).
- **Dependencies:** op class definitions and frame types.
- **Integration role:** Central polymorphic call site used by frame cleanup/debug/submit loops.
- **Risks:** Minimal; assumes `op_class` is valid for every recorded op.
- **Study notes:** Straightforward glue; real logic is per-op class.

## `sources/desktop/gtk/gsk/gpu/gskgpuopprivate.h`
- **Purpose:** Core op ABI: stages, command-state structs, base op struct, op-class vtable.
- **Important symbols/config:** `GskGpuStage` enum, `GskGLCommandState`/`GskVulkanCommandState`, `GSK_GPU_OP_SIZE()` 16-byte alignment.
- **Dependencies:** GDK/GPU type headers; Vulkan types behind `#ifdef`.
- **Integration role:** Shared contract between op producers (node processor/frame) and backend command executors.
- **Risks:** ABI/layout sensitivity across many compilation units; stage semantics drive frame sorting correctness.
- **Study notes:** Stage definitions directly explain why frame does upload-vs-command reordering.

## `sources/desktop/gtk/gsk/gpu/gskgpuprint.c`
- **Purpose:** Debug string formatting helpers for op stream introspection.
- **Important symbols/config:** print helpers for shader flags, color states, rects, rounded rects, images, conversions; symbolic markers in output.
- **Dependencies:** color-states and shader-flags helpers, image metadata, GDK RGBA formatting.
- **Integration role:** Used by op `print` implementations and frame verbose dump (`start of frame` / `after sort`).
- **Risks:** Mostly diagnostic; wrong formatting can mislead debugging but not rendering.
- **Study notes:** Useful for mapping runtime verbose logs back to op/state intent.

## `sources/desktop/gtk/gsk/gpu/gskgpuprintprivate.h`
- **Purpose:** Private declarations for GPU debug print helpers.
- **Important symbols/config:** function prototypes for all formatting primitives.
- **Dependencies:** GPU types, cairo, graphene, rounded rect.
- **Integration role:** Shared by op implementations needing consistent debug output.
- **Risks:** None beyond debug UX consistency.
- **Study notes:** Companion header to `gskgpuprint.c`; no runtime logic.

## `sources/desktop/gtk/gsk/gpu/gskgpurenderer.c`
- **Purpose:** Top-level GPU renderer orchestration: realize/unrealize, frame pooling, present rendering, texture rendering, DMABUF download integration, optimization toggles.
- **Important symbols/config:** `GSK_GPU_MAX_FRAMES=4`; optimization debug keys (`clear/merge/blit/gradients/mipmap/to-image/occlusion/repeat/damage/profile`); frame ring selection by busy/timestamp.
- **Dependencies:** device/context creation via subclass vfuncs, frame API, node/frame/image subsystems, GDK draw context/profiler/DMABUF.
- **Integration role:** Entry point from generic `GskRenderer` API into GPU backend; schedules frame work and GC around rendering/download tasks.
- **Risks:** Async/frame reuse hazards handled via `is_busy/wait`; fallback texture rendering tiles huge outputs and may be expensive; optimization mask interactions can change behavior/perf significantly.
- **Study notes:** Critical control flow is `render()` for onscreen, `render_texture()` for offscreen snapshot, and DMABUF downloader path for readback.

