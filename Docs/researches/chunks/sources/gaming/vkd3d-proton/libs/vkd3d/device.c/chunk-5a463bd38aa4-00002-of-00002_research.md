## `sources/gaming/vkd3d-proton/libs/vkd3d/device.c` (chunk `5a463bd38aa4-00002-of-00002`)

### Purpose in this chunk
This portion is the core of D3D12 device behavior after base object setup: feature reporting, descriptor/view creation and copy fast paths, resource creation API version shims, shared-handle interop, residency/fence handling, ray tracing/work graph state object paths, capability derivation, shader-interface keying, and full device initialization/teardown flow.

### Important symbols and configuration
- **Feature queries:** large `CheckFeatureSupport` switch for `D3D12_FEATURE_D3D12_OPTIONS4..21`, tight alignment, meta command query, etc.
- **Descriptor creation/copy paths:**
  - `Create*View_*` and `CreateSampler*_*` variants (`default`, `heap`, `embedded`).
  - Multiple `CopyDescriptorsSimple_*` implementations tuned per descriptor layout/vendor assumptions.
  - `VKD3D_DECLARE_D3D12_DEVICE_VARIANT(...)` builds many vtables with different descriptor fast paths.
- **Interop/shared handles (Win32):**
  - `CreateSharedHandle`, `OpenSharedHandle`, `OpenExistingHeapFromAddress/FileMapping`.
  - KMT handle handling and metadata (`DxvkSharedTextureMetadata`).
- **Resource API version bridges:**
  - `CreateCommittedResource{,1,2,3}`, `CreatePlacedResource{,1,2}`, `CreateReservedResource{,1,2}`.
  - Enhanced-barrier layout conversion via `vkd3d_barrier_layout_to_resource_state`.
- **Capabilities init pipeline:**
  - `d3d12_device_caps_init_feature_options*` (options 0..21 + tight alignment).
  - Shader model detection/override (`VKD3D_SHADER_MODEL`) and feature-level override (`VKD3D_FEATURE_LEVEL`).
  - App-specific overrides (`vkd3d_application_feature_override` flags).
- **Shader backend configuration:**
  - `vkd3d_init_shader_extensions`.
  - `vkd3d_compute_shader_interface_key` hashes runtime/compiler/bindless/workaround state for cache correctness.
- **Device lifecycle:**
  - `d3d12_device_init`, `d3d12_device_create` singleton/independent logic.
  - Removal/fault reporting (`d3d12_device_report_fault`, `d3d12_device_mark_as_removed`).

### Dependencies and integration role
- Heavy coupling to Vulkan feature/property structs and extension entrypoints (`vkGet*`, `vkSetDeviceMemoryPriorityEXT`, AS/micromap APIs, Win32 handle import/export APIs).
- Calls into many project subsystems: bindless state, descriptor/view encoding, resource/heap creation, pipeline libraries, meta ops, debug rings, memory allocator/transfers, sparse queue setup, shader translator revisioning.
- Acts as the **central integration layer** translating D3D12 runtime/API expectations into Vulkan-backed implementations and policy decisions.

### Risks and edge cases
- Many explicit `FIXME`/`E_NOTIMPL` paths (protected sessions, shader cache session/control, background processing, some shared/open semantics, etc.).
- Capability reporting is policy-heavy and override-heavy; mismatches can cause app behavior divergence.
- Highly specialized descriptor copy fast paths rely on exact descriptor sizes/layout/alignment assumptions; wrong selection could corrupt descriptors.
- Win32-only paths leave Linux behavior intentionally limited for some APIs.
- Residency priority bookkeeping uses counters/spinlocks; correctness depends on balanced `MakeResident`/`Evict` usage.

### Study notes
- Read this chunk as three layers:
  1. **API surface wrappers** (COM entrypoints + version shims),
  2. **policy/caps derivation** (feature/options/shader model),
  3. **runtime specialization** (vtable replacement + shader/cache keying).
- Good anchors for deeper study:
  - `d3d12_device_replace_vtable` (performance strategy),
  - `d3d12_device_caps_init` (reported capability contract),
  - `d3d12_device_init` (actual subsystem bring-up order and failure unwinding).
