# Research: sources/gaming/vkd3d-proton/libs/vkd3d/descriptor_debug.c

Source group: `group-018327-5c5e1b0ad94d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/libs/vkd3d/descriptor_debug.c`
- **Purpose:** Implements descriptor/instruction QA debugging infrastructure: runtime enablement, GPU-side QA buffers, background fault checking threads, and optional event logging.
- **Key symbols/config:**
  - Global toggles: `descriptor_debug_active_descriptor_checks`, `descriptor_debug_active_instruction_checks`, `descriptor_debug_active_log`.
  - Init path: `vkd3d_descriptor_debug_init_once()` via `pthread_once`.
  - Env/config inputs: `VKD3D_DESCRIPTOR_QA_LOG`, `VKD3D_QA_HASHES`, `VKD3D_BLOOM_BUFFER_SIZE_LOG2`, config flags like `DESCRIPTOR_QA_CHECKS`, `INSTRUCTION_QA_CHECKS`, `SINGLE_QUEUE`.
  - Main state object: `struct vkd3d_descriptor_qa_global_info`.
- **Dependencies:** Vulkan buffer/memory APIs, vkd3d atomics/thread helpers, shader hash-range parser, cookie/timestamp helpers, D3D12/Vulkan device wrappers.
- **Integration role:** Bridges CPU tracking (cookie liveness, event logging) with shader-side QA instrumentation via payload/control descriptors and command-buffer barriers/fills; used by descriptor/resource lifecycle and shader interface flag selection.
- **Risks:**
  - Concurrency sensitivity around `ring_thread`, condition signaling, and shared payload/control memory.
  - QA sync-validation is intentionally heavy (global barriers/fills), can materially impact performance.
  - Range/file-driven QA policy can silently alter shader instrumentation coverage.
  - Some comments indicate pragmatic/approximate sync assumptions (cross-queue “YOLO” note), so edge-case races may still exist.
- **Study notes:** Follow call chain from `vkd3d_descriptor_debug_alloc_global_info()` to thread entry points and to `vkd3d_descriptor_debug_get_shader_interface_flags()`; then map where resource/view register/unregister hooks are called elsewhere.

### `sources/gaming/vkd3d-proton/libs/vkd3d/device_profiled.h`
- **Purpose:** Defines profiled wrappers for selected `ID3D12Device*` methods and publishes an alternate profiled device vtable.
- **Key symbols/config:**
  - Wrapper macros: `DEVICE_PROFILED_CALL_HRESULT`, `DEVICE_PROFILED_CALL`.
  - Region instrumentation macros: `VKD3D_REGION_*`.
  - Vtable: `d3d12_device_vtbl_profiled`.
- **Dependencies:** Underlying `d3d12_device_*` implementations and profiling region framework.
- **Integration role:** Opt-in interception layer that preserves semantics while adding timing/iteration metrics for high-cost API calls (PSO creation, descriptor ops, resource creation).
- **Risks:**
  - Wrapper/vtable drift risk when new device interface methods are added.
  - `CopyDescriptors` profiling computes effective iteration count from src/dst ranges; incorrect upstream range sizing could skew metrics.
- **Study notes:** Compare this vtable against default vtable definitions to identify exactly which calls are profiled vs passthrough.

### `sources/gaming/vkd3d-proton/libs/vkd3d/device_vkd3d_ext.c`
- **Purpose:** Implements vendor/interoperability COM-style extension interfaces (`ID3D12DeviceExt*`, `ID3D12DXVKInteropDevice*`, low-latency, AMD Anti-Lag).
- **Key symbols/config:**
  - NV shader extension state: `vendor_hacks.nv_shader` map/mutex and helpers (`vkd3d_nv_shader_init/cleanup`, `d3d12_device_get_nv_shader_extn`, `SetNvShaderExtnSlotSpace`).
  - CUDA/NVX interop functions: cubin module/function creation/destruction, image view handle export (`vkGetImageViewHandleNVX`/`64NVX`).
  - Extension probes: `GetExtensionSupport`, `SupportsCubin64bit`, `SupportsAGSExtension`, opcode support checks.
  - Low-latency integration: `d3d12_low_latency_device_*` methods using `NV_low_latency2`.
- **Dependencies:** Vulkan NVX/NV/AMD extensions, internal descriptor decoding, queue lock helpers, swapchain latency hooks, hash map, threading primitives.
- **Integration role:** Exposes non-core D3D12 interop surface for engines/middleware needing Vulkan handle access, CUDA-style descriptor objects, queue interop, and vendor latency controls.
- **Risks:**
  - Mixed thread-scoped/global NV shader extn slot state can be misconfigured if callers misunderstand `local_thread`.
  - Many methods trust pointer validity beyond minimal checks (e.g., some queue/resource handles), so misuse by caller can crash.
  - Feature gating is fragmented across `vk_info`, function-pointer availability, and struct-version checks; easy to regress.
  - Some methods are stubs or partial (`SetAGSUAVSlot`, sampler independent descriptor object), affecting compatibility expectations.
- **Study notes:** Track each interface vtable (`d3d12_device_vkd3d_ext_vtbl`, `d3d12_dxvk_interop_device_vtbl`, `d3d_low_latency_device_vtbl`, `d3d_amd_ext_anti_lag_vtbl`) and where the parent `d3d12_device` exposes them.

### `sources/gaming/vkd3d-proton/libs/vkd3d/heap.c`
- **Purpose:** Implements `ID3D12Heap1` object lifecycle, COM plumbing, heap descriptor validation, and heap memory allocation initialization.
- **Key symbols/config:**
  - COM methods: `QueryInterface/AddRef/Release`, private data APIs, `GetDesc`, `GetDevice`.
  - Validation: `d3d12_device_validate_custom_heap_type()`, `validate_heap_desc()`.
  - Init/create: `d3d12_heap_init()`, `d3d12_heap_create()`.
  - Internal lifetime split: public `refcount` plus `internal_refcount` with `d3d12_heap_incref/decref`.
- **Dependencies:** Device memory allocator (`vkd3d_allocate_heap_memory` / `vkd3d_free_memory`), private-store utilities, destruction notifier, optional breadcrumbs placement tracking.
- **Integration role:** Canonical heap object backing placed resources and residency/priority metadata; enforces D3D12 heap validity constraints before allocator interaction.
- **Risks:**
  - Dual refcount model is subtle; mismatched external/internal refs can leak or prematurely destroy.
  - Behavior depends on config flags affecting zero-init semantics and image heap clearing strategy.
  - `GetProtectedResourceSession` is not implemented (`E_NOTIMPL`), possible API-compat gap.
- **Study notes:** Pair with `memory.c` to understand how `D3D12_HEAP_DESC` fields map to Vulkan memory properties and deferred allocation behavior.

### `sources/gaming/vkd3d-proton/libs/vkd3d/memory.c`
- **Purpose:** Core memory subsystem: allocation policy, suballocation/chunk management, zeroing/debug fills, transfer queue for GPU-side clears/copies, and resource lifetime synchronization.
- **Key symbols/config:**
  - Transfer queue: `vkd3d_memory_transfer_queue_*` (thread, timeline semaphore, command buffers, flush/wait logic).
  - Allocation entry points: `vkd3d_allocate_memory`, `vkd3d_allocate_heap_memory`, `vkd3d_allocate_internal_buffer_memory`.
  - Policy helpers: `vkd3d_select_memory_flags`, `vkd3d_allocate_device_memory`, suballocation eligibility (`vkd3d_memory_info_allow_suballocate`), dedicated preference.
  - Chunk allocator: `vkd3d_memory_chunk_*`, allocator lock and free-range merge/split.
  - Debug/QA hooks: cookie registration/unregistration via descriptor debug APIs.
- **Dependencies:** Vulkan memory/buffer APIs, queue abstraction/timeline tracing, config flags, heap/resource metadata, descriptor QA, VA map, address binding tracker.
- **Integration role:** Central translation layer from D3D12 heap/resource intents to Vulkan memory behavior, including fallback strategies (VRAM/system/ReBAR), deferred clear semantics, and suballocation for performance.
- **Risks:**
  - High complexity and many config/driver-dependent branches increase regression surface.
  - Async clear queue + immediate free path is synchronization-critical; mistakes can cause use-after-free or stalls.
  - Budget accounting and fallback heuristics (especially ReBAR/device-local) can produce non-obvious perf/compat tradeoffs.
  - Platform-conditional write-watch support is Windows-only; non-Windows path hard-fails that feature.
- **Study notes:** Start from `vkd3d_allocate_heap_memory()` and `vkd3d_allocate_memory()` decision tree, then inspect transfer queue wait/flush semantics to understand zero-init guarantees.

### `sources/gaming/vkd3d-proton/libs/vkd3d/meson.build`
- **Purpose:** Build manifest for `libs/vkd3d`: shader source list, C source list, feature-conditional compilation, static library/dependency declaration.
- **Key symbols/config:**
  - Shader list: `vkd3d_shaders` consumed by `glsl_generator.process(...)`.
  - Core sources: `vkd3d_src`.
  - Feature toggles: `enable_renderdoc`, `enable_descriptor_qa`, `enable_breadcrumbs`, `enable_profiling`, platform check for `windows`.
  - Outputs: `vkd3d_lib` static library and `vkd3d_dep` dependency bundle.
- **Dependencies:** Meson options/variables (`vkd3d_common_dep`, `vkd3d_shader_dep`, include dirs, extra libs, version/build args).
- **Integration role:** Controls whether files in this work item are compiled (`descriptor_debug.c` only when `enable_descriptor_qa`; `device_vkd3d_ext.c`, `heap.c`, `memory.c` always included).
- **Risks:**
  - Feature-flag drift can hide compile/runtime issues in rarely-enabled paths.
  - Shader list maintenance is manual; missing entries silently omit required generated artifacts.
- **Study notes:** Correlate Meson options with CI/build presets to know which code paths are continuously exercised.

