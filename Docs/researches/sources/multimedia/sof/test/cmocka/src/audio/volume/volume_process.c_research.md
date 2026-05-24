# Research: sources/multimedia/sof/test/cmocka/src/audio/volume/volume_process.c

Source group: `group-026109-077bcf4eff49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/audio/volume/CMakeLists.txt`

- **Purpose:** Defines the `volume_process` cmocka unit test target and builds a minimized static support library (`audio_for_volume`) containing the volume module plus enough SOF audio/module/pipeline/IPC infrastructure to link and execute processing paths in isolation.
- **Important symbols/config:**
  - `cmocka_test(volume_process ...)` registers test executable from `volume_process.c` + shared `module_adapter_test.c`.
  - `target_include_directories(... ${PROJECT_SOURCE_DIR}/src/audio)` exposes in-tree audio headers.
  - `add_compile_options(-DUNIT_TEST)` enables unit-test-specific compile paths.
  - `add_library(audio_for_volume STATIC ...)` enumerates concrete volume backends (`generic`, `hifi3`, `hifi4`, peakvol variants), module adapter files, buffers/stream helpers, IPC helpers, pipeline pieces, and math/object-pool utilities.
  - `sof_append_relative_path_definitions(audio_for_volume)` likely injects path-related preprocessor definitions used by SOF build/test infra.
  - Link chain: `audio_for_volume -> sof_options`, then `volume_process -> audio_for_volume`.
- **Dependencies:** cmocka macros/functions from project CMake modules; many internal SOF source units pulled directly by absolute `${PROJECT_SOURCE_DIR}` paths.
- **Integration role:** Acts as the test harness build boundary for volume processing tests, ensuring processing function selection and runtime plumbing can execute without the full firmware image.
- **Risks:**
  - `add_compile_options(-DUNIT_TEST)` is directory-scoped and can unintentionally affect sibling targets in this CMake subtree.
  - Large manually curated source list is fragile; missing/extra files can silently change coverage or link behavior.
- **Study notes:** This file reveals what the test authors considered the minimum viable runtime stack for volume; useful map for dependency-pruning or future test modularization.

## `sources/multimedia/sof/test/cmocka/src/audio/volume/volume_process.c`

- **Purpose:** Parameterized cmocka test for volume processing across sample formats and gain levels (`VOL_MAX`, `VOL_ZERO_DB`, `VOL_MINUS_80DB`), validating scaling/saturation behavior against reference math.
- **Important symbols/config:**
  - `struct vol_test_parameters` combines gain value with generic module test parameters.
  - `setup()/teardown()` allocate `processing_module_test_data`, install `struct vol_data` as module private state, allocate aligned-ish volume storage, resolve `cd->scale_vol` via `vol_get_processing_function(...)`, and initialize per-channel volume.
  - Format-gated generators/verifiers under `CONFIG_FORMAT_S16LE/S24LE/S32LE`:
    - `fill_source_s16/s24/s32` create alternating-sign near-extreme patterns.
    - `verify_s16_to_s16`, `verify_s24_to_s24_s32`, `verify_s32_to_s24_s32` compute expected output with double-precision reference, clamping, and tolerance `|delta| <= 1`.
  - `test_audio_vol()` dispatches fill by sink format, runs `cd->scale_vol(...)`, then calls bound verifier.
  - `test_parameters[]` encodes format pairs and verifier function pointers.
  - `main()` expands Cartesian product of `test_parameters` × `volume_values`, builds dynamic `CMUnitTest` array, runs TAP output.
- **Dependencies:**
  - cmocka (`CMUnitTest`, `cmocka_run_group_tests`).
  - SOF component/module APIs (`processing_module`, `comp_buffer`, stream format/channel helpers).
  - Shared test harness (`module_adapter_test_setup/free`, alloc wrappers from `util.h`).
  - Volume internals (`struct vol_data`, `vol_get_processing_function`, `VOL_*` constants).
- **Integration role:** Verifies end-to-end module-adapter invocation of selected volume kernel rather than only pure math helpers; helps catch regressions in function selection, buffer wiring, and format-specific scaling paths.
- **Risks:**
  - Indexing in parameter expansion uses `i * ARRAY_SIZE(test_parameters) + j`; logically this should be stride by `ARRAY_SIZE(volume_values)`. It is currently safe only because both arrays are length 3.
  - Floating-point reference (`double` + `+0.5`) may not perfectly match fixed-point rounding edge cases across architectures; tolerance hides small mismatches.
  - TODOs indicate untested formats (`3LE`, `4LE_MSB`, `U8`), so coverage is incomplete.
  - `SOF_IPC_FRAME_FLOAT` is fed by `fill_source_s32`, implying bit-pattern reuse rather than true float-domain validation.
- **Study notes:** Good entry point for understanding SOF volume test strategy: combine runtime-selected DSP kernel with synthetic boundary-heavy waveforms and per-format oracle checks; next deep read should be `src/audio/volume/volume*.c` and `module_adapter` data flow.

