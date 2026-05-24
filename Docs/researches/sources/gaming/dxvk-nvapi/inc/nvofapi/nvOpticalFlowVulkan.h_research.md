# Research: sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowVulkan.h

Source group: `group-017770-08e8ac9c1450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowCommon.h`
- **Purpose**
  - Backend-agnostic core ABI for NVIDIA Optical Flow (NVOF): shared handles, enums, structs, and function-pointer typedefs used by CUDA/D3D11/D3D12/Vulkan frontends.
- **Important symbols/config**
  - Versioning: `NV_OF_API_MAJOR_VERSION 5`, `NV_OF_API_MINOR_VERSION 0`, packed `NV_OF_API_VERSION`.
  - Calling convention: `NVOFAPI` (`__stdcall` on Windows).
  - Opaque handles: `NvOFHandle`, `NvOFGPUBufferHandle`, `NvOFPrivDataHandle`.
  - Core enums: `NV_OF_STATUS`, `NV_OF_CAPS`, `NV_OF_MODE`, `NV_OF_BUFFER_USAGE`, `NV_OF_BUFFER_FORMAT`, perf/grid enums, ROI and prediction direction enums.
  - Data formats: `NV_OF_FLOW_VECTOR` (S10.5 x/y), `NV_OF_STEREO_DISPARITY` (11.5).
  - Session/execution structs: `NV_OF_INIT_PARAMS`, `NV_OF_EXECUTE_INPUT_PARAMS`, `NV_OF_EXECUTE_OUTPUT_PARAMS`.
  - Core API entry points via function pointers (`PFNNVOFINIT`, `PFNNVOFEXECUTE`, etc.) plus direct `NvOFGetMaxSupportedApiVersion`.
- **Dependencies**
  - `stdint.h` (or legacy MSVC typedef fallback), C/C++ linkage guards.
- **Integration role**
  - Contract layer all platform headers include; consumers populate backend function tables then call common lifecycle (`create/init/execute/destroy`) and capability/error queries.
- **Risks**
  - Strict field requirements (`padding=0`, reserved handles `NULL`) easy to violate.
  - ROI alignment/size constraints are nontrivial and can cause invalid-param failures.
  - Stereo disparity is marked for deprecation; new integrations should bias to optical-flow x component.
  - Possible typo-level doc drift (`enableExternalHint` vs `enableExternalHints`, some error names in docs differ from enum).
- **Study notes**
  - Treat this as the canonical schema; backend headers mainly specialize resource/sync plumbing.
  - Validate driver-supported caps before choosing grid sizes, ROI count, and optional features.

### `sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowCuda.h`
- **Purpose**
  - CUDA-specific NVOF bindings: creation from `CUcontext`, CUDA buffer allocation/access, stream wiring, and CUDA function list bootstrap.
- **Important symbols/config**
  - `NV_OF_CUDA_BUFFER_TYPE` (`CUARRAY` vs `CUDEVICEPTR`).
  - Stride metadata: `NV_OF_BUFFER_STRIDE`, `NV_OF_CUDA_BUFFER_STRIDE_INFO` (`MAX_NUM_PLANES=3`).
  - Key typedefs: `PFNNVCREATEOPTICALFLOWCUDA`, `PFNNVOFCREATEGPUBUFFERCUDA`, `PFNNVOFSETIOCUDASTREAMS`, buffer getters, destroy.
  - Dispatch table: `NV_OF_CUDA_API_FUNCTION_LIST`.
  - Entry: `NvOFAPICreateInstanceCuda(apiVer, functionList)`.
- **Dependencies**
  - Includes common header + CUDA Driver API (`<cuda.h>`).
- **Integration role**
  - Enables fully CUDA-native pipelines (pre/post kernels + OF engine) via explicit input/output streams and OF-owned or app-accessed CUDA buffers.
- **Risks**
  - Buffer-type mismatch when calling `GetCUarray`/`GetCUdeviceptr` returns null/0.
  - Stream ordering hazards if caller assumes implicit synchronization.
  - Requires correct API version handshake before function table use.
- **Study notes**
  - Prefer querying stride info for multi-plane formats instead of assuming pitch layout.
  - Keep lifecycle strict: create OF handle, init, create buffers, execute, destroy buffers, destroy handle.

### `sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowD3D11.h`
- **Purpose**
  - D3D11-specific NVOF bindings centered on registering app-owned `ID3D11Resource` objects and querying supported `DXGI_FORMAT`s.
- **Important symbols/config**
  - Create: `PFNNVCREATEOPTICALFLOWD3D11(ID3D11Device*, ID3D11DeviceContext*, ...)`.
  - Format discovery: `PFNNVOFGETSURFACEFORMATCOUNTD3D11`, `PFNNVOFGETSURFACEFORMATD3D11`.
  - Resource bridge: `PFNNVOFREGISTERRESOURCED3D11`, `PFNNVOFUNREGISTERRESOURCED3D11`.
  - Dispatch table: `NV_OF_D3D11_API_FUNCTION_LIST`.
  - Entry: `NvOFAPICreateInstanceD3D11`.
- **Dependencies**
  - Includes common header + `<d3d11.h>`.
- **Integration role**
  - Adapts D3D11 textures/resources into opaque NVOF handles used by common execute API.
- **Risks**
  - Incorrect format/mode pairings if formats are hardcoded instead of queried.
  - Resource registration lifecycle leaks if unregister is skipped.
  - API uses caller-supplied device/context; mismatched context usage may cause subtle synchronization/ownership bugs.
- **Study notes**
  - Integration pattern is register-once/reuse handles per frame, not re-register every execute unless resource churn requires it.

### `sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowD3D12.h`
- **Purpose**
  - D3D12-specific NVOF bindings with explicit fence-based synchronization for resource registration and per-execute coordination.
- **Important symbols/config**
  - Sync primitive: `NV_OF_FENCE_POINT { ID3D12Fence*, value }`.
  - Register/unregister params structs: `NV_OF_REGISTER_RESOURCE_PARAMS_D3D12`, `NV_OF_UNREGISTER_RESOURCE_PARAMS_D3D12`.
  - D3D12 execute structs extend common fields with fence arrays/output fence signaling:
    - `NV_OF_EXECUTE_INPUT_PARAMS_D3D12` (`numFencePoints`, `fencePoint`).
    - `NV_OF_EXECUTE_OUTPUT_PARAMS_D3D12` (`fencePoint` signal target).
  - D3D12-specific execute fn typedef: `PFNNVOFEXECUTED3D12`.
  - Dispatch table + entry: `NV_OF_D3D12_API_FUNCTION_LIST`, `NvOFAPICreateInstanceD3D12`.
- **Dependencies**
  - Includes common header + `<d3d12.h>`.
- **Integration role**
  - Enables explicit GPU timeline integration in D3D12 engines where OF work must align with command queue synchronization.
- **Risks**
  - Fence misuse (wrong values/order) can deadlock or produce stale inputs.
  - Multiple padding/reserved fields must be zeroed.
  - Doc typos/inconsistencies (e.g., `NV_OF_VECTOR_GRID_SIZE` mention) imply developers should trust typedefs/structs over prose.
- **Study notes**
  - Treat D3D12 path as “common execute semantics + explicit sync contract”; validate fence plan alongside frame graph.

### `sources/gaming/dxvk-nvapi/inc/nvofapi/nvOpticalFlowVulkan.h`
- **Purpose**
  - Vulkan-specific NVOF bindings for optical flow mode, using timeline semaphore-based synchronization and Vulkan image registration.
- **Important symbols/config**
  - Platform limitations stated in header comments:
    - Not supported on WSL.
    - Not supported for stereo disparity mode.
    - Not supported on Turing (per comment).
  - Sync primitive: `NV_OF_SYNC_VK { VkSemaphore, value }`.
  - Register/unregister params: `NV_OF_REGISTER_RESOURCE_PARAMS_VK` (`VkImage`, `VkFormat`), `NV_OF_UNREGISTER_RESOURCE_PARAMS_VK`.
  - Execute structs include wait/signal sync arrays:
    - `NV_OF_EXECUTE_INPUT_PARAMS_VK` (`numWaitSyncs`, `pWaitSyncs`).
    - `NV_OF_EXECUTE_OUTPUT_PARAMS_VK` (`pSignalSync`).
  - Vulkan function list + entry: `NV_OF_VK_API_FUNCTION_LIST`, `NvOFAPICreateInstanceVk`.
- **Dependencies**
  - Includes common header + Vulkan headers (`vulkan.h`, `vulkan_win32.h` on Windows).
- **Integration role**
  - Bridges Vulkan images into NVOF and integrates OF execution into Vulkan timeline synchronization model.
- **Risks**
  - Mode constraints are stricter than other backends; attempting stereo path should fail.
  - Timeline semaphore assumptions must match app/device capabilities.
  - Function declaration lacks `NVOFAPI` macro on `NvOFAPICreateInstanceVk` (potential ABI/calling-convention inconsistency vs other backends).
- **Study notes**
  - Query supported formats/caps at runtime; do not assume parity with D3D/CUDA backends.
  - Validate platform/GPU support early before building Vulkan OF code paths.

