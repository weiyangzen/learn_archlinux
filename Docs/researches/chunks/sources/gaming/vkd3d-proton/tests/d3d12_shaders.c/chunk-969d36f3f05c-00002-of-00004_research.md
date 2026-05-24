## `sources/gaming/vkd3d-proton/tests/d3d12_shaders.c` (CHUNK `00002/00004`)

### Purpose
This chunk is a dense conformance block for D3D12 shader behavior in `vkd3d-proton`, focused on:
- root constants / immediate constant buffers
- sampling (`Sample`, `SampleBias`, `SampleGrad`, `SampleLevel`)
- `Load`/`Gather`/comparison sampling on 2D/array/cube textures
- SRV component mapping and `GetDimensions`
- typed UAV read/write paths
- compute shader system values, TGSM, and UAV counters

### Important symbols and configuration
- Test entry points include:
  - `test_immediate_constant_buffer()`, `test_root_constants()`
  - `test_sample_instructions()`, `test_texture_ld()`
  - `test_gather()`, `test_gather_c()`, `test_sample_c_lz()`
  - `test_cube_maps()`, `test_resinfo()`, `test_srv_component_mapping()`
  - `test_typed_buffer_uav()`, `test_typed_uav_store()`
  - `test_compute_shader_registers()`, `test_tgsm()`
  - `test_uav_load()`, `test_cs_uav_store()`, `test_uav_counters()`, `test_decrement_uav_counter()`
- Many shaders are embedded as DXBC/DXIL bytecode arrays (`DWORD ..._code[]`), often with commented HLSL above for intent.
- Root-signature patterns used heavily:
  - descriptor tables for SRV/UAV/samplers
  - 32-bit root constants
  - CBV/UAV root descriptors
- Data-driven test tables (`tests[]`) encode expected colors/values for many sampler and UAV scenarios.

### Dependencies
- Relies on shared test harness utilities (e.g., `init_test_context`, `create_pipeline_state`, `upload_texture_data`, `check_sub_resource_*`, `get_*_readback_with_command_list`, `transition_resource_state`).
- Uses D3D12 API object lifecycle and barriers extensively.
- Uses vendor-condition helpers (`is_nvidia_device`, `is_amd_windows_device`, `bug_if`) and environment flags (`use_warp_device`).

### Integration role
- Acts as a regression net for translation/runtime correctness (D3D12 semantics through vkd3d-proton/Vulkan backend).
- Verifies both graphics and compute paths, especially edge semantics (LOD clamping, gather offsets, UAV counter behavior, typed UAV format handling).
- Encodes known vendor-specific exceptions to keep CI signal usable while still documenting divergence.

### Risks / fragility points
- Very stateful command-list sequencing; missed transitions/resets can create hard-to-debug false failures.
- Exact-value expectations (including packed integer color checks) are strict and sensitive to backend precision/rounding.
- Monolithic function size and repeated setup patterns increase maintenance cost and risk of copy/paste mistakes.
- Embedded shader blobs are hard to review; correctness depends on keeping blob/HLSL intent aligned.
- Some behavior is intentionally platform-specific (`bug_if`, WARP skip), so portability assumptions are limited.

### Study notes
- Start from the HLSL comments above each shader blob; they explain intent faster than decoding DXBC.
- Use the per-test `tests[]` tables as the semantic contract (inputs: sampler/UAV constants, expected outputs).
- Track root parameter indices carefully; many tests depend on exact binding slots and register spaces.
- For failures, first inspect resource state transitions + descriptor heap contents before shader logic.
