# Research: sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_d3d12_instance.cpp

Source group: `group-017779-1ca28d504f70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_d3d12_instance.cpp`

**Purpose**
- Implements the D3D12-backed optical-flow instance setup/execution path by bridging D3D12 resources/queues to Vulkan `VK_NV_optical_flow`.

**Important symbols/configuration**
- `NvOFInstanceD3D12::Initialize()` loads Vulkan entrypoints from `winevulkan.dll`, checks `D3D12_VK_NV_OPTICAL_FLOW`, creates interop queue/allocator, pre-creates `CMDS_IN_FLIGHT` command lists.
- `RegisterBuffer(...)` converts `ID3D12Resource` to `(VkImage, VkFormat)` via `GetVulkanResourceInfo1`, then forwards to base VK registration.
- `Execute(...)` translates D3D12 execute params to VK params, records VK commands through `BeginVkCommandBufferInterop`/`EndVkCommandBufferInterop`, submits via D3D12 queue, signals output fence, rotates command list ring.

**Dependencies**
- vkd3d-proton interop interfaces: `ID3D12DXVKInteropDevice1`, `ID3D12DeviceExt`.
- Base class `NvOFInstance` for session/image binding and command recording.
- D3D12 fences/command queue synchronization.

**Integration role**
- Adapter layer for NV OF API calls coming from D3D12 clients while internally using Vulkan optical flow operations.

**Risks**
- No explicit null-check of resolved Vulkan function pointers before use.
- `GetVkOFAQueue()` failure path (from base) may propagate invalid queue-family index.
- Return values of `Reset/Close/interop begin/end` are not checked.
- Fence wait/signal behavior in `RegisterBuffer` is coarse “forward progress” sync and may hide ordering issues.

**Study notes**
- Key pattern: D3D12 submission is authoritative; Vulkan command recording is embedded via interop command buffer extraction.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_d3d12_instance.h`

**Purpose**
- Declares `NvOFInstanceD3D12`, the D3D12-specific concrete implementation of `NvOFInstance`.

**Important symbols/configuration**
- Members: interop devices (`m_device`, `m_deviceExt`), native D3D device (`m_d3ddevice`), queue/allocator/list ring, `m_vkQueueFamilyIndex`, `m_cmdListIndex`.
- Uses shared `CMDS_IN_FLIGHT` ring size from base header.

**Dependencies**
- `nvofapi_instance.h`, vkd3d-proton interfaces, COM smart wrapper `Com<>`.

**Integration role**
- Owns D3D12-side state needed to execute base Vulkan OF command recording path under D3D12 synchronization.

**Risks**
- Lifetime/ordering correctness depends on COM member destruction and queue idle assumptions not expressed here.

**Study notes**
- Header clearly separates D3D12 transport concerns from core OF logic in base class.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_image.cpp`

**Purpose**
- Initializes a `VkImageView` wrapper for an OF-registered `VkImage`.

**Important symbols/configuration**
- `NvOFImage::Initialize(...)` stores destroy function pointer, fills `VkImageViewCreateInfo`, creates 2D color view.
- Uses `VK_REMAINING_MIP_LEVELS` and `VK_REMAINING_ARRAY_LAYERS`.

**Dependencies**
- Vulkan `vkCreateImageView`/`vkDestroyImageView`.

**Integration role**
- Converts raw registered images into bindable views for `vkBindOpticalFlowSessionImageNV`.

**Risks**
- No validation of function pointers before call.
- Subresource range choice has an inline TODO-style comment (“remaining or 1???”), indicating uncertainty about intended mip/layer coverage.

**Study notes**
- Minimal wrapper; correctness hinges on format/layout compatibility with OF session expectations.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_image.h`

**Purpose**
- Declares lightweight RAII holder for Vulkan image view used by OF bindings.

**Important symbols/configuration**
- Constructor captures `VkDevice`, `VkImage`, `VkFormat`.
- Destructor unconditionally calls `m_vkDestroyImageView(...)`.
- `ImageView()` accessor used by binding code.

**Dependencies**
- Vulkan types and function pointer typedefs through private headers.

**Integration role**
- Backing object stored in `NvOFGPUBufferHandle` (opaque handle), later reinterpreted for session binding.

**Risks**
- Destructor assumes `m_vkDestroyImageView` was set; calling before successful `Initialize()` can crash.
- No copy/move controls shown; accidental copying would be unsafe (double-destroy risk) unless prevented elsewhere.

**Study notes**
- Handle model is pointer-based (`reinterpret_cast`), so ownership discipline is critical.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_instance.cpp`

**Purpose**
- Implements core Vulkan optical-flow session lifecycle and command recording shared by D3D12/Vulkan frontends.

**Important symbols/configuration**
- `GetVkOFAQueue()` scans queue families for `VK_QUEUE_OPTICAL_FLOW_BIT_NV`.
- `InitSession(...)` maps NV OF init params to `VkOpticalFlowSessionCreateInfoNV`, including perf-level and input-format translation; optional private-data chain via `pNext`.
- `RegisterBuffer(...)` allocates `NvOFImage`, initializes image view, writes opaque GPU buffer handle.
- `RecordCmdBuf(...)` binds all relevant input/output images, handles special execute private data ID `6` (`INPUT_MIPS`), translates ROI rectangles, issues `m_vkCmdOpticalFlowExecuteNV`.

**Dependencies**
- Vulkan optical-flow extension entrypoints from derived classes.
- `NvOFImage` wrapper and internal NV OF private-data structs.

**Integration role**
- Central OF logic reused by both backend-specific instance classes to avoid duplicated session/bind/dispatch code.

**Risks**
- `GetVkOFAQueue()` returns `-1` as `uint32_t` on failure (wraps to max value), potentially dangerous if unchecked.
- `RegisterBuffer` ignores `Initialize()` result and leaks/returns potentially invalid handle on image-view creation failure.
- `BindImageToSession`/`RecordCmdBuf` return status is mostly ignored by callers; failures may go unnoticed.
- Hardcoded capabilities (`SUPPORTED_OUTPUT_GRID_SIZES` only 4) with TODO note may diverge from actual hardware.
- Rebinding loop for INPUT_MIPS repeatedly binds same binding points; intended semantics should be verified against extension behavior.

**Study notes**
- This file is the behavioral core; backend files mostly provide proc loading and submission mechanics around it.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_instance.h`

**Purpose**
- Defines shared `NvOFInstance` base API/state for NV optical flow over Vulkan.

**Important symbols/configuration**
- `CMDS_IN_FLIGHT = 8` shared ring depth.
- Core API: `GetCaps`, `InitSession`, `RegisterBuffer`, `BindImageToSession`, `RecordCmdBuf`.
- Holds Vulkan handles and resolved function pointers, including OF extension functions and queue-family query function.
- Destructor destroys OF session if destroy proc is available.

**Dependencies**
- `ResourceFactory`, Vulkan wrapper `Vk`, NV OF private API types.

**Integration role**
- Abstraction boundary: derived classes handle platform/backend interop; base handles OF-session semantics.

**Risks**
- Base assumes derived classes correctly populate function pointers before API use.
- No explicit thread-safety model; mutable shared state (session/functions) implies external serialization requirements.

**Study notes**
- Good map of required Vulkan entrypoints to support OF across backends.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_vk_instance.cpp`

**Purpose**
- Implements pure Vulkan backend initialization and execution for OF.

**Important symbols/configuration**
- `Initialize()` prefers `vulkan-1.dll`, falls back to `winevulkan.dll`; resolves Vulkan core + OF functions; validates OF function availability.
- Creates command pool on OFA queue family, allocates `CMDS_IN_FLIGHT` primary command buffers.
- `Execute(...)` builds `VkSemaphoreSubmitInfo` waits/signals, records command buffer via base `RecordCmdBuf`, submits with `vkQueueSubmit2`, rotates command buffer index.

**Dependencies**
- Base class OF record/bind logic.
- Vulkan sync2 submission (`VkSubmitInfo2`, `vkQueueSubmit2`), OF pipeline stage masks.

**Integration role**
- Native Vulkan execution path when caller already uses Vulkan handles/synchronization.

**Risks**
- No check that non-OF proc addresses (`vkQueueSubmit2`, reset/begin/end, etc.) are resolved before use.
- `GetVkOFAQueue()` failure handling is not explicit before queue/pool creation.
- Command-buffer reset/begin/end return codes are ignored.
- No fence tracking for ring reuse; correctness depends on caller-provided semaphores and queue ordering.

**Study notes**
- Sync model is timeline-semaphore oriented via submit2; ties naturally to external caller synchronization.


### `sources/gaming/dxvk-nvapi/src/nvofapi/nvofapi_vk_instance.h`

**Purpose**
- Declares Vulkan-specific `NvOFInstanceVk` implementation and resource ownership.

**Important symbols/configuration**
- Owns `VkQueue`, `VkCommandPool`, command buffer ring, and proc pointers for pool/cmd/sumbit operations.
- Destructor frees command buffers then destroys command pool if function pointers exist.

**Dependencies**
- Inherits shared OF session logic and state from `NvOFInstance`.

**Integration role**
- Concrete execution backend for Vulkan clients, complementing D3D12 interop backend.

**Risks**
- Destructor safety depends on valid pool/buffer state and initialized free/destroy proc pointers.
- No explicit guard against partial initialization states beyond pointer checks.

**Study notes**
- Ownership design is straightforward RAII, with function-pointer null checks to tolerate init failure paths.

