# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d/device.c

Source group: `group-020259-4f4907dabe13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d/cache.c`

**Purpose**
- Implements an in-memory shader key/value cache used by vkd3d shader cache sessions.
- Provides thread-safe `put/get` lookup with refcounted cache object lifetime.

**Important symbols / configuration**
- `struct vkd3d_shader_cache`: refcount + mutex + RB-tree index.
- `struct shader_cache_entry`: header (`hash`, `key_size`, `value_size`) + payload (`key || value`).
- `vkd3d_shader_cache_hash_key()`: FNV-1a 64-bit hash for key bytes.
- `vkd3d_shader_cache_put()` / `vkd3d_shader_cache_get()`: public store/read API.
- `vkd3d_shader_open_cache()`, `vkd3d_shader_cache_incref()`, `vkd3d_shader_cache_decref()`: lifecycle.
- Comparator `vkd3d_shader_cache_compare_key()` compares hash, key size, then key bytes.

**Dependencies**
- Internal vkd3d runtime helpers: allocators, atomics, mutexes, logging, RB-tree (`rb_*`), error enums (`VKD3D_ERROR_*`).

**Integration role**
- Backend storage for `ID3D12ShaderCacheSession::StoreValue/FindValue` in `device.c`.
- Enables multiple sessions to share one in-memory cache instance via refcounting.

**Risks / caveats**
- No persistence: disk mode not implemented here (pure RAM cache).
- Collision path logs `FIXME` if same hash+size but different bytes; relies on memcmp as final guard.
- Entire cache operations are coarse-lock serialized (single mutex).
- Duplicate key insert returns `VKD3D_ERROR_KEY_ALREADY_EXISTS` (caller must handle update strategy).

**Study notes**
- Read `vkd3d_shader_cache_compare_key()` and `vkd3d_shader_cache_put/get()` first to understand correctness model.
- Then map HRESULT translation path in `device.c` (`hresult_from_vkd3d_result`).

---

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d/device.c`

**Purpose**
- Core D3D12-on-Vulkan device/instance implementation for vkd3d.
- Covers Vulkan instance/device creation, extension/feature negotiation, queue selection, descriptor heap strategy, capability reporting, COM `ID3D12Device9` methods, shader cache session plumbing, and cleanup.

**Important symbols / configuration**
- Instance setup:
  - `vkd3d_create_instance()`, `vkd3d_instance_init()`, `vkd3d_init_vk_global_procs()`.
  - Extension tables: `optional_instance_extensions`, `required_device_extensions`, `optional_device_extensions`.
  - Env/config: `VKD3D_CONFIG`, `VKD3D_DISABLE_EXTENSIONS`.
- Device capability pipeline:
  - `vkd3d_init_device_caps()` + `vkd3d_physical_device_info_*()` chain.
  - Maps Vulkan features/properties to D3D12 options (`feature_options*`) and max feature level (`vkd3d_init_feature_level()`).
  - Optional override path: `VKD3D_CAPS_OVERRIDE`.
- Descriptor strategy:
  - `device->use_vk_heaps` decision based on descriptor indexing/update-after-bind support.
  - Layout builders: `vkd3d_vk_descriptor_heap_layouts_init()/cleanup()`.
- GPU VA emulation:
  - `vkd3d_gpu_va_allocator_*()` slab allocator + fallback region.
- Shader cache session COM object:
  - `d3d12_cache_session_*` methods.
  - Global cache registry: `cache_list` guarded by `cache_list_mutex`.
- Main COM device vtable:
  - `d3d12_device_vtbl` with many implemented methods + many `E_NOTIMPL` stubs.

**Dependencies**
- Heavy Vulkan API use (`vkCreateInstance`, `vkCreateDevice`, feature/property queries, queue family/property queries).
- D3D12 COM interfaces and DXGI types.
- Shared vkd3d subsystems: queues, descriptors, resources/heaps, formats, render pass cache, private store, threading/condvar/mutex utilities.

**Integration role**
- Central orchestration layer connecting frontend D3D12 API calls to Vulkan backend primitives.
- Provides capability façade (`CheckFeatureSupport`) consumed by D3D12 applications.
- Hosts shader cache session API and wires it to `cache.c` in-memory cache.
- Owns process-wide critical runtime behaviors (device selection, extension enabling, descriptor model, worker thread behavior).

**Risks / caveats**
- Large surface of unimplemented APIs (`FIXME`/`E_NOTIMPL`), especially newer D3D12 features.
- Capability reporting includes assumptions/forced values (e.g., many options hardcoded false, tiled resources disabled despite partial detection).
- Env var overrides can force non-native caps (`VKD3D_CAPS_OVERRIDE`), risking app misbehavior.
- Concurrency complexity:
  - Worker thread + descriptor heap dirty flushing.
  - Global shader cache session list with shared cache lifetimes.
- Extension gating is intricate; mis-detection can disable/enable wrong paths.
- Disk shader cache mode acknowledged but not implemented (`FIXME`).

**Study notes**
- Suggested read order:
  1. Instance/device creation path: `vkd3d_create_instance()` -> `vkd3d_create_vk_device()` -> `d3d12_device_init()`.
  2. Capability negotiation: `vkd3d_init_device_caps()` + `vkd3d_init_feature_level()`.
  3. Descriptor heap mode decision and layouts.
  4. `d3d12_device_CheckFeatureSupport()` switch for app-visible behavior.
  5. Shader cache session block (`d3d12_cache_session_*`) and link to `vkd3d_shader_cache_*`.


