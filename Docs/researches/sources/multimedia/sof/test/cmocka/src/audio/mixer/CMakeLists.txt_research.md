# Research: sources/multimedia/sof/test/cmocka/src/audio/mixer/CMakeLists.txt

Source group: `group-026104-34613fa1a531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/test/cmocka/src/audio/mixer/CMakeLists.txt`
- **Purpose:** Defines the `mixer` cmocka unit-test target and compiles it with mixer, module-adapter, IPC, buffer, pipeline, and math sources.
- **Important symbols/configuration:**
  - `cmocka_test(mixer ...)` assembles test binary from `mixer_test.c`, `module_adapter_test.c`, and many production `.c` files.
  - `target_include_directories(mixer PRIVATE ${PROJECT_SOURCE_DIR}/src/audio)` adds audio headers.
  - `target_link_libraries(mixer PRIVATE -lm)` links math library for `sin`/`M_PI` usage in tests.
- **Dependencies:** cmocka build macros, SOF source tree (`src/audio`, `src/ipc`, `src/lib`, `src/module`, `src/math`), libc math.
- **Integration role:** Pulls real implementation code into the test binary (not only mocks), enabling near-integration-level unit coverage for mixer behavior.
- **Risks:** Broad source inclusion increases coupling and can make failures harder to localize; test breakage may come from unrelated subsystem changes.
- **Study notes:** Good entry point for understanding test surface area; enumerate listed `.c` files to map which runtime paths mixer tests actually exercise.

### `sources/multimedia/sof/test/cmocka/src/audio/mixer/comp_mock.c`
- **Purpose:** Implements a minimal mock component driver used by mixer/module-adapter tests.
- **Important symbols/configuration:**
  - `mock_comp_new()` uses `comp_alloc(drv, sizeof(*dev))`.
  - Ops handlers (`params`, `cmd`, `copy`, `reset`, `prepare`) all return `0` (success no-op).
  - `comp_mock` driver uses `.type = SOF_COMP_MOCK`.
  - `sys_comp_mock_init()` registers via `mock_comp_register(&comp_mock_info)`.
- **Dependencies:** SOF component framework (`comp_dev`, `comp_driver`, alloc/register path), standard allocator (`free`).
- **Integration role:** Supplies a controllable component type to satisfy framework expectations during tests without real DSP behavior.
- **Risks:** No-op success can mask missing validation/error-path bugs; `mock_comp_free()` calls `free(dev)` directly while allocation goes through `comp_alloc`, so allocator-contract assumptions matter.
- **Study notes:** Compare with real component drivers to identify which lifecycle hooks are intentionally bypassed in tests.

### `sources/multimedia/sof/test/cmocka/src/audio/mixer/comp_mock.h`
- **Purpose:** Declares mock component interface used by test code.
- **Important symbols/configuration:**
  - `#define SOF_COMP_MOCK ((uint32_t)-1)` reserves a sentinel-like mock component type.
  - Declares `sys_comp_mock_init()` and `mock_comp_register(struct comp_driver_info *info)`.
- **Dependencies:** `sof/audio/component.h` for `comp_driver_info`.
- **Integration role:** Shared contract between mock implementation and test harness registration flow.
- **Risks:** Using `((uint32_t)-1)` could collide if framework later uses the same value for a real type or invalid-type sentinel.
- **Study notes:** Track where `SOF_COMP_MOCK` is consumed to confirm it stays test-only and isolated from production type dispatch.

### `sources/multimedia/sof/test/cmocka/src/audio/mixer/mixer_test.c`
- **Purpose:** Parameterized cmocka test validating mixer sample summation/saturation across multiple source-count and channel-count combinations.
- **Important symbols/configuration:**
  - `mix_test_case` + `TEST_CASE(...)` generate named scenarios (1–8 sources, 2/4/8 channels).
  - `test_setup()` creates module-adapter test environment and installs `struct mixer_data` with `mix_func = mixer_get_processing_function(...)`.
  - `test_audio_mixer_copy()`:
    - Fills each source buffer with synthesized sine-based `uint32_t` samples.
    - Marks data produced via `audio_stream_produce(...)`.
    - Calls `md->mix_func(...)` with source stream array and frame count.
    - Verifies sink equals per-sample sum across sources with `sat_int32(sum)`.
  - `main()` dynamically builds `CMUnitTest` array and runs TAP output.
- **Dependencies:** cmocka, SOF stream/component/module-adapter/mixer APIs, math library (`sin`, `M_PI`), helper from included test infra (`module_adapter_test_setup/free`, `sat_int32` availability from linked sources).
- **Integration role:** Core correctness check for mixer processing callback selection + execution in a module-adapter-style environment.
- **Risks:**
  - Uses generated patterns and direct sample summation only; does not cover timing/xrun/error paths.
  - Assumes `sat_int32` behavior and integer format path; other formats or architecture-specific mixer paths may need separate coverage.
  - `MIX_TEST_SAMPLES` is defined but unused (possible stale test artifact).
- **Study notes:** Extend with negative/edge tests (empty source, frame mismatch, non-S32 formats, saturation boundary vectors) to harden confidence beyond happy-path mixing.

