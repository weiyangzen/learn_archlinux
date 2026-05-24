# Research: sources/multimedia/sof/test/cmocka/src/audio/eq_fir/cmocka_fir_coef_2ch.h

Source group: `group-026102-339d331cf3bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/audio/eq_fir/CMakeLists.txt`

- **Purpose:** Builds the `eq_fir_process` cmocka unit test and a reduced static support library (`audio_for_eq_fir`) containing only needed SOF audio/module sources.
- **Important symbols/configuration:**
  - `cmocka_test(eq_fir_process eq_fir_process.c)`
  - `add_compile_options(-DUNIT_TEST)` to compile in unit-test mode.
  - `audio_for_eq_fir` pulls FIR/EQ, math FIR backends, module adapter, buffer/stream, IPC helpers, object pool, notifier mocks, and pipeline helpers.
  - `target_include_directories(eq_fir_process PRIVATE ${PROJECT_SOURCE_DIR}/src/audio)`
  - Links: `audio_for_eq_fir -> sof_options`, `eq_fir_process -> audio_for_eq_fir`.
- **Dependencies:** cmocka CMake macros, SOF source tree layout, `sof_append_relative_path_definitions()`, `sof_options`.
- **Integration role:** Provides a self-contained test link-unit so `eq_fir_process` can instantiate and execute the module adapter + EQ FIR path without full firmware linkage.
- **Risks:** `add_compile_options(-DUNIT_TEST)` is directory-scoped (can affect other targets in same scope); manual source list is maintenance-heavy and may drift when EQ/module dependencies change.
- **Study notes:** This file is effectively the “minimal runtime scaffold” definition for the EQ FIR test; changes here often explain link/runtime test breakages.

---

## `sources/multimedia/sof/test/cmocka/src/audio/eq_fir/cmocka_fir_coef_2ch.h`

- **Purpose:** Embedded binary config blob (`fir_coef_2ch`) used as EQ FIR coefficient/control payload for the test.
- **Important symbols/configuration:**
  - `uint32_t fir_coef_2ch[146]`
  - Interpreted in test as `struct sof_abi_hdr *` and sent via `set_configuration()`.
- **Dependencies:** SOF IPC ABI blob layout (`magic/type/size/abi/data`) expected by module adapter/EQ FIR config path.
- **Integration role:** Supplies deterministic 2-channel FIR coefficients for runtime module configuration during setup.
- **Risks:** Declared in header as non-`const` global; if included in multiple C files it can cause multiple-definition/link issues.
- **Study notes:** Treat as generated fixture data; if expected outputs fail, this blob and `cmocka_fir_ref.h` must be updated together.

---

## `sources/multimedia/sof/test/cmocka/src/audio/eq_fir/cmocka_fir_ref.h`

- **Purpose:** Golden/reference output samples for verification of FIR processing.
- **Important symbols/configuration:**
  - `#define FIR_REF_2CH_LENGTH 9600`
  - `int32_t fir_ref_2ch[FIR_REF_2CH_LENGTH]`
  - Contains many saturated extrema (`±2147483647/2147483648`) indicating clipping behavior is part of expected result.
- **Dependencies:** Matched to the chirp input fixture and coefficient blob used by the test.
- **Integration role:** Per-sample oracle used by `verify_sink_*` for S16/S24/S32 comparisons (with format-dependent quantization and tolerance).
- **Risks:** Very large inline header data increases compile footprint; non-`const` global; any mismatch with input length/order causes index drift and cascading failures.
- **Study notes:** This is the core regression baseline; failures near boundaries often indicate format scaling/saturation changes rather than outright functional breakage.

---

## `sources/multimedia/sof/test/cmocka/src/audio/eq_fir/debug_files_plot.m`

- **Purpose:** Optional MATLAB/Octave helper to visualize debug dumps (`ref` vs `out`) for 16/24/32-bit runs.
- **Important symbols/configuration:**
  - Loads `fir_test_16.txt`, `fir_test_24.txt`, `fir_test_32.txt` from `build_ut/.../eq_fir/`.
  - Reshapes interleaved stereo vectors into `[N x 2]`.
  - For each format: subplot 1 overlays `ref` and `out`; subplot 2 plots error (`ref - out`).
- **Dependencies:** Debug files produced only when `DEBUG_FILES` is enabled in `eq_fir_process.c`; MATLAB/Octave runtime.
- **Integration role:** Post-failure diagnostics tool to inspect error shape/magnitude, not part of automated pass/fail.
- **Risks:** Hard-coded relative paths; no existence checks; assumes 2-channel data and even sample count.
- **Study notes:** Useful for spotting systemic bias, clipping regions, or transient alignment issues quickly.

---

## `sources/multimedia/sof/test/cmocka/src/audio/eq_fir/eq_fir_process.c`

- **Purpose:** Main cmocka functional test for SOF EQ FIR module processing across S16/S24/S32 formats using known chirp input and golden output.
- **Important symbols/configuration:**
  - Tolerances: `ERROR_TOLERANCE_S16=1`, `S24=2`, `S32=4`.
  - Random frame jitter thresholds: `THR_RAND_PLUS_ONE`, `THR_RAND_MINUS_ONE`; `frames_jitter()` returns `frames±1` or unchanged.
  - Setup path:
    - `setup_group()` initializes component framework and EQ FIR interface.
    - `create_eq_fir_comp_ipc()` builds module-adapter IPC component + EQ FIR UUID extension.
    - `eq_fir_send_config()` wraps `fir_coef_2ch` into IPC control blob and calls adapter `set_configuration()`.
    - `prepare_source()/prepare_sink()` allocate test buffers and set module buffer sizes.
    - `module_prepare()` called before loop.
  - Data flow:
    - `fill_source_s16/s24/s32()` writes chirp fixture into source stream with format scaling.
    - `module_process_legacy()` executes processing.
    - `verify_sink_s16/s24/s32()` compares output against `fir_ref_2ch` with quantization+tolerance.
  - Test parameters: 2 channels, 48 frames, buffer multiplier 2, same source/sink format per enabled config.
- **Dependencies:** cmocka, SOF component/module adapter APIs, EQ FIR module interfaces, test utilities (`create_test_source/sink`), chirp/reference/coefficient fixtures, compile-time format flags (`CONFIG_FORMAT_*`).
- **Integration role:** End-to-end regression for module-adapter-wrapped EQ FIR behavior under variable period chunking, including fixed-point rounding/saturation expectations.
- **Risks:**
  - Uses mutable global indices (`buffer_fill_data.idx`, `buffer_verify_data.idx`) shared across helper functions.
  - `rand()` jitter has no local seeding; reproducibility depends on process/global state.
  - No explicit bounds assertion on reference/chirp index inside verify/fill loops.
  - `SOF_IPC_FRAME_S24_3LE` case is a no-op in fill path (explicitly unsupported in this test).
- **Study notes:** This test validates not just FIR math but integration contracts: IPC config ingestion, buffer accounting (`produce/consume`), module prepare/process lifecycle, and format conversion paths.

