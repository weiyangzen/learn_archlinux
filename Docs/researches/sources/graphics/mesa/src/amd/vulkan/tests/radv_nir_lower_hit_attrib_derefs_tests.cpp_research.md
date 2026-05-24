# Research: sources/graphics/mesa/src/amd/vulkan/tests/radv_nir_lower_hit_attrib_derefs_tests.cpp

Source group: `group-020786-1e0b0434fa56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/vulkan/tests/drirc.cpp`
- **Purpose**: GTest coverage for RADV DRI config/envvar overrides that should affect exposed Vulkan properties and pipeline key derivation.
- **Important symbols/config**:
  - `class drirc : public radv_test {}` uses shared device/envvar helpers.
  - `TEST_F(..., override_uniform_offset_alignment)` checks `radv_override_uniform_offset_alignment=16` changes `minUniformBufferOffsetAlignment`.
  - `TEST_F(..., override_compute_shader_version)` uses embedded SPIR-V compute shader and `radv_override_compute_shader_version=1`.
  - Pipeline key path uses `VK_PIPELINE_CREATE_CAPTURE_STATISTICS_BIT_KHR` and compares `VkPipelineBinaryKeyKHR` via `memcmp`.
- **Dependencies**:
  - Local test harness in `helpers.h/.cpp`.
  - Vulkan KHR pipeline key/statistics support (`GetPipelineKeyKHR` path in helper).
  - `util/macros.h` for `ARRAY_SIZE`.
- **Integration role**: Regression tests for driver override behavior that can affect ABI-like outputs (limits, cache/pipeline identity).
- **Risks**:
  - Assumes test environment supports queried extensions/features.
  - Binary key equality relies on full-byte deterministic behavior.
  - Device recreation boundary is essential; missing it would hide override semantics.
- **Study notes**:
  - Recreate device after envvar mutation is the key pattern.
  - The inline SPIR-V blob is minimal and reused across tests; useful template for key/hash stability checks.

### `sources/graphics/mesa/src/amd/vulkan/tests/helpers.cpp`
- **Purpose**: Concrete implementation of `radv_test` fixture utilities: Vulkan instance/device lifecycle, pipeline construction, key/hash extraction, and GPU-family global-key probing.
- **Important symbols/config**:
  - `vk_icdGetInstanceProcAddr` used directly to bootstrap ICD-level function loading.
  - `FUNCTION_LIST` proc pointers populated after instance creation.
  - `create_device()` enables `VK_KHR_pipeline_executable_properties`.
  - `destroy_device()` unsets tracked envvars, then destroys device/instance.
  - `get_pipeline_hash()` parses executable statistics for `"Driver pipeline hash"`.
  - `get_pipeline_key()` builds `VkPipelineCreateInfoKHR` with compute pipeline in `pNext` and calls `GetPipelineKeyKHR`.
  - `get_global_pipeline_key()` switches noop DRM shim target via `drm_shim_amdgpu_select_device(ac_get_family_name(...))`.
- **Dependencies**:
  - Vulkan API + KHR executable/key entrypoints.
  - Mesa utility macros and option APIs.
  - `drm-shim/amdgpu_noop_drm_shim.h` and AMD family naming.
- **Integration role**: Shared substrate all Vulkan RADV tests rely on for deterministic setup/teardown and key/hash retrieval.
- **Risks**:
  - Heavy `assert` usage means abrupt process aborts on setup drift.
  - Extension/function availability is assumed once device is created.
  - `destroy_pipeline()` destroys layout before pipeline (works if Vulkan permits; atypical order may be fragile across drivers/tools).
- **Study notes**:
  - Envvar lifecycle is explicit and centralized; tests should always call `destroy_device()`.
  - `GetPipelineKeyKHR(device, NULL, ...)` represents global/device key mode vs per-pipeline mode.

### `sources/graphics/mesa/src/amd/vulkan/tests/helpers.h`
- **Purpose**: Declaration of `radv_test` fixture API and Vulkan function-pointer table used by RADV Vulkan tests.
- **Important symbols/config**:
  - `FUNCTION_LIST` macro defines required Vulkan entrypoints (core + KHR key/statistics).
  - `radv_test` public helpers: device lifecycle, property queries, sparse queue probe, compute pipeline build/teardown, pipeline key/hash APIs.
  - Inline envvar management:
    - `add_envvar()` -> `os_set_option(..., true)` and tracks names in `envvars`.
    - `unset_envvars()` unsets all tracked options.
  - State members: `VkInstance`, `VkPhysicalDevice`, `VkDevice`, `VkPipelineLayout`, `VkPipeline`.
- **Dependencies**:
  - `gtest/gtest.h`, `vulkan/vulkan.h`, Mesa `os_misc`, AMD family enum.
- **Integration role**: Contract/header for all tests under this folder; enforces consistent harness behavior.
- **Risks**:
  - Destructor asserts `envvars.size()==0`; forgetting teardown causes fixture failure.
  - Raw handles/pointers are public; misuse in tests can bypass intended lifecycle discipline.
- **Study notes**:
  - Macro-driven proc pointer list is the extension point when new Vulkan calls are needed in tests.

### `sources/graphics/mesa/src/amd/vulkan/tests/misc.cpp`
- **Purpose**: Miscellaneous behavioral invariance/compatibility tests around pipeline cache UUIDs and pipeline/global key semantics.
- **Important symbols/config**:
  - `invariant_pipeline_cache_uuid`: toggles `vk_lower_terminate_to_discard`, `radv_disable_shrink_image_store`, `RADV_DEBUG=cswave32`; expects UUID unchanged.
  - `pipeline_key_rgp_fossilize`: compares key under capture-statistics mode vs `MESA_VK_TRACE=rgp` (with `RADV_THREAD_TRACE_CACHE_COUNTERS=false` for noop device compatibility).
  - `global_pipeline_key_compat`: validates expected compatibility partitions across AMD families (`CHIP_VANGOGH`, `CHIP_REMBRANDT`, `CHIP_NAVI21`, `CHIP_PHOENIX`, `CHIP_PHOENIX2`, `CHIP_NAVI33`, `CHIP_NAVI31`).
- **Dependencies**:
  - `radv_test` helper methods, AMD family enums, same inline SPIR-V compute blob approach as other tests.
- **Integration role**: Guards cache/key stability assumptions relevant to shader precompilation/distribution workflows (explicitly mentions SteamOS/Fossilize/RGP scenarios).
- **Risks**:
  - Compatibility expectations are architecture-policy sensitive; future driver policy changes may require test updates.
  - Equality checks are strict bytewise comparisons.
- **Study notes**:
  - Distinguishes per-pipeline key behavior from global key compatibility matrix behavior.
  - Good reference for “which debug/trace toggles should be key-invariant.”

### `sources/graphics/mesa/src/amd/vulkan/tests/radv_nir_lower_hit_attrib_derefs_tests.cpp`
- **Purpose**: Unit tests for NIR pass `radv_nir_lower_hit_attrib_derefs` in intersection shaders, ensuring ray hit attribute derefs lower into AMD-specific intrinsics correctly.
- **Important symbols/config**:
  - Fixture sets `b->shader->info.stage = MESA_SHADER_INTERSECTION`.
  - Core validator `validate(...)`:
    - Runs lowering pass and NIR validation.
    - Optionally rewrites `load_hit_attrib_amd` results to constants, then folds (`nir_opt_constant_folding`) and DCE.
    - Verifies no remaining `nir_var_ray_hit_attrib` deref instructions.
    - Checks `nir_intrinsic_store_hit_attrib_amd` bases, stored dword bitmap, and masked value correctness.
  - Test cases cover type/layout forms:
    - scalar/vector mixed types (`types`)
    - fixed arrays (`array`)
    - dynamic indexing (`dynamic_array`)
    - structs (`struct`)
    - array-in-struct and struct-in-array nesting.
  - Uses `RADV_MAX_HIT_ATTRIB_DWORDS` and per-dword expected masks/bitsets.
- **Dependencies**:
  - RADV NIR pass header (`nir/radv_nir.h`), NIR test framework (`tests/nir_test.h`), RADV constants.
  - NIR builder/optimization APIs and GLSL type constructors.
- **Integration role**: Protects compiler lowering correctness for ray tracing hit attribute memory model and packing semantics.
- **Risks**:
  - Randomized value generation (`srand/rand`) is seeded for determinism, but still adds complexity to debugging failures.
  - Bitmask expectations are tightly coupled to layout/packing rules; upstream type-layout changes will break tests.
- **Study notes**:
  - The `constant_fold` toggle cleanly separates static-index and dynamic-index behavior expectations.
  - `stored_dwords` bitmap is the key summary oracle for coverage of lowered writes.

