# Research: sources/gaming/vkd3d-proton/tests/d3d12_win32_exclusive.c

Source group: `group-018356-5f9da91146fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/d3d12_tessellation.c`
- **Purpose:** End-to-end tessellation conformance tests (HS/DS behavior, topology handling, tess factors, primitive IDs, stream-output counts/data) across DXBC and DXIL paths.
- **Important symbols/config:** `check_triangles_()`, `test_quad_tessellation()`, `test_tessellation_dcl_index_range*()`, `test_hull_shader_*()`, `test_tessellation_read_tesslevel()`, `test_line_tessellation()`, `test_tessellation_primitive_id()`. Uses `D3D12_PRIMITIVE_TOPOLOGY_TYPE_PATCH`, SO declarations, query heaps (`SO_STATISTICS`), root constants for tess factors.
- **Dependencies:** Heavy use of `d3d12_test_utils` helpers (`init_test_context`, `create_*_root_signature`, `check_sub_resource_uint`, readback helpers, resource transitions, command-list reset). Includes many precompiled shader headers under `shaders/tessellation/headers/`.
- **Integration role:** Validates translation/runtime correctness for tessellation-heavy game shaders and edge cases (wrong PSO topology, mismatched control-point counts, index-range declarations, phase semantics).
- **Risks:** Expected outputs rely on exact primitive ordering and per-driver behavior; several tests document runtime/driver inconsistencies (`todo_if`, WARP exceptions, “just works” comments), so portability failures can be legitimate implementation differences.
- **Study notes:** Track DXBC vs DXIL divergence points and why tests gate on `context_supports_dxil()`. The SO + query checks are especially useful for debugging HS/DS amplification and patch discard behavior.

### `sources/gaming/vkd3d-proton/tests/d3d12_test_utils.c`
- **Purpose:** Shared implementation layer for test framework utilities: numeric comparisons, resource upload/readback, feature probing, root-signature/pipeline helpers, and debug labeling.
- **Important symbols/config:** Global D3D12 entrypoint pointers; `compare_float()/compare_vec4()`, `upload_*`, `get_buffer_readback_with_command_list()`, `check_sub_resource_*`, `context_supports_dxil_()`, `create_*_root_signature_()`, `create_compute_pipeline_state_()`, half-float conversions.
- **Dependencies:** `d3d12_crosstest.h`, COM D3D12 interfaces, queue execution/fence sync helpers from header inlines/macros.
- **Integration role:** Central correctness and synchronization substrate used by almost all test files; encapsulates command list close/execute/wait patterns and tolerance comparisons.
- **Risks:** `compare_float` ULP-based logic and strict sync assumptions can mask/over-report errors if used with wrong tolerances; command list close+execute inside helpers can surprise callers if they expect batched recording.
- **Study notes:** When analyzing any test failure, first verify helper behavior and resource state transitions here before assuming shader/runtime bugs.

### `sources/gaming/vkd3d-proton/tests/d3d12_test_utils.h`
- **Purpose:** Core test harness header with inline constructors/helpers for buffers/textures/heaps/PSOs, context lifecycle, format math, readback infrastructure, and assertion macros.
- **Important symbols/config:** `struct test_context_desc`, `struct test_context`, `init_test_context_()/destroy_test_context_()`, `init_pipeline_state_desc*()`, `create_*buffer/texture*()`, `get_texture_readback_with_command_list()`, `format_*` helpers, many `#define` wrappers injecting `__LINE__`.
- **Dependencies:** D3D12/DXGI headers, `d3d12_crosstest` assertion macros, optional RenderDoc on Win32, optional Device10 APIs for enhanced barriers/resource3 paths.
- **Integration role:** Defines the test coding style and default pipeline setup (fullscreen tri VS + green PS fallback); acts as the abstraction boundary between tests and raw D3D12 boilerplate.
- **Risks:** Very broad inline surface can hide side effects (implicit command-list close/execute in readback paths); defaults (formats, topology, shaders) can accidentally influence tests if not overridden.
- **Study notes:** Understand `test_context_desc` flags (`no_root_signature`, `no_pipeline`, etc.) and state transitions first; many tests depend on these defaults more than is obvious.

### `sources/gaming/vkd3d-proton/tests/d3d12_tests.h`
- **Purpose:** Central manifest of test entry points via `decl_test(...)`; effectively the registry/order contract for the test runner.
- **Important symbols/config:** Large sequential `decl_test` list, including tessellation/VRS/VA/win32-exclusive tests and hundreds of other API/behavior tests.
- **Dependencies:** Requires `decl_test` macro from including translation unit; comments indicate ordering constraints (SDK/d3d12core loading tests first).
- **Integration role:** Single source of truth for which tests are built/exposed; adding/removing tests is coordinated here.
- **Risks:** Order-sensitive tests can regress if declaration order changes; missing declaration silently drops coverage despite implementation existing.
- **Study notes:** Use this file to map feature areas to concrete test names and to verify coverage symmetry (DXBC/DXIL paired cases).

### `sources/gaming/vkd3d-proton/tests/d3d12_va.c`
- **Purpose:** Validates GPU virtual address handling with non-zero VB/IB offsets in one upload buffer and indexed draw correctness.
- **Important symbols/config:** `test_gpu_virtual_address()`, manual offsets (`vb_offset=0x200`, `ib_offset=0x500`), custom VS/PS bytecode, IA layout with position/color.
- **Dependencies:** `init_test_context`, `create_empty_root_signature`, `create_pipeline_state`, upload-buffer map/unmap, render-target readback check helper.
- **Integration role:** Guards VA arithmetic/path correctness in input assembler and buffer views, a common source of subtle translation bugs.
- **Risks:** Single happy-path case; does not stress alignment edge cases or out-of-range offsets beyond this scenario.
- **Study notes:** Good minimal repro pattern for investigating address-offset regressions in IA bindings.

### `sources/gaming/vkd3d-proton/tests/d3d12_vrs.c`
- **Purpose:** Variable Rate Shading validation suite: tier1/tier2 shading-rate combiners, shading-rate image interaction, DXBC vs DXIL behavior, and depth-write interaction with VRS.
- **Important symbols/config:** `test_vrs()`, `test_vrs_dxil()`, `test_vrs_image()`, `test_vrs_depth_write()`. Uses `ID3D12GraphicsCommandList5`, `RSSetShadingRate`, `RSSetShadingRateImage`, tier checks (`is_vrs_tier1_supported`, `is_vrs_tier2_supported`), and fixed expected encoded colors.
- **Dependencies:** VRS shader headers under `shaders/vrs/headers/`, test utils (context creation, readback, depth-stencil helper, transitions), DXIL support probing.
- **Integration role:** Ensures D3D12 VRS semantics are respected, including combiner rules and the spec-sensitive depth export behavior under coarse shading.
- **Risks:** Hardware/vendor variance is explicitly acknowledged; some expectations encode known spec-vs-implementation mismatches, so failures may require per-vendor triage.
- **Study notes:** `test_vrs_depth_write()` is high-value for spec interpretation: it captures the “SV_Depth forces 1x1” behavior and documents cross-vendor caveats.

### `sources/gaming/vkd3d-proton/tests/d3d12_win32_exclusive.c`
- **Purpose:** Win32-only API behavior tests for clock calibration, heap import from host memory/file mappings, and `WRITE_WATCH` heap functionality.
- **Important symbols/config:** `test_clock_calibration()`, `test_open_heap_from_address()`, `test_write_watch()`. Uses `_WIN32` guards and skip paths on non-Windows.
- **Dependencies:** Win32 APIs (`VirtualAlloc`, `VirtualFree`, `CreateFileMappingA`, `MapViewOfFile`, `GetWriteWatch`, `ResetWriteWatch`) plus D3D12 device3 heap-import methods.
- **Integration role:** Covers platform-specific D3D12 interoperability features not meaningful on native Linux; helps prevent regressions in Windows-native and Proton-on-Windows flows.
- **Risks:** Highly environment/driver dependent; contains `todo` expectations and partial-support branches, so results may differ by kernel-mode driver capabilities.
- **Study notes:** Treat as capability-probing tests as much as correctness tests; when failures occur, separate API availability limits from actual implementation bugs.

