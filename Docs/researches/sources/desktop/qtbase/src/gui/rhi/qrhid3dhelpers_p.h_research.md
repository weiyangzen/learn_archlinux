# Research: sources/desktop/qtbase/src/gui/rhi/qrhid3dhelpers_p.h

Source group: `group-014393-40a54a148dbc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/rhi/qrhid3d11_p.h`
- **Purpose**: Private D3D11 backend contract for Qt RHI; defines all backend resource wrappers, command recording structures, swapchain/pipeline state, and the `QRhiD3D11` implementation interface.
- **Important symbols/config**:
  - Resource wrappers: `QD3D11Buffer`, `QD3D11Texture`, `QD3D11RenderBuffer`, `QD3D11Sampler`, each with `generation` tracking.
  - Pass/RT types: `QD3D11RenderPassDescriptor`, `QD3D11RenderTargetData`, UAV update helper `QD3D11RenderTargetUavUpdateState`.
  - Pipelines/SRB: `QD3D11GraphicsPipeline`, `QD3D11ComputePipeline`, `QD3D11ShaderResourceBindings` with per-stage batched bindings and bound-resource generation snapshots.
  - Command model: `QD3D11CommandBuffer::Command` union-based command stream with retained data pools.
  - Backend core: `QRhiD3D11` methods for frame lifecycle, pass/compute commands, resource updates, shader compilation/cache.
- **Dependencies**: `d3d11_1.h`, `dxgi1_6.h`, `dcomp.h`, Qt RHI internals, `QShader` binding maps, Windows composition/DXGI.
- **Integration role**: Maps platform-independent `QRhi*` API calls into deferred D3D11 command execution, including swapchain, timestamps, readbacks, shader resource rebinding, and bytecode cache persistence.
- **Risks**:
  - Large union command payloads and retained pointers require strict lifetime discipline.
  - Generation-based stale binding detection can fail if any path skips generation updates.
  - D3D11 state leakage risk across external/native interop (`beginExternal/endExternal`) if reset paths are incomplete.
- **Study notes**:
  - Correlate `bindShaderResources/resetShaderResources/executeCommandBuffer` in `.cpp` with `ResourceBatches`.
  - Trace swapchain resize and MSAA resolve paths (`newColorBuffer`, `releaseBuffers`).
  - Inspect shader cache key (`BytecodeCacheKey`) usage for collision/error handling.

### `sources/desktop/qtbase/src/gui/rhi/qrhid3d12_p.h`
- **Purpose**: Private D3D12 backend definition for Qt RHI, including allocator/pool abstractions, deferred destruction, barrier generation, descriptor management, and backend objects.
- **Important symbols/config**:
  - Availability gates: `QRHI_D3D12_AVAILABLE` and optional `QRHI_D3D12_CL5_AVAILABLE`.
  - Core infra: `QD3D12ObjectHandle`, templated `QD3D12ObjectPool<T>`, `QD3D12ReleaseQueue`.
  - Memory/descriptor infra: `QD3D12MemoryAllocator` (D3D12MA), CPU pools, shader-visible heaps, staging areas.
  - Synchronization: `QD3D12ResourceBarrierGenerator`, per-frame fences in swapchain frame resources.
  - SRB/pipeline model: visitor-based resource traversal (`QD3D12ShaderResourceVisitor`), root signature creation per SRB/pipeline combination.
- **Dependencies**: `d3d12.h`, `d3d12sdklayers.h`, `dxgi1_6.h`, `dcomp.h`, `D3D12MemAlloc.h`, Qt RHI internals.
- **Integration role**: Implements explicit-resource-state backend with frame-slot ownership, descriptor heap slicing, root signature/pipeline caching primitives, and swapchain/command queue orchestration.
- **Risks**:
  - Deferred release correctness depends on fence-slot activation; wrong slot bookkeeping can produce use-after-free on GPU.
  - Descriptor heap capacity growth (`ensureShaderVisibleDescriptorHeapCapacity`) is a fragmentation/perf hotspot.
  - Feature-gated code paths (VRS/CL5) can diverge behavior by SDK/runtime combination.
- **Study notes**:
  - Trace `releaseQueue.activatePending.../executeDeferred...` against fence progression.
  - Review root signature generation from `QD3D12ShaderResourceBindings::VisitorData` for register-space collisions.
  - Validate state transitions around UAV usage flags and barrier insertion points.

### `sources/desktop/qtbase/src/gui/rhi/qrhid3dhelpers.cpp`
- **Purpose**: Shared D3D utility implementation for runtime DLL symbol resolution and adapter metadata filling.
- **Important symbols/config**:
  - `resolveD3DCompile()` tries `D3DCompiler_47` then `_43`.
  - `createDirectCompositionDevice()` resolves `DCompositionCreateDevice` dynamically.
  - Optional DXC path (`createDxcCompiler`) behind `QRHI_D3D12_HAS_DXC`.
  - `fillDriverInfo()` maps `DXGI_ADAPTER_DESC1` into `QRhiDriverInfo`.
- **Dependencies**: `QSystemLibrary`, `QSystemError`, D3D compiler/DComp/DXC APIs.
- **Integration role**: Keeps hard links out of backend binaries and allows graceful fallback depending on runtime DLL availability.
- **Risks**:
  - Warning text for missing compiler DLL is generic and logged for each failed attempt.
  - DXC creation assumes `dxcompiler.dll` availability in non-system paths.
- **Study notes**:
  - Check caller behavior when these helpers return `nullptr`/empty pair to confirm fallback UX.

### `sources/desktop/qtbase/src/gui/rhi/qrhid3dhelpers_p.h`
- **Purpose**: Private declarations for shared D3D helper APIs and optional DXC support.
- **Important symbols/config**:
  - `QRHI_D3D12_HAS_DXC` set via `__has_include(<dxcapi.h>)`.
  - Declares `resolveD3DCompile`, `createDirectCompositionDevice`, `createDxcCompiler`, `fillDriverInfo`.
  - Includes HDR/vsync helper private headers.
- **Dependencies**: DXGI, DComp, D3DCompiler, optional DXC headers, Qt RHI types.
- **Integration role**: Common include surface used by D3D11 and D3D12 backends.
- **Risks**:
  - Build-time and runtime DXC availability are separate; compile success does not guarantee runtime compiler creation.
- **Study notes**:
  - Verify whether hdr/vsync helper usage is backend-conditional in associated `.cpp` files.

### `sources/desktop/qtbase/src/gui/rhi/qrhigles2_p.h`
- **Purpose**: Private OpenGL/GLES backend definition with emulated command stream, capability matrix, resource wrappers, and state-tracking logic.
- **Important symbols/config**:
  - Resource wrappers: `QGles2Buffer/Texture/RenderBuffer/Sampler`, each with explicit `UsageState` access intent.
  - Pipeline metadata: uniform/sampler reflection (`QGles2UniformDescription`, `QGles2SamplerDescription`), uniform shadow state.
  - Command stream: `QGles2CommandBuffer::Command` union with retained data pools.
  - Pass/resource tracking: `QRhiPassResourceTracker` per pass and explicit barrier command types.
  - Extensive `caps` bitfield controls feature behavior (UBO, compute, multiview, timestamps, program binary, etc.).
- **Dependencies**: `qopengl.h`, Qt OpenGL context/extensions, shader description reflection APIs.
- **Integration role**: Adapts modern QRhi abstractions onto variable GL/GLES feature sets through runtime capability checks and software-side state/resource tracking.
- **Risks**:
  - Capability-conditional branches are broad; regressions likely on uncommon GL stacks/extensions.
  - Manual barrier/state tracking for GL can drift from actual driver hazards.
  - Command payload stores raw pointers/data views that rely on retain-pool correctness.
- **Study notes**:
  - Follow `bindShaderResources` and separate texture/sampler remapping logic.
  - Inspect program binary cache code paths (`tryLoadFromDiskOrPipelineCache`, save methods) for invalidation strategy.
  - Validate resource tracker barrier emission in mixed graphics/compute workloads.

### `sources/desktop/qtbase/src/gui/rhi/qrhimetal_icb_p.h`
- **Purpose**: Embedded Metal Shading Language source for compute-based encoding of indirect indexed draws into Metal ICBs.
- **Important symbols/config**:
  - `s_icbEncodeMsl` string contains two kernels: `encode_icb_indexed_u32` and `encode_icb_indexed_u16`.
  - `DrawCmd` layout mirrors indirect draw argument struct read from raw byte buffer with configurable `stride`.
  - Resets per-command slot when `indexCount == 0`.
- **Dependencies**: Metal standard library at runtime compilation/use site (not shown in this file).
- **Integration role**: Enables GPU-side encoding of indirect command buffers for indexed draws with 16-bit/32-bit index variants.
- **Risks**:
  - Kernel assumes host-side `DrawCmd` packing compatibility and correct stride alignment.
  - Casting `baseVertex` to `uint` in draw call may need careful handling for negative values depending on API semantics.
- **Study notes**:
  - Locate call site that compiles this MSL and binds buffers 0..5 to ensure ABI consistency.

### `sources/desktop/qtbase/src/gui/rhi/qrhimetal_p.h`
- **Purpose**: Private Metal backend API surface for Qt RHI, with C++ wrappers hiding Objective‑C/Metal types.
- **Important symbols/config**:
  - Opaque `*Data` pointers (`QMetalBufferData`, `QMetalTextureData`, etc.) keep ObjC types out of header.
  - `QMTL_FRAMES_IN_FLIGHT = 2`; many resources track `lastActiveFrameSlot` and `generation`.
  - Pipeline/SRB types support cached binding metadata and per-pass pipeline activation.
  - `QRhiMetal` exposes tessellation and multiview helpers (`tessellatedDraw`, `adjustForMultiViewDraw`) and deferred release/readback handling.
- **Dependencies**: Qt RHI internals and platform Metal implementation hidden behind opaque data structures.
- **Integration role**: Backend bridge between `QRhi` and Metal command encoders/queues, including swapchain integration and feature capability gating.
- **Risks**:
  - Heavy reliance on hidden `*Data` implementation can obscure ownership/lifetime issues from header-level review.
  - Frame-slot deferred cleanup must align with command completion to avoid premature resource release.
- **Study notes**:
  - Inspect `.mm/.cpp` for exact resource ownership transitions in `createFrom`, deferred releases, and pass encoder state cache invalidation.

### `sources/desktop/qtbase/src/gui/rhi/qrhinull.cpp`
- **Purpose**: Executable null backend implementation that preserves QRhi control flow without real GPU work; useful for headless/testing/fallback.
- **Important symbols/config**:
  - Most API methods are no-ops returning success/defaults.
  - `resourceUpdate()` simulates buffer uploads/reads and limited texture behavior using CPU memory/QImage.
  - Only `QRhiTexture::RGBA8` paths are meaningfully simulated for upload/copy/mipmap/readback.
  - `resourceLimit()` returns permissive fixed values; `FramesInFlight = 1`.
- **Dependencies**: `QPainter`, `QImage`, core Qt containers/math.
- **Integration role**: Behavioral stub backend allowing applications to run render logic without graphics API/device.
- **Risks**:
  - Simulation divergence from real GPU behavior (format support, synchronization, precision, performance).
  - Potential misleading test pass when apps rely on unsupported formats/features not truly exercised.
- **Study notes**:
  - Use for logic tests, not rendering correctness/perf validation.
  - Check callers expecting asynchronous GPU behavior; null backend completes immediately.

### `sources/desktop/qtbase/src/gui/rhi/qrhinull_p.h`
- **Purpose**: Private declarations for null backend classes used by `qrhinull.cpp`.
- **Important symbols/config**:
  - Declares minimal wrappers (`QNullBuffer`, `QNullTexture`, `QNullSwapChain`, etc.) plus `QRhiNull`.
  - Texture stores CPU-side mip/layer images in `QVarLengthArray<std::array<QImage, ...>, 6>`.
  - `QRhiNull` exposes simulation helpers for upload/copy/genmips.
- **Dependencies**: `qrhi_p.h` internals only.
- **Integration role**: Interface skeleton keeping null backend aligned with full backend class hierarchy.
- **Risks**:
  - No explicit GPU-like hazard model; correctness is API-shape-level only.
- **Study notes**:
  - Compare with other backends when debugging frontend code that behaves differently under real drivers.

### `sources/desktop/qtbase/src/gui/rhi/qrhivulkan_p.h`
- **Purpose**: Private Vulkan backend contract for Qt RHI, including resource wrappers, descriptor/pipeline management, command recording, swapchain state, and synchronization helpers.
- **Important symbols/config**:
  - Global constants define frames-in-flight and descriptor pool sizing.
  - Resource wrappers (`QVkBuffer`, `QVkTexture`, `QVkRenderBuffer`, `QVkSampler`) track per-frame allocations/staging and usage state.
  - SRB model: descriptor set layout plus per-frame descriptor sets and bound-resource generation snapshots.
  - Command model: `QVkCommandBuffer` with backend command list and typed pooled payload arrays before actual Vulkan recording/submission.
  - Swapchain model: per-image/per-frame resource structs with semaphores/fences and optional stereo/HDR pieces.
- **Dependencies**: Vulkan headers/functions, Qt Vulkan wrappers, optional Windows HDR helper include.
- **Integration role**: Implements explicit Vulkan synchronization/state transitions, deferred release/readback, pipeline cache, and multi-backbuffer frame management under QRhi abstraction.
- **Risks**:
  - Synchronization complexity (barriers, queue semaphores, per-frame fences) is high-risk for subtle stalls/data hazards.
  - Descriptor pool fragmentation/exhaustion handling can impact long-running apps.
  - Feature-extension matrix (multiview, shading rate, debug utils, device fault) increases path complexity.
- **Study notes**:
  - Trace `recordTransitionPassResources` and barrier helpers for correctness across graphics/compute interop.
  - Review descriptor set allocation fallback across pools and release timing.
  - Validate device-loss handling and error surfacing (`printDeviceLossErrorInfo`, `printExtraErrorInfo`).

