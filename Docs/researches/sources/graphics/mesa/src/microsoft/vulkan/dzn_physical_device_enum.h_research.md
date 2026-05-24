# Research: sources/graphics/mesa/src/microsoft/vulkan/dzn_physical_device_enum.h

Source group: `group-021648-431784b81c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_meta.c`
- **Purpose**: Builds and owns “meta” helper pipelines/shaders used by the D3D12-backed Vulkan driver for indirect draw argument rewriting, triangle-fan index rewriting, and blit operations.
- **Important symbols/config**:
  - `dzn_meta_compile_shader()`: NIR -> DXIL compile/validate path with debug printing (`DZN_DEBUG_NIR`, `DZN_DEBUG_DXIL`, `DZN_DEBUG_INTERNAL`, `DZN_DEBUG_EXPERIMENTAL`).
  - Indirect draw meta init/teardown: `dzn_meta_indirect_draw_init/finish`.
  - Triangle fan rewrite meta init/teardown: `dzn_meta_triangle_fan_rewrite_index_init/finish`.
  - Blit shader/context caches: `dzn_meta_blits_get_vs`, `dzn_meta_blits_get_fs`, `dzn_meta_blits_get_context`, lock-protected hash tables.
  - Global lifecycle: `dzn_meta_init()` and `dzn_meta_finish()`.
- **Dependencies**: `dzn_nir_*` shader generators, NIR/DXIL lowering and validation (`nir_to_dxil`, `dxil_validate_module`), D3D12 root signatures/PSOs/command signatures, Mesa hash tables + threading primitives.
- **Integration role**: Device-level bootstrap for emulation paths required when hardware/driver lacks native features (triangle fan support, extended indirect support tiers), and reusable blit pipeline contexts during rendering.
- **Risks**:
  - Heavy reliance on `assert()` for correctness and validation outcomes.
  - Root-parameter/register-slot layout must stay ABI-aligned with NIR-generated shaders.
  - Shader cache key packing (`dzn_nir_blit_info`, `dzn_meta_blit_key`) must remain stable.
  - Feature-gated init logic in `dzn_meta_init()` is easy to regress if D3D option checks drift.
- **Study notes**: Track the CPU/GPU ABI across `dzn_meta.c` <-> `dzn_nir.h` structs first; then follow one full path (e.g., triangle-fan indirect draw rewrite) end-to-end.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_nir.c`
- **Purpose**: Programmatically constructs NIR shaders for meta operations and specific Vulkan-to-D3D12 behavioral emulation.
- **Important symbols/config**:
  - Descriptor helper: `dzn_nir_create_bo_desc()` (creates UBO/SSBO descriptor loads in NIR).
  - Indirect draw rewrite shader: `dzn_nir_indirect_draw_shader()`.
  - Triangle-fan rewrite shaders: `dzn_nir_triangle_fan_rewrite_index_shader()` and primitive-restart variant.
  - Blit shaders: `dzn_nir_blit_vs()` and `dzn_nir_blit_fs()` (MSAA resolve modes, stencil fallback discard path).
  - Polygon point-mode emulation GS: `dzn_nir_polygon_point_mode_gs()` with culling/front-facing/depth-bias handling.
- **Dependencies**: NIR builder/intrinsics, DXIL/NIR lowering helpers (`dxil_nir_*`, `dxil_spirv_nir_*`), Vulkan sampler/coord semantics, D3D12 argument struct layouts.
- **Integration role**: Supplies generated shaders consumed by `dzn_meta.c` and pipeline compilation paths to emulate unsupported hardware features and bridge semantic gaps.
- **Risks**:
  - Complex control flow in primitive-restart rewriting loop is correctness-sensitive.
  - 16-bit index extraction/alignment logic is easy to break.
  - Depth-bias logic includes format-dependent scaling; dynamic/static bias paths must match runtime data layout.
  - TODOs indicate incomplete behavior (`VK_PROVOKING_VERTEX_MODE_LAST_VERTEX_EXT`).
- **Study notes**: Validate all struct/offset assumptions against `dzn_nir.h` and `dxil_spirv_vertex_runtime_data`; these shaders are ABI-driven more than algorithmically generic.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_nir.h`
- **Purpose**: Declares shader-generation APIs and shared ABI structs used between CPU setup code and generated NIR compute/graphics helper shaders.
- **Important symbols/config**:
  - Indirect draw/triangle-fan parameter and execute-argument structs.
  - `dzn_indirect_draw_type` bitfield key and `DZN_NUM_INDIRECT_DRAW_TYPES`.
  - Blit resolve enum and packed `dzn_nir_blit_info` hash key.
  - `dzn_nir_point_gs_info` for point-mode geometry shader generation.
- **Dependencies**: D3D12 types (`D3D12_DRAW_*`, DXGI), NIR core types, shared Vulkan-driver conventions.
- **Integration role**: Contract boundary used by both `dzn_nir.c` and `dzn_meta.c`/pipeline code; governs root constants/SSBO payload layout.
- **Risks**:
  - Bitfield and struct packing portability assumptions.
  - Any field/order change can silently desync CPU-written constants from shader reads.
- **Study notes**: Treat this as ABI spec; compare every consumer write/read site before modifying.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_physical_device_enum.h`
- **Purpose**: Declares physical-device enumeration and memory-query interfaces for D3D12 adapters.
- **Important symbols/config**:
  - `dzn_physical_device_desc`: vendor/device IDs, memory totals, LUID, WARP flag, description.
  - `d3d12_memory_info`: local/nonlocal usage+budget snapshots.
  - Entry points: `dzn_enumerate_physical_devices_dxgi`, `dzn_enumerate_physical_devices_dxcore`, `dzn_query_memory_info`, `dzn_instance_add_physical_device`.
- **Dependencies**: Vulkan instance object, WinAdapter/COM (`IUnknown`, `LUID`), DXGI/DXCore backends.
- **Integration role**: Front door for adapter discovery and registration before device creation/capability probing.
- **Risks**:
  - Backend divergence between DXGI and DXCore enumeration behavior.
  - Fixed-size description buffer and COM-handle lifetime correctness matter.
- **Study notes**: Follow call graph into implementation files to see selection policy and filtering criteria.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_pipeline.c`
- **Purpose**: Core Vulkan pipeline creation/translation layer for D3D12, including NIR generation, DXIL compilation, caching, and dynamic-state variant handling.
- **Important symbols/config**:
  - Stream-construction macros for D3D12 PSO subobjects.
  - Pipeline cache object model: `dzn_cached_blob` + serialize/deserialize ops.
  - Shader flow: SPIR-V -> NIR (`dzn_pipeline_get_nir_shader`) -> link -> binding remap -> DXIL (`dzn_pipeline_compile_shader`).
  - Cache keys/hashes for pipeline/NIR/DXIL stages (BLAKE3-based).
  - Graphics creation path: `dzn_graphics_pipeline_create()` and state translators (`translate_vi/ia/rast/ms/zsa/blend`).
  - Variant runtime path: `dzn_graphics_pipeline_get_state()` for unsupported dynamic depth-bias/stencil/strip-cut combinations.
  - Compute path mirrors graphics with dedicated compile/cache/create functions.
- **Dependencies**: `dxil_spirv_nir`, `nir_to_dxil`, dxil validator, Vulkan pipeline helpers, D3D12 feature option structs (`options14/15/16/19/21` etc.), descriptor layout remapping.
- **Integration role**: Main compilation backend connecting Vulkan pipeline API semantics to executable D3D12 PSOs and command signatures.
- **Risks**:
  - Hash/caching correctness is subtle; missing an input in hash keys can cause invalid cache hits.
  - Extensive feature-conditional behavior can produce edge regressions across hardware tiers.
  - Dynamic state fallback via pipeline variants can balloon permutations.
  - Lifetime ownership of DXIL blobs/PSO slots must stay consistent.
- **Study notes**: Best reading order is graphics pipeline compile path, then compute path, then variant/key masking logic.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_private.h`
- **Purpose**: Central internal header defining core driver data structures, enums, feature flags, limits, helper macros, and cross-module APIs.
- **Important symbols/config**:
  - Device/physical-device/instance structs and capability fields (`options*`, shader model, root signature version).
  - Meta pipeline state holders (`indirect_draws`, `triangle_fan`, `blits`).
  - Pipeline structs (`dzn_pipeline`, `dzn_graphics_pipeline`, `dzn_compute_pipeline`) and variant keys.
  - Descriptor heap/pool/layout machinery and binding translation metadata.
  - Command-buffer state dirty-bit systems and runtime sysval payloads.
  - Max stream-size macros and descriptor/index helpers.
- **Dependencies**: Broad Mesa Vulkan runtime, D3D12 COM interfaces, DXIL SPIR-V ABI helpers.
- **Integration role**: Shared schema that ties almost every compilation, command, descriptor, sync, query, and resource subsystem together.
- **Risks**:
  - High coupling: small field/layout changes can ripple widely.
  - Bitfields/unions/max-size assertions are sensitive to ABI/compiler assumptions.
  - Descriptor/pipeline root-signature indexing contracts are easy to break silently.
- **Study notes**: Use this as a map while reading `.c` files; verify each helper macro’s invariants before refactors.

### FILE: `sources/graphics/mesa/src/microsoft/vulkan/dzn_query.c`
- **Purpose**: Implements Vulkan query pools/results on top of D3D12 query heaps, resolve buffers, readback buffers, and per-query fence tracking.
- **Important symbols/config**:
  - Query heap/type mapping: `dzn_query_pool_get_heap_type`, `dzn_query_pool_get_query_type`.
  - Pool lifecycle: `dzn_query_pool_create/destroy`, mapped readback staging (`collect_buffer`/`collect_map`), `resolve_buffer`.
  - Result layout helpers: `dzn_query_pool_get_result_offset`, `..._availability_offset`, `..._result_size`.
  - API entry points: create/destroy/reset/get-results.
- **Dependencies**: D3D12 query heap/resource APIs, Vulkan query flags semantics, Mesa alloc/util/time helpers, mutex protection for fence state.
- **Integration role**: CPU-facing query result path; command submission side updates per-query fences elsewhere, and this file handles synchronization/formatting when app reads results.
- **Risks**:
  - WAIT path busy-polls every 10ms until fence appears; latency/power tradeoff.
  - Correctness depends on fence assignment discipline from command-buffer/query recording code.
  - Pipeline-statistics bit filtering must stay aligned with Vulkan flag mapping.
- **Study notes**: Pair this with command-buffer query record/resolve code to fully understand availability signaling and memory layout semantics.

