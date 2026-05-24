# Research: sources/graphics/mesa/src/microsoft/vulkan/dzn_descriptor_set.c

Source group: `group-021646-c4e913bf3796`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_abi_helper.h`

- **Purpose:** Thin ABI shim for D3D12 COM method calls that return structs by value, normalizing Windows/MSVC vs non-Windows calling conventions for C code in `dzn`.
- **Important symbols:** Inline wrappers `dzn_ID3D12Device4_GetCustomHeapProperties`, `dzn_ID3D12Device4_GetResourceAllocationInfo`, `dzn_ID3D12Device12_GetResourceAllocationInfo3`, `dzn_ID3D12Resource_GetDesc`, `dzn_ID3D12Heap_GetDesc`, and descriptor-heap handle getters.
- **Configuration logic:** `#ifdef _WIN32` path passes an explicit out-pointer (`&ret`) to match MSVC C++ ABI behavior; non-Windows path uses direct return value from the C macro/function.
- **Dependencies:** D3D12/DXGI interface and struct types (`ID3D12Device*`, `D3D12_*`), plus headers that provide the COM helper macros used by Mesa’s D3D12 backend.
- **Integration role:** Prevents subtle ABI mismatches at call sites across the Vulkan-on-D3D12 driver; centralizes workaround so callers can use one uniform C signature.
- **Risks / study notes:** Easy to regress if new struct-returning COM helpers are added elsewhere without wrappers; this file should be the canonical place to audit when adding new D3D12 methods returning structs.

## `sources/graphics/mesa/src/microsoft/vulkan/dzn_descriptor_set.c`

- **Purpose:** Core descriptor system for `dzn` (Mesa’s Vulkan-on-D3D12 path): descriptor set layout creation, pipeline layout/root signature construction, descriptor pool/set allocation, descriptor writes/copies, bindless mapping, and descriptor update templates.
- **Important symbols/configuration:**
  - Translation helpers: `translate_desc_stages`, `translate_desc_visibility`, `desc_type_to_range_type`, `num_descs_for_type`.
  - Layout/pipeline builders: `dzn_descriptor_set_layout_create`, `dzn_pipeline_layout_create`, `dzn_pipeline_layout_hash_stages`.
  - Heap ops: `dzn_descriptor_heap_init`, `dzn_descriptor_heap_write_*`, `dzn_descriptor_heap_pool_*`.
  - Update paths: `dzn_descriptor_set_write`, `dzn_descriptor_set_copy`, `dzn_UpdateDescriptorSetWithTemplate`.
  - Bindless/custom buffer descriptor path: `need_custom_buffer_descriptor`, `handle_custom_descriptor_cache`, `dzn_buffer_get_bindless_buffer_descriptor`.
- **Dependencies:** Vulkan runtime helpers (`vk_alloc`, `vk_descriptors`, `vk_util`), `dzn_private.h` object model, DXIL/SPIR-V bindless entry structs, D3D12 root-signature/descriptor APIs, Mesa hash/table + Blake3 utilities, synchronization (`mtx_lock`) for custom view cache.
- **Integration role:** This is the bridge from Vulkan descriptor semantics to D3D12 descriptor heaps/root parameters. It decides register spaces, per-stage visibility, dynamic buffer handling, static/immutable sampler strategy, and bindless indirection representation used by shaders.
- **Key behavioral points:**
  - Non-bindless mode may allocate paired descriptors (UAV + SRV) for storage types whose shader usage can vary.
  - Bindless mode collapses to CBV/SRV/UAV-style indexing and stores descriptor references in a mapped upload buffer (`dxil_spirv_bindless_entry` table).
  - Pipeline layout enforces D3D12 root limits (`MAX_ROOT_DWORDS=64`) and conditionally uses root signature v1.1 vs v1.2 static sampler structs.
- **Risks / study notes:**
  - High complexity around offsets/ranges (`range_idx`, `heap_offsets`, dynamic buffer offsets) makes off-by-one/fragmentation bugs likely.
  - Dual-path behavior (`device->bindless`) creates many divergent semantics; test both paths for updates/copies/templates.
  - Custom bindless buffer descriptor cache relies on per-buffer hash table + lock; failure path intentionally degrades to base view, which can mask correctness/perf issues.
  - Assertions enforce many invariants; release builds may hide invalid caller behavior, so API-level validation coverage matters.

