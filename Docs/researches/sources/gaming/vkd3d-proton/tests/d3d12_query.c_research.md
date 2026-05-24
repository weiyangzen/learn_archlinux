# Research: sources/gaming/vkd3d-proton/tests/d3d12_query.c

Source group: `group-018350-45eb55dd08e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/vkd3d-proton/tests/d3d12_query.c`

### Purpose
Conformance/regression tests for D3D12 query behavior in vkd3d-proton, focused on:
- Query heap creation support by type.
- Timestamp, pipeline statistics, and occlusion query correctness.
- Query resolve behavior across command-list boundaries and unusual ordering.
- Virtual/overlapping query lifetime behavior and driver/runtime edge cases.

### Important symbols and configuration
- `D3D12_QUERY_HEAP_DESC` with heap types:
  - `OCCLUSION`, `TIMESTAMP`, `PIPELINE_STATISTICS`, optional `SO_STATISTICS`.
- Test entry points:
  - `test_create_query_heap()`
  - `test_query_timestamp_write_after_read()`
  - `test_query_timestamp()`
  - `test_query_pipeline_statistics()`
  - `test_query_occlusion()`
  - `test_resolve_non_issued_query_data()`
  - `test_resolve_query_data_in_different_command_list()`
  - `test_resolve_query_data_in_reordered_command_list()`
  - `test_virtual_queries()`
- Harness helpers/macros:
  - Context setup/teardown: `init_test_context`, `init_compute_test_context`, `destroy_test_context`.
  - GPU execution/sync: `exec_command_list`, `wait_queue_idle`, `reset_command_list`.
  - Readback: `create_readback_buffer`, `get_buffer_readback_with_command_list`, `get_readback_uint64`, `release_resource_readback`.
  - Assertions/logging: `ok`, `skip`, `todo`, `vkd3d_test_set_context`.
- Fixed shader bytecode blobs used for depth-driven occlusion scenarios.
- Validation control in `test_virtual_queries()`:
  - `vkd3d_mute_validation_message("01922", ...)` / unmute.

### Dependencies
- Internal test framework via `d3d12_crosstest.h`.
- D3D12 COM interfaces (`ID3D12Device`, `ID3D12GraphicsCommandList`, `ID3D12QueryHeap`, etc.).
- GPU-dependent behavior acknowledged in assertions (e.g., `GSInvocations`, `PSInvocations`, VRS effects).

### Integration role
This file is a backend-stability gate for query semantics. It verifies that vkd3d-proton’s D3D12-to-Vulkan translation preserves:
- Query lifecycle correctness (`BeginQuery`/`EndQuery`/`ResolveQueryData`).
- Ordering guarantees under multi-list execution and read-after-write patterns.
- Expected query values for rendering and timestamp monotonicity.
It is especially relevant to preventing deadlocks/hangs and silent correctness regressions in query emulation.

### Risks and edge cases covered
- Potential hang from timestamp reset hoisting (`test_query_timestamp_write_after_read` comment calls this out explicitly).
- Resolving unissued queries (`test_resolve_non_issued_query_data`) with `todo` expectations for zeroed middle entries.
- Resolving same query repeatedly and across multiple command lists.
- Executing resolve-list before produce-list but submitting both together (`reordered_command_list`).
- Overlapping/virtualized query ranges and mixed query heaps in one stream (`test_virtual_queries`).
- Hardware variability: some counters are checked loosely (`> 0` or “might be whatever”).

### Study notes
- This file mixes strict invariant checks (monotonic timestamps, exact IA counts, exact occlusion pixel totals in controlled cases) with portability-aware checks where hardware differs.
- `test_virtual_queries()` is the densest case for understanding query virtualization assumptions.
- `todo` markers indicate known behavior gaps/unstable expectations worth tracking in future backend work.


