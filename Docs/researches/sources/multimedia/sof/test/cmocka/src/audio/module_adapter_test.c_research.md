# Research: sources/multimedia/sof/test/cmocka/src/audio/module_adapter_test.c

Source group: `group-026098-764c2c699f40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/audio/CMakeLists.txt`

**Purpose**
- Declares which audio cmocka test subdirectories are built under `test/cmocka/src/audio`.
- Gates optional test suites behind component config flags.

**Important symbols/configuration**
- Unconditional: `buffer`, `component`, `pcm_converter`, `pipeline`.
- Conditional flags and dirs:
  - `CONFIG_COMP_MIXER` -> `mixer`
  - `CONFIG_COMP_VOLUME` -> `volume`
  - `CONFIG_COMP_MUX` -> `mux`
  - `CONFIG_COMP_SEL` -> `selector`
  - `CONFIG_COMP_IIR` -> `eq_iir`
  - `CONFIG_COMP_FIR` -> `eq_fir`
  - `CONFIG_COMP_DRC` -> `drc`

**Dependencies**
- Relies on CMake config variables (`CONFIG_COMP_*`) being defined by the broader SOF test/build system.
- Depends on each referenced subdirectory providing valid CMake targets.

**Integration role**
- Acts as the audio-test aggregation layer, aligning compiled test coverage with enabled DSP components.

**Risks**
- If a component is enabled but its test subdir is missing/broken, configure/build failure occurs.
- Disabled flags can silently reduce test coverage for corresponding modules.

**Study notes**
- Useful entry point to map component feature flags to available unit-test coverage.


## `sources/multimedia/sof/test/cmocka/src/audio/module_adapter.h`

**Purpose**
- Defines shared test data structures and setup/teardown API for processing-module adapter tests.

**Important symbols/configuration**
- `struct processing_module_test_parameters`:
  - Core knobs: `channels`, `frames`, `buffer_size_ms`, `source_format`, `sink_format`.
  - Verification callback: `verify(...)`.
- `struct processing_module_test_data`:
  - Runtime allocations: `mod`, `sinks`, `sources`, `input_buffers`, `output_buffers`.
  - Topology sizing: `num_sources`, `num_sinks`.
  - Embedded `parameters` plus copied `verify`.
- Functions:
  - `module_adapter_test_setup(...)`
  - `module_adapter_test_free(...)`

**Dependencies**
- Uses SOF types declared elsewhere (`processing_module`, `comp_buffer`, `input_stream_buffer`, `output_stream_buffer`).
- Callback contract depends on module and buffer semantics from SOF audio framework.

**Integration role**
- Standardizes fixture shape for tests needing synthetic source/sink streams around a processing module.

**Risks**
- Header does not encode ownership/lifetime rules; misuse can cause leaks or invalid frees.
- `verify` duplication (`parameters.verify` and `test_data.verify`) may drift if callers mutate one path.

**Study notes**
- Start here to understand expected fixture contract before reading individual module tests.


## `sources/multimedia/sof/test/cmocka/src/audio/module_adapter_test.c`

**Purpose**
- Implements fixture setup and teardown helpers for module-adapter unit tests.

**Important symbols/configuration**
- `module_adapter_test_setup(...)`:
  - Allocates `processing_module` and `comp_dev`, links `dev->mod` / `mod->dev`.
  - Initializes `dev->bsource_list` and `dev->bsink_list`.
  - Allocates pointer arrays sized by `num_sources` / `num_sinks`.
  - Computes sink/source buffer sizes as:
    - `frames * get_frame_bytes(format, channels) * buffer_size_ms`
  - Creates test endpoints with `create_test_sink` / `create_test_source`.
  - Wraps stream pointers into `output_stream_buffer` / `input_stream_buffer`.
  - Copies callback: `test_data->verify = parameters->verify`.
- `module_adapter_test_free(...)`:
  - Frees all per-source and per-sink objects, then arrays, then `dev` and `mod`.

**Dependencies**
- Test utilities from `../util.h` (`test_malloc`, `test_calloc`, `test_free`, `create_test_*`, `free_test_*`).
- SOF frame math: `get_frame_bytes(...)`.
- SOF module/component types from `component.h` and module adapter generic header.
- CMocka includes present, though this file mainly provides fixture plumbing.

**Integration role**
- Reusable fixture backend used by multiple audio module-adapter tests; centralizes buffer/device construction so test cases focus on processing behavior.

**Risks**
- No local error handling for allocation/helper failures; relies on test alloc wrappers to abort or handle internally.
- Size formula multiplies by `buffer_size_ms` directly; correctness assumes upstream convention for `frames` and time scaling.
- Teardown assumes full successful setup; partial setup scenarios are not guarded in this snippet.

**Study notes**
- For behavior debugging, inspect `util.h` helpers next, since most memory/error semantics are delegated there.
- Verify assumptions about `frames` units and `buffer_size_ms` meaning in surrounding test framework to validate buffer sizing logic.

