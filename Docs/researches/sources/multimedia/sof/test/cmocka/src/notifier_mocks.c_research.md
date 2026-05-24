# Research: sources/multimedia/sof/test/cmocka/src/notifier_mocks.c

Source group: `group-026097-a753134c6dd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/CMakeLists.txt`
- **Purpose**: Defines the `cmocka/src` test build composition by delegating to subdirectories.
- **Important symbols/config**: Uses three `add_subdirectory(...)` entries: `audio`, `lib`, `math`.
- **Dependencies**: CMake directory structure must contain those subfolders with valid CMake targets.
- **Integration role**: Acts as the top-level aggregator for source-side unit-test support code in this subtree.
- **Risks**: Minimal logic here; breakage is mostly structural (missing/renamed subdirs).
- **Study notes**: Follow into `audio/`, `lib/`, `math/` to map actual test binaries and shared mock utilities.

### `sources/multimedia/sof/test/cmocka/src/common_mocks.c`
- **Purpose**: Provides broad weak-link mock/stub implementations for SOF runtime/platform functions so unit tests can link and run without full firmware environment.
- **Important symbols/config**:
  - `#define WEAK __attribute__((weak))` enables per-test overrides.
  - Global weak contexts: `_ipc`, `platform_timer`, `schedulers`, `sof`, trace contexts.
  - Memory APIs mocked: `r{b,z,m}alloc*`, `rfree`, `sof_heap_alloc/free`, module alloc/free helpers.
  - Safety helpers: `memcpy_s`, `memset_s`, `rstrlen`.
  - Panic path: `__panic()` calls `fail_msg(...)` then exits.
  - Large set of platform/scheduler/IPC/time/cache stubs return neutral values.
  - Compile-time behavior gated by `CONFIG_TRACE`, `CONFIG_LIBRARY`, `CONFIG_MULTICORE`, `!__XCC__`.
  - Bare-metal syscall/math fallback shims for non-library xtensa-like builds.
- **Dependencies**:
  - Heavy dependence on SOF headers (`rtos/*`, `sof/*`, `arch/*`) and cmocka.
  - Uses libc allocation/string functions and cmocka assertions.
- **Integration role**:
  - Central link-time compatibility layer for many tests; avoids needing real RTOS, IPC, clocks, cache ops, notifier backends.
  - Weak symbols allow specialized tests to replace only needed behavior.
- **Risks**:
  - Many stubs silently succeed or return `0/NULL`, which can mask real runtime failures.
  - Allocation mocks ignore flags/alignment semantics.
  - Timing/clock conversions returning zero can hide scheduling bugs.
  - `memset_s` ignores `size2` contract details; behavior differs from stricter implementations.
  - Global state is process-wide and may leak across tests if not reset.
- **Study notes**:
  - Track which tests override these weak symbols to understand real behavior coverage.
  - Identify critical APIs that should fail/validate more realistically for higher-fidelity tests.

### `sources/multimedia/sof/test/cmocka/src/notifier_mocks.c`
- **Purpose**: Implements an in-memory mock notifier subsystem (register, emit, unregister) for tests.
- **Important symbols/config**:
  - `struct callback_handle` stores receiver/caller/callback + list linkage.
  - Static singleton `static struct notify *_notify;`.
  - `arch_notify_get()` lazily allocates notifier and initializes `NOTIFIER_ID_COUNT` lists.
  - `notifier_event()` dispatches callbacks with caller filtering (`NULL` as wildcard).
  - `notifier_register()` validates type, allocates handle (`rzalloc`), appends to list.
  - `notifier_unregister()` / `_all()` remove and free handles.
- **Dependencies**:
  - SOF list and notifier APIs (`sof/list.h`, `sof/lib/notifier.h`), allocator (`rzalloc`).
  - `NOTIFIER_ID_COUNT` and `enum notify_id` contracts from notifier headers.
- **Integration role**:
  - Supplies deterministic callback wiring for components/tests relying on SOF notifier infrastructure.
- **Risks**:
  - Singleton `_notify` is never fully freed; cross-test contamination risk.
  - No locking; not thread-safe for concurrent test execution.
  - `core_mask`, `data_size`, `flags` are ignored, reducing fidelity versus production behavior.
- **Study notes**:
  - Verify test harness teardown/reset strategy for `_notify` state.
  - Check whether any tests assume core-mask filtering (currently absent).

### `sources/multimedia/sof/test/cmocka/src/util.h`
- **Purpose**: Inline test helpers to create/free mock source/sink `comp_buffer` objects with initialized stream/component metadata.
- **Important symbols/config**:
  - `create_test_sink(...)` / `create_test_source(...)` allocate `buffer_new(...)`, zero stream memory, optionally attach to device lists, allocate endpoint `comp_dev`, set `COMP_STATE_PREPARE`, frame format, channels.
  - `free_test_sink(...)` / `free_test_source(...)` free endpoint comp then `buffer_free(...)`.
- **Dependencies**:
  - SOF component/buffer/stream APIs: `buffer_new`, `buffer_free`, `audio_stream_set_*`, list operations, `struct sof_ipc_buffer`.
  - libc `calloc`.
- **Integration role**:
  - Convenience setup/teardown utilities for audio component unit tests; reduces repetitive fixture code.
- **Risks**:
  - No explicit NULL-check after `buffer_new`/`calloc`; potential test crash on allocation failure.
  - Assumes `buffer->stream.addr` valid and sized to `buffer_size`.
  - Helper ownership rules are implicit; misuse can cause double-free/leaks.
- **Study notes**:
  - Confirm upstream test patterns always pair create/free helpers.
  - Consider adding assertions in helpers for clearer failure diagnostics in tests.

