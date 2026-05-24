# Research: sources/multimedia/sof/test/cmocka/src/audio/selector/selector_test.c

Source group: `group-026108-a404477189d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/audio/selector/CMakeLists.txt`

**Purpose**
- Defines the `selector_test` cmocka unit test target and builds a minimal static support library (`audio_for_selector`) so selector logic can link without full firmware graph/runtime.

**Important symbols/configuration**
- `cmocka_test(selector_test selector_test.c)`: registers the test binary.
- `target_include_directories(... ${PROJECT_SOURCE_DIR}/src/audio)`: exposes selector/audio headers.
- `add_compile_options(-DUNIT_TEST)`: globally enables unit-test code paths (scope is directory-level, not target-local).
- `add_library(audio_for_selector STATIC ...)`: curated source subset for selector test dependency closure.
- `sof_append_relative_path_definitions(audio_for_selector)`: injects relative-path defs used in SOF build/test infra.
- `target_link_libraries(... sof_options, audio_for_selector)`: links SOF compile options and the mini audio lib.

**Dependencies**
- Pulls selector core (`selector.c`, `selector_generic.c`), buffer/stream primitives, source/sink APIs, IPC helpers, pipeline helpers, and notifier mocks.
- Depends on cmocka macros/functions from the SOF test framework.

**Integration role**
- Serves as build glue between test code and a reduced “libaudio-like” static archive, enabling fast isolated selector unit tests.

**Risks / quirks**
- `notifier_mocks.c` is listed twice in `audio_for_selector`; may cause duplicate object/input ambiguity depending on toolchain behavior.
- `add_compile_options(-DUNIT_TEST)` affects all targets in this directory subtree, which can unintentionally change unrelated test target behavior.

**Study notes**
- This file is a good map of the selector test’s true link-time dependency surface.
- If selector tests start failing after refactors, first check whether required runtime helpers moved outside this curated source list.

---

### `sources/multimedia/sof/test/cmocka/src/audio/selector/selector_test.c`

**Purpose**
- Parameterized cmocka test harness validating selector channel-routing/copy behavior across formats and channel configurations.

**Important symbols/configuration**
- Dual-path setup via `#if CONFIG_IPC_MAJOR_3` vs IPC4-style module path:
- IPC3 uses `struct comp_dev *dev`; IPC4 uses `struct processing_module *mod` + `module_data`.
- Core state/config:
- `sel_test_state`, `sel_test_parameters`, `setup()`, `teardown()`.
- `cd->config.in_channels_count`, `out_channels_count`, `sel_channel`.
- `cd->sel_func = sel_get_processing_function(...)`.
- Data generation:
- `fill_source_s16()` and `fill_source_s32()` write deterministic monotonic sample patterns.
- Verification helpers:
- `verify_*_Xch_to_1ch`, `verify_*_2ch_to_2ch`, `verify_*_4ch_to_4ch`.
- Test driver:
- `test_audio_sel()` fills source by format, executes `sel_func`, then validates output.
- `parameters[]` enumerates format/channel/frame/selection combinations.
- `main()` dynamically constructs `CMUnitTest tests[]` from `parameters`.

**Dependencies**
- SOF audio/test utilities: `create_test_sink/source`, `free_test_sink/source`, stream read/write helpers, `get_frame_bytes`.
- Selector internals via `sof/audio/selector.h` and component/module plumbing.
- Build-time feature gates:
- `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`
- `CONFIG_FORMAT_S16LE`, `CONFIG_FORMAT_S24LE`, `CONFIG_FORMAT_S32LE`

**Integration role**
- Functional regression guard for selector processing-function dispatch and channel extraction/copy semantics under IPC3 and IPC4 test scaffolding.

**Risks / gaps**
- `verify_s32le_Xch_to_1ch()` stores compared values in `uint16_t` temporaries while reading `uint32_t` samples; this can truncate and mask 32-bit mismatches.
- Verification loops often iterate by `stream->size` (buffer capacity), not explicit produced/processed byte counts; safe with current params (`buffer_size_ms=1`) but fragile if larger buffers are introduced.
- TODOs confirm missing coverage: `S24_3LE`, `S24_4LE_MSB`, `U8`.
- No explicit negative/invalid `sel_channel` boundary tests.

**Study notes**
- The parameter-table pattern makes it straightforward to add format/channel cases without duplicating test plumbing.
- For future hardening, prioritize byte-accurate verification based on processed frame counts and add boundary-condition cases (`sel_channel >= in_channels`).

