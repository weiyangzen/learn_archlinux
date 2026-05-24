# Research: sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_timestamp_profiler.h

Source group: `group-018332-6d287119929b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_private.h`

**Purpose**
- Core internal umbrella header for vkd3d-proton’s D3D12-on-Vulkan runtime.
- Defines internal object models, feature/capability state, synchronization primitives, descriptor/bindless machinery, memory/resource management, command submission, pipeline/state objects, and meta-op interfaces.

**Important symbols / configuration**
- Global limits and layout constants: `VKD3D_MAX_*`, descriptor limits, VA tree block constants, alignment values.
- Vulkan proc tables: `vkd3d_vk_global_procs`, `vkd3d_vk_instance_procs`, `vkd3d_vk_device_procs`.
- Feature discovery/state: `vkd3d_vulkan_info`, `vkd3d_physical_device_info`, `d3d12_caps`.
- Core COM-backed runtime types: `d3d12_device`, `d3d12_command_queue`, `d3d12_command_list`, `d3d12_resource`, `d3d12_heap`, `d3d12_descriptor_heap`, `d3d12_pipeline_state`, `d3d12_root_signature`, fences/query heaps/state objects.
- Descriptor/bindless configuration flags: `vkd3d_bindless_flags`, `vkd3d_bindless_set_flag`, helpers around embedded/heap descriptor paths.
- Debug/profiling gates: `VKD3D_ENABLE_BREADCRUMBS`, `VKD3D_ENABLE_DESCRIPTOR_QA`, `VKD3D_ENABLE_PROFILING`, config flag checks (e.g., `VKD3D_CONFIG_FLAG_IS_SET(...)`).

**Dependencies**
- Pulls in almost all internal subsystems (`vkd3d_*`, threading, platform, shader, file, sync, list/hash/rbtree utilities) plus Vulkan + D3D12 interfaces.

**Integration role**
- Serves as the internal contract across `libs/vkd3d`: most `.c` units depend on these types/signatures.
- Encodes cross-cutting policy decisions (descriptor model, queue model, memory domains, extension usage) that coordinate device init, command recording, and submission.

**Risks**
- Very high coupling: header changes can cascade rebuilds and subtle ABI/behavior breakage across subsystems.
- Concurrency complexity: many mutex/cond/spinlock/rwlock fields; misuse risks deadlocks/races.
- Feature-path combinatorics: many extension and compile-time branches increase regression surface.
- Large inline helper surface can hide assumptions (descriptor VA encoding, layout compatibility, alignment math).

**Study notes**
- Read in slices: device/features → memory/resource → descriptors/bindless → command list/queue → pipeline/meta ops.
- Trace a single workflow (resource create, descriptor write, draw/dispatch submit) using these structs to map ownership/lifetime.
- Pay attention to “compatibility hash” and “cookie” mechanisms; they are key for caching, QA, and debug tracing.

---

## `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_renderdoc.h`

**Purpose**
- Internal RenderDoc integration interface for conditional capture control.

**Important symbols / configuration**
- Capability/state checks: `vkd3d_renderdoc_active()`, `vkd3d_renderdoc_loaded_api()`, `vkd3d_renderdoc_global_capture_enabled()`.
- Shader-hash filtering: `vkd3d_renderdoc_should_capture_shader_hash(vkd3d_shader_hash_t hash)`.
- Capture lifecycle: `vkd3d_renderdoc_begin_capture()`, `vkd3d_renderdoc_end_capture()`, `vkd3d_renderdoc_init()`.
- Queue/list hooks: `vkd3d_renderdoc_command_list_check_capture(...)`, queue begin/end capture helpers.

**Dependencies**
- Depends on `vkd3d_private.h` (internal device/list/queue/pipeline types), shader hash type, common utilities.

**Integration role**
- Hooks capture decisions into command list/queue execution paths, likely enabling targeted GPU captures tied to pipeline/shader events.

**Risks**
- Capture-trigger logic can perturb timing/order; potential for behavior differences when active.
- Tight coupling to internal command structures means lifecycle ordering bugs can break capture boundaries.

**Study notes**
- Pair this header with its implementation and call sites in command list/queue submission code.
- Track when shader-hash checks are evaluated relative to pipeline binding and submission.

---

## `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_shaders.h`

**Purpose**
- Central include aggregator for embedded/generated SPIR-V shader blobs used by internal “meta” operations.

**Important symbols / configuration**
- `enum vkd3d_meta_copy_mode` defines shader-side copy path modes (`1D`, `2D`, `MS`).
- Large include list of generated headers for clear/copy/resolve/predicate/execute-indirect/swapchain/sampler-feedback/workgraph/dstorage shaders.

**Dependencies**
- Requires generated shader headers to be present in include path (build artifact dependency).
- Consumers are meta-op setup code that instantiates Vulkan pipelines from these embedded blobs.

**Integration role**
- Provides compile-time shader payloads for runtime pipeline creation in `vkd3d_meta_ops` and related systems.

**Risks**
- Missing/out-of-sync generated headers will fail build or misalign expected entrypoints.
- Shader set growth increases maintenance burden and compatibility testing matrix.

**Study notes**
- Map each included shader to corresponding `vkd3d_meta_ops` pipeline getter/initializer.
- Verify naming conventions between include filenames and pipeline creation code paths.

---

## `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_timestamp_profiler.h`

**Purpose**
- Public internal interface for optional GPU timestamp profiling instrumentation.

**Important symbols / configuration**
- Entire API gated by `#ifdef VKD3D_ENABLE_PROFILING`.
- Lifecycle: `vkd3d_timestamp_profiler_init()`, `..._deinit()`.
- Recording hooks around command execution:
  - pipeline tracking: `..._set_pipeline_state()`, `..._register_pipeline_state()`
  - per-command markers: `..._mark_pre_command()`
  - render pass / command buffer finalization: `..._end_render_pass()`, `..._end_command_buffer()`
  - reset/submit/frame boundary: `..._reset_command_list()`, `..._submit_command_list()`, `..._mark_frame_boundary()`.

**Dependencies**
- Depends on internal core types from `vkd3d_private.h` (`d3d12_device`, `d3d12_command_list`, `d3d12_pipeline_state`).

**Integration role**
- Injects profiling hooks into command list lifecycle and submission pipeline to collect per-pipeline/per-command timing data.

**Risks**
- Instrumentation overhead and query management complexity can alter timing-sensitive behavior.
- If hook ordering is wrong, timestamps may be incomplete/misattributed.

**Study notes**
- Follow hook call order in command recording and queue submission implementations.
- Check interaction with query pool reuse/reset paths and with render-pass suspension/resume logic.

