# Research: sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_descriptor_debug.h

Source group: `group-018331-f1c4620bc330`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/utils.c`

**Purpose**
- Core utility layer for `vkd3d`: DXGI↔Vulkan format mapping, format capability probing, compatibility/castability setup, HRESULT conversion helpers, Vulkan proc loading, COM-style helper objects, private-data store, and debug string formatters.

**Important symbols / configuration**
- Format tables: `vkd3d_formats[]`, `vkd3d_depth_stencil_formats[]`, `dxgi_format_compatibility_list[]`.
- Init/teardown flow: `vkd3d_init_format_info()` / `vkd3d_cleanup_format_info()`.
- Format queries: `vkd3d_get_format()`, `vkd3d_get_vk_format()`, `vkd3d_get_dxgi_format()`, `vkd3d_format_footprint_for_plane()`.
- Capability probing: `vkd3d_get_vk_format_properties()`, `vkd3d_init_format_sample_counts()`.
- Emulation toggles:
  - D24S8 fallback to D32S8 if unsupported.
  - A8 emulation via R8 when native `VK_FORMAT_A8_UNORM_KHR` support is insufficient.
- State validation: `is_valid_feature_level()`, `is_valid_resource_state()`, `is_valid_format()`.
- Error translation: `hresult_from_errno()`, `hresult_from_vk_result()`, `hresult_from_vkd3d_result()`.
- Vulkan dispatch loading: `vkd3d_load_vk_global_procs()`, `..._instance_procs()`, `..._device_procs()`.
- Utility COM wrappers:
  - `d3d_blob_*` (`ID3DBlob` impl).
  - `d3d_destruction_notifier_*` (`ID3DDestructionNotifier` bridge).

**Dependencies**
- Heavy dependency on `vkd3d_private.h` types/macros (`d3d12_device`, allocators, atomics, debug logging, list helpers).
- Vulkan capability queries and proc-address plumbing.
- D3D12/DXGI enums and COM idioms (`IUnknown`, `GUID`, `HRESULT`).

**Integration role**
- Foundational runtime glue used by device/resource creation and validation paths across the library.
- Determines which formats/features are exposed and how typeless/depth-stencil/view compatibility behave at runtime.
- Centralizes debug observability and API error normalization.

**Risks**
- Large static compatibility tables are correctness-critical; drift vs spec/driver behavior can cause subtle rendering/UAV bugs.
- Format emulation paths (A8, D24S8 fallback) may create behavior deltas from native D3D expectations.
- Concurrency-sensitive pieces (private store + destruction notifier callbacks + atomic map updates) rely on correct lock/ordering.
- Fixed-size compatibility list (`vk_formats` array) can overflow (warns, but may lose expected castable formats).

**Study notes**
- Trace `vkd3d_init_format_info()` first; it defines most downstream resource/view behavior.
- Compare `vk_format_features` vs `vk_format_features_castable` usage in resource/view creation code.
- Pay attention to typeless + depth/stencil selection logic in `vkd3d_get_format()`; comments document a key ambiguity fix.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/va_map.c`

**Purpose**
- Address-to-resource lookup structure for GPU virtual addresses (`VkDeviceAddress`) with fast dereference and support for placing/retrieving RTAS/OMM views at VA offsets.

**Important symbols / configuration**
- Address decomposition helpers:
  - `vkd3d_va_map_get_next_address()`
  - `vkd3d_va_map_get_block_address()`
- Two-tier storage strategy:
  - Large resources (`size >= VKD3D_VA_BLOCK_SIZE`): lock-free tree+block metadata (`l`/`r` bounds).
  - Small resources: sorted array + mutex + binary search (`vkd3d_va_map_find_small_entry()`).
- Lifecycle: `vkd3d_va_map_init()`, `vkd3d_va_map_cleanup()`, tree recursion cleanup.
- API surface:
  - Insert/remove: `vkd3d_va_map_insert()`, `vkd3d_va_map_remove()`
  - Lookup: `vkd3d_va_map_deref()`
  - RTAS/OMM paths:
    - read: `vkd3d_va_map_try_read_rtas()`
    - create/place: `vkd3d_va_map_place_acceleration_structure()`, `..._place_opacity_micromap()`

**Dependencies**
- Internal atomics (`vkd3d_atomic_ptr_*`, `vkd3d_atomic_uint64_*`), mutexes, alloc helpers.
- `vkd3d_unique_resource` and `vkd3d_view_map` APIs for lazy view creation and caching.
- Vulkan ray tracing / micromap handles.

**Integration role**
- Shared lookup service for translating shader/device addresses back to owning resources, then attaching view objects for RT acceleration structures or opacity micromaps.
- Balances read speed and memory use with mixed lock-free + locked paths.

**Risks**
- Correctness depends on subtle relaxed/acquire/release memory ordering.
- No overlap conflict resolution shown here; callers must avoid invalid overlapping VA insertions.
- Tree nodes are never reclaimed incrementally (cleanup only at map teardown), so churn can increase memory footprint.
- RTAS/OMM reuse collisions only `FIXME`-log; behavior is permissive rather than hard-fail.

**Study notes**
- Follow `vkd3d_va_map_deref_mutable()` and boundary checks (`l.va`, `r.va`) to understand hit semantics.
- Review call sites for insertion/removal to confirm VA lifetime discipline and overlap guarantees.
- Inspect `vkd3d_view_map_create_view2()` behavior for thread-safety/duplication guarantees.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_descriptor_debug.h`

**Purpose**
- Compile-time interface for descriptor QA/debug instrumentation, with full no-op fallbacks when `VKD3D_ENABLE_DESCRIPTOR_QA` is disabled.

**Important symbols / configuration**
- `VKD3D_ENABLE_DESCRIPTOR_QA` gate controls real implementation vs macro stubs.
- Sizing constants:
  - `VKD3D_DESCRIPTOR_DEBUG_DEFAULT_NUM_COOKIES` (very large cookie-space target)
  - `VKD3D_DESCRIPTOR_DEBUG_NUM_PAD_DESCRIPTORS`
- Key APIs:
  - global QA buffers/control (`alloc_global_info`, descriptor getters, barrier/clear/update helpers)
  - activity flags (`active_*`)
  - object/cookie registration (`register_*`, `unregister_cookie`)
  - descriptor write/copy tracking.
- `vkd3d_descriptor_debug_encode_buffer_va()` packs element size into top VA bits (assumes lower 48 bits meaningful).

**Dependencies**
- `vkd3d_private.h` plus `vkd3d_descriptor_qa_data.h` types.
- Vulkan descriptor buffer info types and D3D12 descriptor/resource descriptors.

**Integration role**
- Provides instrumentation hooks used by descriptor heap/resource/view code paths without forcing runtime overhead when QA is off.
- Header-level stubs keep call sites uniform regardless of build mode.

**Risks**
- VA metadata encoding assumes 48-bit address significance; unsafe if platform/driver semantics differ.
- Macro stubs include one likely type inconsistency: `vkd3d_descriptor_debug_active_log()` expands to `((void)0)` even though declared `bool`.
- Huge default cookie space implies substantial host memory intent for bitsets; must be controlled by runtime usage.

**Study notes**
- Validate `active_log()` macro behavior in non-QA builds (possible compile-time issue depending on call context).
- Trace where shader interface flags and bloom/timestamp paths are consumed for sync-validation logic.

---

## FILE: `sources/gaming/vkd3d-proton/libs/vkd3d/vkd3d_main.c`

**Purpose**
- Public entrypoints and COM wrappers around device creation and root-signature serialization/deserialization.

**Important symbols / configuration**
- Device creation: `vkd3d_create_device()`
  - enforces mutually exclusive instance inputs (`instance` vs `instance_create_info`)
  - validates minimum feature level (`>= 11_0` and in accepted set).
- Root signature deserializers:
  - `ID3D12RootSignatureDeserializer` impl (`d3d12_root_signature_deserializer_*`)
  - `ID3D12VersionedRootSignatureDeserializer` impl (`d3d12_versioned_root_signature_deserializer_*`)
  - explicit note: QueryInterface behavior intentionally mirrors broken Windows behavior (no `IUnknown` support).
- Root signature factories/serializers:
  - `vkd3d_create_root_signature_deserializer()`
  - `vkd3d_create_versioned_root_signature_deserializer()`
  - `..._for_subobject()` for DXIL subobject payload extraction
  - `vkd3d_serialize_root_signature()`
  - `vkd3d_serialize_versioned_root_signature()`

**Dependencies**
- `d3d12_device_create()`, instance refcounting API.
- `vkd3d-shader` parsing/conversion/serialization functions.
- DXIL library subobject utilities for subobject-name lookup.
- `d3d_blob_create()` from utilities for returning `ID3DBlob`.

**Integration role**
- Main external API surface bridging callers into internal device/shader infrastructure.
- Preserves D3D12 ABI expectations while routing implementation to Vulkan-backed internals.

**Risks**
- Intentional QueryInterface quirk can surprise generic COM consumers that assume `IUnknown` always works.
- `error_blob` is currently ignored on serialization failures (`FIXME`), reducing diagnostics.
- Subobject lookup is string-match based and returns `E_INVALIDARG` when not found; fragile to naming mismatches.

**Study notes**
- Start with `vkd3d_create_device()` for high-level initialization contract.
- For shader tooling/debugging, inspect version conversion flow in `GetRootSignatureDescAtVersion()`.
- Track negative `vkd3d_shader_*` return codes through `hresult_from_vkd3d_result()` for failure semantics.

