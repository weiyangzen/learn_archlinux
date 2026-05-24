# Research: sources/multimedia/gstreamer/girs/GstController-1.0.gir

Source group: `group-023716-d8dfa02a2d4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/girs/GstController-1.0.gir`

### Purpose
Auto-generated GIR metadata for the `GstController` namespace (`libgstcontroller-1.0.so.0`). It describes the control/binding API surface used by language bindings and introspection consumers, not the implementation logic.

### Important symbols/configuration
- Core binding classes: `DirectControlBinding`, `ARGBControlBinding`, `ProxyControlBinding` (all derive from `Gst.ControlBinding`).
- Core source classes: `TimedValueControlSource` (abstract), `InterpolationControlSource`, `TriggerControlSource`, `LFOControlSource`.
- Time/value model: `ControlPoint` record (`timestamp`, `value`, interpolation cache union).
- Interpolation and waveform enums: `InterpolationMode` (`none`, `linear`, `cubic`, `cubic_monotonic`), `LFOWaveform`.
- Notable API evolution:
  - `TimedValueControlSource.get_all` is deprecated since `1.28`; replacement is `list_control_points`.
  - Newer APIs/signals around control-point listing and updates are version-tagged (`1.6`, `1.8`, `1.28`).
- Many type-check/cast macros are marked `introspectable="0"` (C convenience, not GI API).

### Dependencies
- GIR includes: `GLib-2.0`, `GModule-2.0`, `GObject-2.0`, `Gst-1.0`.
- Runtime concepts rely on `GObject` properties, `GstObject`, and GStreamer control interfaces.

### Integration role
Acts as the contract for dynamic parameter automation in GStreamer pipelines:
- Control sources produce time-based values.
- Control bindings map those values onto element/object properties.
- Enables bindings (Python/JS/etc.) to construct automation curves, LFO modulation, triggers, and property proxying across objects.

### Risks
- This file is generated; edits here are non-persistent.
- ABI padding/reserved fields indicate forward-compat design; consumers must not depend on struct internals.
- Version-gated APIs can break compatibility on older runtimes if unguarded.
- Deprecated methods may still appear in bindings; callers need migration discipline.

### Study notes
- Read this GIR as API map; confirm behavior in referenced C sources for semantics/perf/threading.
- Focus first on `TimedValueControlSource` methods/signals and how `DirectControlBinding` conversion works (`absolute` vs normalized mapping).
- For binding authors: pay attention to transfer-ownership annotations and nullable fields.


## `sources/multimedia/gstreamer/girs/GstCuda-1.0.gir`

### Purpose
Auto-generated GIR metadata for GStreamer CUDA integration (`libgstcuda-1.0.so.0`). Defines introspectable API for CUDA contexts, streams, allocators, memory, pools, and graphics interop helpers.

### Important symbols/configuration
- Memory/caps identifiers:
  - `CAPS_FEATURE_MEMORY_CUDA_MEMORY = "memory:CUDAMemory"`
  - `CUDA_MEMORY_TYPE_NAME = "gst.cuda.memory"`
  - Mapping flags: `MAP_CUDA`, `MAP_READ_CUDA` (1.28), `MAP_WRITE_CUDA` (1.28).
- Core objects:
  - `CudaContext` (`new`, `new_wrapped`, `push/pop`, peer access, capability properties like `virtual-memory`, `stream-ordered-alloc`).
  - `CudaAllocator` / `CudaPoolAllocator` (`alloc`, `alloc_wrapped`, `virtual_alloc`, `alloc_stream_ordered` in 1.28, `set_active`).
  - `CudaBufferPool`, `CudaMemoryPool`, `CudaStream`, `CudaMemory`.
- Interop:
  - `CudaGraphicsResource` + `CudaGraphicsResourceType` (GL/D3D11/EGL).
  - Context propagation helpers: `cuda_ensure_element_context`, `cuda_handle_set_context`, `cuda_handle_context_query`.
- Compilation/loading helpers: `cuda_load_library`, `cuda_nvrtc_load_library`, `cuda_nvrtc_compile(_cubin)`.
- Allocation modes: `CudaMemoryAllocMethod` (`MALLOC`, `MMAP`) and stream-ordered allocation options (`1.26+`).

### Dependencies
- GIR includes: `CudaGst-1.0`, `Gst-1.0`, `GstBase-1.0`, `GstGL-1.0`, `GstVideo-1.0`.
- Strong coupling to CUDA Driver API types (`CUcontext`, `CUstream`, `CUdeviceptr`, memory pool/virtual memory structs).

### Integration role
Provides the GPU-memory and GPU-context substrate for CUDA-capable GStreamer elements:
- Negotiates CUDA memory via caps/features.
- Manages lifecycle of GPU resources and per-thread context stack.
- Supports zero-/low-copy interop paths with graphics APIs and stream-aware allocation.
- Exposes config hooks for buffer pools and allocator strategy inside pipelines.

### Risks
- Context/thread correctness is critical (`push/pop`, GL thread requirements for some registration/unregistration paths).
- Wrapped external CUDA handles (`new_wrapped`, `alloc_wrapped`) shift lifetime responsibility to caller in specific cases.
- Feature availability is version- and platform-dependent (`DXGI LUID` on Windows, virtual memory/OS-handle support flags).
- Introspection excludes some macros/callback-style APIs; language bindings may not expose full low-level control.
- API surface changed across 1.22→1.30; consumers need runtime/version checks.

### Study notes
- Treat this GIR as interface schema; verify operational constraints in referenced `.cpp/.h` docs before implementation.
- Start with three flows:
  1. Context acquisition/propagation (`GstContext` helpers),
  2. Allocation path selection (`CudaAllocator`/`CudaPoolAllocator`/buffer-pool config),
  3. Memory synchronization/interoperability (`CudaMemory.sync`, mapping flags, graphics resources).
- Track version annotations closely when writing portable plugin code.

