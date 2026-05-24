# Research: sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_connection_mocks.c

Source group: `group-026107-ce611ff64d57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/CMakeLists.txt`
- **Purpose**: Defines cmocka unit-test targets for pipeline behaviors (`pipeline_new`, `pipeline_connect_upstream`, `pipeline_free`) and conditionally builds a small static helper lib for multicore non-host runs.
- **Important symbols/config**:
  - `if(CONFIG_MULTICORE AND NOT BUILD_UNIT_TESTS_HOST)` gates `pipeline_lib`.
  - `-fdata-sections -ffunction-sections` plus `-Wl,--gc-sections` trims unused code paths to avoid unresolved refs in test link.
  - `arch_src` points to `src/drivers/intel/cavs/idc.c`.
  - `cmocka_test(...)` enumerates production `.c` files linked directly into each test binary.
- **Dependencies**:
  - Core pipeline/audio sources (`pipeline-graph.c`, `pipeline-schedule.c`, buffers, stream helpers).
  - IPC helpers (`ipc3/helper.c`, `ipc-common.c`, `ipc-helper.c`).
  - Test mocks (`notifier_mocks.c`, `pipeline_connection_mocks.c`).
- **Integration role**: Acts as composition layer binding unit tests to real SOF pipeline implementation with selective mocks.
- **Risks**:
  - `src/audio/component.c` appears duplicated in target source lists; may be harmless but can cause duplicate object/symbol concerns depending on cmake macro behavior.
  - Link-time garbage collection can hide missing dependencies that would appear in full builds.
- **Study notes**: Good entry point for test surface mapping; source lists reveal exactly which pipeline subsystems each test exercises.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_connect_upstream.c`
- **Purpose**: Validates `pipeline_complete()` connection/finalization behavior across status checks, endpoint marking, same-pipeline traversal, and cross-pipeline boundaries.
- **Important symbols/config**:
  - `setup/teardown` use `get_standard_connect_objects()` / `free_standard_connect_objects()`.
  - `cleanup_test_data()` resets graph lists before each scenario.
  - Key constants from mocks: `PIPELINE_ID_SAME`, `PIPELINE_ID_DIFFERENT`.
  - Assertions target `pipeline.status`, `comp_dev.pipeline`, `source_comp`, and buffer list topology (`bsink_list`, `bsource_list`).
- **Dependencies**:
  - Cmocka and local mock headers.
  - Production structs/APIs from `component.h`, `pipeline.h`, `ipc-config.h`, scheduler headers.
  - Linked implementation from CMake source list (pipeline + buffer + IPC internals).
- **Integration role**: Behavioral spec for pipeline graph completion logic, especially traversal directionality and filtering of components from other pipelines.
- **Risks**:
  - Heavy direct list manipulation in tests can couple tightly to internal list invariants and break with refactors.
  - Some tests ignore return code from `pipeline_complete()`, reducing failure diagnosability.
  - Relies on shallow copy `struct pipeline result = test_data->p;` while containing pointers; ownership/lifetime mistakes are easy.
- **Study notes**: Most useful for understanding intended semantics of cross-pipeline connection pruning and how scheduler/source endpoint are selected.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_connection_mocks.c`
- **Purpose**: Provides fixture construction/reset/teardown utilities and scheduler mock ops for pipeline connection/free tests.
- **Important symbols/config**:
  - Global `extern struct schedulers *schedulers;` is initialized in fixture.
  - `schedule_mock_ops` only defines `.schedule_task_free = schedule_task_mock_free`.
  - `get_standard_connect_objects()` builds:
    - `pipeline` with `SOF_SCHEDULE_EDF`, `COMP_STATE_INIT`, `PIPELINE_ID_SAME`.
    - two `comp_dev` nodes (`id` 3 and 4, different pipeline IDs by default).
    - two `comp_buffer` links (`b1`, `b2`).
- **Dependencies**:
  - `pipeline_connection_mocks.h` for types and inline mock callback.
  - SOF IPC config/component-buffer helper APIs.
- **Integration role**: Centralized reusable fixture provider enabling deterministic topology setup across multiple test files.
- **Risks**:
  - Allocations are unchecked (`calloc` return values not validated).
  - Global `schedulers` mutation can leak/shared-state contaminate tests if run with different ordering or parallelism.
  - `free_standard_connect_objects()` frees direct pointers only; any future nested allocation in these objects may leak.
- **Study notes**: This file is the canonical definition of baseline test graph; read first before interpreting connection tests.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_connection_mocks.h`
- **Purpose**: Declares shared connection-test fixture schema and helper APIs; provides inline scheduler-task free mock.
- **Important symbols/config**:
  - `PIPELINE_ID_SAME 3`, `PIPELINE_ID_DIFFERENT 4` drive scenario branching.
  - `struct pipeline_connect_data` bundles `pipeline`, two components, two buffers.
  - `schedule_task_mock_free()` sets task to `SOF_TASK_STATE_FREE` and clears run/data pointers.
- **Dependencies**:
  - SOF component/pipeline/scheduler headers.
  - Cmocka + libc alloc headers.
- **Integration role**: Contract between fixture implementation and tests (`pipeline_connect_upstream.c`, `pipeline_free.c`).
- **Risks**:
  - Header lacks include guards/`#pragma once`; safe only if transitive include structure prevents multiple inclusion.
- **Study notes**: Inline mock callback documents expected postconditions used by `pipeline_free` assertions.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_free.c`
- **Purpose**: Tests `pipeline_free()` success path and scheduler task cleanup side effects.
- **Important symbols/config**:
  - Overrides `sof_heap_free(...)` as no-op to inspect post-free state.
  - `setup` calls `pipeline_posn_init(sof_get())` then fixture creation.
  - Assertions verify:
    - return `0`
    - `pipe_task->state == SOF_TASK_STATE_FREE`
    - `pipe_task->data == NULL`
    - `pipe_task->ops.run == NULL`
- **Dependencies**:
  - Fixture/mocks from `pipeline_connection_mocks.h`.
  - SOF pipeline/component/scheduler/task headers.
- **Integration role**: Confirms free path coordinates with scheduler abstraction (`schedule_task_free` op) rather than only memory deallocation.
- **Risks**:
  - Mocked `sof_heap_free` suppresses real deallocation behavior; memory-management regressions may be missed.
  - Typo in test name (`sheduler`) indicates low impact but weak polish.
- **Study notes**: Focuses on logical teardown state, not allocator correctness; complement with integration tests for real heap behavior.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_mocks.h`
- **Purpose**: Shared header for pipeline-new tests; mainly provides includes and setup-data struct.
- **Important symbols/config**:
  - `struct pipeline_new_setup_data` fields: `pipe_id`, `priority`, `comp_id`, optional `comp_data`.
- **Dependencies**:
  - Broad SOF IPC/scheduler headers and cmocka.
- **Integration role**: Minimal test scaffold contract consumed by `pipeline_new.c`; includes ensure required type visibility.
- **Risks**:
  - No include guard.
  - Potentially over-broad includes can increase compile coupling/time.
- **Study notes**: Lightweight, but useful to identify minimal inputs needed by `pipeline_new()` in this test suite.

### FILE: `sources/multimedia/sof/test/cmocka/src/audio/pipeline/pipeline_new.c`
- **Purpose**: Smoke test ensuring `pipeline_new()` can create a pipeline with basic IDs/priority.
- **Important symbols/config**:
  - `setup` initializes pipeline position subsystem and allocates `pipeline_new_setup_data`.
  - Test calls `pipeline_new(NULL, pipe_id, priority, comp_id, NULL)`.
  - Manually frees `result->msg->tx_data`, `result->msg`, and `result` via `rfree`.
- **Dependencies**:
  - `pipeline_mocks.h`, SOF pipeline/component/scheduler headers, cmocka.
- **Integration role**: Basic constructor viability check; ensures test-linked implementation can instantiate pipeline object.
- **Risks**:
  - Only asserts non-null; no validation of field initialization or scheduler/message configuration.
  - Manual deep-free assumes specific allocation layout; may break if constructor internals change.
- **Study notes**: Treat as minimal liveness test, not behavioral contract; deeper constructor invariants need additional assertions/tests.

