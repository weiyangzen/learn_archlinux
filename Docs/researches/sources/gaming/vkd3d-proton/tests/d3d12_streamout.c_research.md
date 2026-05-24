# Research: sources/gaming/vkd3d-proton/tests/d3d12_streamout.c

Source group: `group-018355-471daaeb1967`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_sparse.c`

- **Purpose:** Exhaustive conformance/stability tests for D3D12 sparse (tiled/reserved) resources: tiling metadata, mapping/copy semantics, shader feedback, and lifetime behavior.
- **Important symbols/configuration:** `TILE_SIZE` (64 KiB), `compute_tile_count()`, `set_region_offset()`, `set_region_size()`, and large table-driven `tests[]` in `test_get_resource_tiling()` covering dimensions, formats, mip chains, tile shapes, and minimum `D3D12_TILED_RESOURCES_TIER`.
- **Major test blocks:** `test_get_resource_tiling`, `test_update_tile_mappings*`, `test_copy_tiles`, `test_buffer_feedback_instructions_*`, `test_texture_feedback_instructions_*`, `test_sparse_buffer_memory_lifetime`, `test_reserved_resource_mapping`, `test_sparse_depth_stencil_rendering`, `test_sparse_default_mapping`.
- **Dependencies:** `d3d12_crosstest.h` harness utilities (`init_test_context`, readback helpers, transitions, queue helpers) plus many embedded shader headers under `shaders/sparse/headers/*.h`.
- **Integration role:** Validates vkd3d-proton’s D3D12 sparse emulation against nuanced API behavior (packed mips, tier gating, NULL/REUSE/SKIP flags, CopyTileMappings/CopyTiles directions, residency feedback instructions, depth/stencil sparse behavior).
- **Vendor/runtime nuances encoded:** `todo_if(is_radv_device(...))`, `bug_if(use_warp_device)`, AMD/NV behavior differences in standard-mip handling, and optional undefined-behavior exploration blocks.
- **Risks:** Heavy GPU/driver dependence and broad edge-case surface can produce flaky results; some checks are intentionally permissive (`>=` for tile counts/standard mips) due to cross-driver variance; stress loops (e.g., 100 iterations) increase runtime sensitivity.
- **Study notes:** Read this file as a sparse-resource spec map: start with tiling introspection, then mapping/copy operations, then shader-observed residency, then robustness/lifetime tests.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_streamout.c`

- **Purpose:** Stream-output correctness tests, especially primitive-restart interaction and index-buffer edge cases.
- **Important symbols/configuration:** SO declaration captures `SV_Position` with stride 16, root signature flag `D3D12_ROOT_SIGNATURE_FLAG_ALLOW_STREAM_OUTPUT`, `D3D12_SO_NO_RASTERIZED_STREAM`.
- **Major test blocks:** `test_primitive_restart_list_topology_stream_output`, `test_vertex_shader_stream_output` (DXBC and DXIL wrappers), `test_index_buffer_edge_case_stream_output`.
- **Behavior under test:** Primitive restart only affecting strip topologies, correct SO byte counter updates, deterministic captured vertex payload ordering, and handling of unusual IA state (`NULL` IB, zero GPU VA, `DXGI_FORMAT_UNKNOWN` as IB format).
- **Dependencies:** `d3d12_crosstest.h` helpers for PSO/context setup and readback; embedded VS bytecode and test data tables.
- **Integration role:** Guards vkd3d-proton against regressions in IA/SO translation paths that many apps rely on indirectly.
- **Risks:** Some behavior is “illegal but observed” on native drivers (explicitly documented in comments), so portability expectations are nuanced; stream output may be unsupported (`E_NOTIMPL`) and tests skip accordingly.
- **Study notes:** The expected-output arrays are the key oracle; they encode exact semantics for restart/list distinctions and degenerate index-buffer cases.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_sync.c`

- **Purpose:** Broad fence/queue synchronization validation: ordering, waits/signals, events, multithread waits, cross-queue dependencies, and deadlock/rewind stress behavior.
- **Important symbols/configuration:** Extensive use of `ID3D12Fence`, `queue_signal()`, `queue_wait()`, `SetEventOnCompletion`, and `ID3D12Device1_SetEventOnMultipleFenceCompletion`; stress toggles for shared vs non-shared fence paths.
- **Major test blocks:** `test_queue_wait`, `test_graphics_compute_queue_synchronization`, `test_fence_values`, `test_cpu_signal_fence`, `test_gpu_signal_fence`, `test_multithread_fence_wait`, `test_create_fence`, `test_fence_wait_robustness*`, `test_fence_wait_multiple*`, `test_concurrent_signal_stress`, and several deadlock/availability stress tests.
- **Dependencies:** `d3d12_crosstest.h` synchronization/thread/event helpers, small embedded shaders (graphics/compute), plus `shaders/sync/headers/gpu_load.h` for heavy queue pressure.
- **Integration role:** Acts as a regression net for correctness and liveness of vkd3d-proton fence emulation under real-world race patterns and queue topologies (graphics + compute + cross-queue ping-pong).
- **Platform-specific handling:** Shared-handle fence paths are guarded with `_WIN32`; Linux skips some shared tests. Comments document behaviors difficult to emulate exactly (kernel-handle lifetime, ticketing semantics).
- **Risks:** Intentional race/deadlock stress can be long-running and non-deterministic; some checks acknowledge racy windows or known limitations (`todo_if(shared_handles)`, comments about Proton/shared-path issues).
- **Study notes:** Separate “API contract” tests (values/events/multi-wait) from “liveness stress” tests; this file is both correctness and robustness coverage, not just functional validation.

