# Research: sources/gaming/vkd3d-proton/tests/descriptor_performance.c

Source group: `group-018357-c04682f28950`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/vkd3d-proton/tests/d3d12_workgraphs.c`
- **Purpose:** Comprehensive conformance/regression tests for D3D12 Work Graphs (feature detection, PSO creation, dispatch modes, custom input layouts, recursion, local root args, and multi-node behavior).
- **Important symbols/config:** `test_context_workgraph`, `init_workgraph_test_context()`, `check_work_graph_properties()`, `create_workgraph_pso()`, `execute_workgraph_pso_simple()`, `execute_workgraph_test()`, `workgraph_test_desc`, and expected-value callbacks like `basic_expected()`.
- **Dependencies:** `d3d12_crosstest.h`, `ID3D12Device5`, `ID3D12GraphicsCommandList10`, root-signature helpers, readback helpers, plus many generated shader DXIL headers under `shaders/workgraph/headers/`.
- **Integration role:** Part of the main `d3d12` test binary; validates that vkd3d-proton’s Work Graph implementation matches API semantics across CPU/GPU inputs and edge cases.
- **Risks:** Known vendor/runtime quirks are encoded (`AMD` stride-0 hangs, `WARP` multi-input bugs); relies on partly undocumented node ordering; comments note ambiguity around scratch memory initialization timing.
- **Study notes:** Map each `test_workgraph_*` function to its shader header and dispatch mode; this file is effectively a behavioral spec for expected Work Graph outcomes.

## `sources/gaming/vkd3d-proton/tests/descriptor_performance.c`
- **Purpose:** Micro-benchmark descriptor heap operations (SRV creation and descriptor copies) at very large scale.
- **Important symbols/config:** `setup()`, `get_time()`, `fill_descriptor_heap_srv()`, `copy_descriptor_heap()`, `copy_descriptor_heap_single()`, `zero_descriptor_heap()`, `do_benchmark_run()`.
- **Dependencies:** D3D12 runtime entry points loaded via `get_d3d12_pfn`, plus `d3d12_crosstest.h` utilities for device/texture creation.
- **Integration role:** Standalone executable `descriptor-performance` (not part of normal pass/fail conformance output).
- **Risks:** Extremely heavy workload (1M descriptors, repeated 100 times) can cause long runtimes and memory pressure; timing noise likely high across drivers/systems.
- **Study notes:** Treat outputs as comparative trend data (driver/backend behavior), not strict pass/fail metrics.

## `sources/gaming/vkd3d-proton/tests/meson.build`
- **Purpose:** Build wiring for the test suite and benchmark binaries.
- **Important symbols/config:** `vkd3d_test_deps`, `d3d12_test_utils_lib`, `d3d12_test_src`, executables `d3d12`, `descriptor-performance`, `pso-library-bloat`.
- **Dependencies:** Core deps `lib_d3d12`, `vkd3d_common_dep`, and `lib_dxgi` on Windows.
- **Integration role:** Central registry for which test sources are compiled and how they link.
- **Risks:** Platform-specific dependency gating must stay aligned with source requirements; forgetting to add new test files here silently excludes them from builds.
- **Study notes:** `d3d12_workgraphs.c` is included in `d3d12_test_src`, while stress/perf tools are separate executables.

## `sources/gaming/vkd3d-proton/tests/pso_library_bloat.c`
- **Purpose:** Stress test pipeline library growth and memory behavior when storing many unique compute PSOs.
- **Important symbols/config:** Large embedded `cs_code_dxil` blob, `log_process_memory()` (Linux), nested loops (`100` libraries × `100` PSOs each), per-iteration serialization via `GetSerializedSize()` + `Serialize()`.
- **Dependencies:** `ID3D12Device1`, `ID3D12PipelineLibrary`, root-signature creation helpers from `d3d12_crosstest.h`.
- **Integration role:** Standalone executable `pso-library-bloat` for investigating bloat/perf regressions, not routine correctness.
- **Risks:** High CPU/memory pressure; missing checks on `StorePipeline()` result; serialized buffers can become very large.
- **Study notes:** Use printed serialized-size trend plus Linux `VmData` logs to correlate in-memory growth vs serialized growth.

## `sources/gaming/vkd3d-proton/tests/test-runner.sh`
- **Purpose:** Parallel test launcher for the `d3d12` test binary with optional per-test logs and stress-test filtering.
- **Important symbols/config:** `VKD3D_SHADER_CACHE_PATH=0`, `--output-dir`, `--run-stress-tests`, `--jobs`, per-test execution through `VKD3D_TEST_MATCH`, progress/failure summary.
- **Dependencies:** Bash features (`mapfile`, `wait -n -p`), `/proc/cpuinfo`, and a test binary supporting `--list-tests`.
- **Integration role:** Convenience/CI harness to run many independent tests concurrently.
- **Risks:** Unknown-arg branch does not `shift` (can loop forever); `run_tests()` can overrun remaining tests when jobs > remaining items; unquoted array append paths can split words.
- **Study notes:** Good candidate for hardening (`set -euo pipefail`, safer bounds checks, robust arg handling).

## `sources/gaming/vkd3d-proton/tests/vkd3d_api.c`
- **Purpose:** API-level validation of vkd3d instance/device lifecycle, extension handling, Vulkan interop accessors, reference semantics, and format mapping.
- **Important symbols/config:** `instance_default_create_info`, `device_default_create_info`, `create_device()`, many `test_*` functions, fake Vulkan hooks (`fake_vkGetInstanceProcAddr`, `fake_vkCreateDevice`, etc.), `START_TEST(vkd3d_api)`.
- **Dependencies:** `vkd3d.h`, Vulkan loader/runtime, D3D12 COM interfaces, `d3d12_test_utils.h`.
- **Integration role:** Core interoperability test for vkd3d public API contracts and backend assumptions.
- **Risks:** Visible probable typo/bug in `test_optional_device_extensions()` (`optional_device_extensions` appears overwritten with `ARRAY_SIZE(...)` instead of setting a count field); extension-dependent tests can be environment-sensitive/skipped.
- **Study notes:** This file doubles as an examples catalog for consuming vkd3d APIs (queue acquisition, parent object, physical device selection, format conversion).

## `sources/gaming/vkd3d-proton/tests/vkd3d_common.c`
- **Purpose:** Unit tests for common utility helpers.
- **Important symbols/config:** `test_parse_version()` for `vkd3d_parse_version`, and `test_bitmask_is_contiguous()` for `vkd3d_bitmask_is_contiguous`.
- **Dependencies:** `vkd3d_common.h` and `vkd3d_test.h`.
- **Integration role:** Lightweight correctness guard for foundational helper logic used across the project.
- **Risks:** Primarily fixed-case testing; edge behavior outside listed cases depends on utility implementation, not exhaustive property tests.
- **Study notes:** Useful reference for intended parser permissiveness (`""`, `".3"`, `"2.3.0"`) and contiguous-mask semantics.

