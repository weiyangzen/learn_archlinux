### `sources/gaming/vkd3d-proton/libs/vkd3d/device.c` (chunk 1/2)

**Purpose**
- Core bring-up and lifecycle code for `vkd3d-proton` instance/device creation, Vulkan capability discovery, extension negotiation, queue topology, runtime workarounds, and a large part of `ID3D12Device` interface plumbing.
- Encodes compatibility policy (per-driver, per-game, per-shader) and converts Vulkan feature surface into D3D12-facing capability behavior.

**Important symbols and configuration**
- Extension policy:
  - `struct vkd3d_optional_extension_info`, `optional_instance_extensions`, `optional_device_extensions`, `optional_extensions_user`.
  - `vkd3d_check_extensions()`, `vkd3d_enable_extensions()`, `vkd3d_mark_enabled_user_extensions()`, `vkd3d_disable_nvx_extensions()`.
  - Env override: `VKD3D_DISABLE_EXTENSIONS`.
- Global config and environment shaping:
  - Global `vkd3d_config_flags`, `vkd3d_config_flags_init_once()`.
  - Reads `VKD3D_CONFIG`, `VKD3D_SHADER_OVERRIDE`, `VKD3D_SHADER_DUMP_PATH`, `VKD3D_QA_HASHES`, `FOSSILIZE`, `FOSSILIZE_DUMP_PATH`, `VKD3D_SHADER_CACHE_PATH`, `ENABLE_VULKAN_RENDERDOC_CAPTURE`, `RADV_THREAD_TRACE*`, `MESA_VK_TRACE`, `VKD3D_LIMIT_TESS_FACTORS`.
- Game/app profile system:
  - `application_override[]` sets per-exe config bits and feature overrides.
  - `application_shader_quirks[]` + many `vkd3d_shader_quirk_info` tables keyed by exe and shader hash.
  - Applied by `vkd3d_instance_apply_application_workarounds()`.
- Instance/device bootstrap:
  - `vkd3d_instance_init()`, singleton `vkd3d_create_instance()` / `vkd3d_instance_decref()`.
  - `vkd3d_create_vk_device()` orchestrates physical device selection, caps init, queue selection, `vkCreateDevice`, proc loading, queue object creation.
- Physical-device capability plumbing:
  - `vkd3d_physical_device_info_init()` builds giant `pNext` chains conditionally per extension.
  - `vkd3d_init_device_caps()` validates required features and disables unsupported/unwanted bits.
  - Driver-specific edits in `vkd3d_physical_device_info_apply_workarounds()` and `d3d12_device_init_workarounds()`.
- Queue and resource pools:
  - Queue family discovery: `vkd3d_select_queues()`, queue wrapper creation/destruction.
  - Scratch pools: `d3d12_device_get_scratch_buffer()` / return path.
  - Query pool recycling: `d3d12_device_get_query_pool()` / return path.
- COM/device API surface (partial in this chunk):
  - `d3d12_device_QueryInterface()`, refcount logic (`d3d12_device_release_common()` CAS path), `CheckFeatureSupport()` large switch (truncated in this chunk).

**Dependencies**
- Internal headers/modules: `vkd3d_private.h`, descriptor debug, timestamp profiler, platform/d3dkmt, optional RenderDoc integration.
- Vulkan loader and many KHR/EXT/NV/AMD/VALVE/MESA extensions.
- Windows/COM/D3D12 ABI surfaces (`ID3D12Device*`, GUID QI paths).
- Concurrency primitives: `pthread_once`, mutexes, atomics/interlocked ops.
- Internal allocators/queues/pipeline libraries/memory subsystem APIs referenced across cleanup and creation.

**Integration role**
- This file is a central coordinator between:
  - Vulkan runtime probing and enablement.
  - vkd3d internal subsystems (memory, queues, pipeline cache, debug, descriptor systems).
  - D3D12-facing behavior contracts (`CheckFeatureSupport`, interface exposure, feature tiers).
- It effectively defines policy for “what features are exposed” and “what workarounds are active” per app/driver/environment.

**Risks and maintenance hotspots**
- Large hardcoded game-executable and shader-hash workaround tables are brittle; drift/regression risk is high as game updates change hashes/exe names.
- Behavior is heavily environment-variable driven; reproducibility/debugging can be difficult.
- Some intentional spec-risk tradeoffs exist (for example enabling robustness paths despite missing reported bits, forcing/relaxing feature behavior for compatibility).
- Driver-version gates and vendor heuristics may go stale quickly.
- Complex singleton/refcount and queue-family sharing logic has concurrency sensitivity.
- Chunk ends mid-`CheckFeatureSupport()` (`D3D12_FEATURE_EXISTING_HEAPS` case), so full capability handling is incomplete in this view.

**Study notes**
- Follow initialization flow in order: config parse → app/quirk apply → instance creation → physical device selection → extension/cap probing → queue selection → device create.
- Track dual state carefully: `device->vk_info` booleans vs `device->device_info` feature/property structs; both are mutated by workarounds.
- For regression analysis, focus first on:
  - `application_override[]` and `application_shader_quirks[]`.
  - `vkd3d_init_device_caps()` hard-fail checks (`E_INVALIDARG` paths).
  - Queue family selection/fallback behavior and NV low-latency out-of-band queue logic.

