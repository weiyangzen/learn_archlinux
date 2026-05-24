# Research: sources/multimedia/sof/test/cmocka/src/audio/pcm_converter/CMakeLists.txt

Source group: `group-026106-52d30aadd34b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/sof/test/cmocka/src/audio/pcm_converter/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/audio/pcm_converter/CMakeLists.txt)
- **Purpose:** Defines the `pcm_float_generic` cmocka test target for PCM float conversion coverage in the SOF test tree.
- **Important symbols/configuration:**
  - Build gate: `if(CONFIG_FORMAT_FLOAT)` (test only exists when float format support is enabled).
  - Test target: `cmocka_test(pcm_float_generic ...)`.
  - Compile define: `PCM_CONVERTER_GENERIC` (forces generic converter path for this test binary).
  - Includes/linking: adds `${PROJECT_SOURCE_DIR}/src/include`; links `sof_options`.
- **Dependencies:** Pulls converter code plus substantial runtime scaffolding (buffers, stream/component/pipeline helpers, IPC helpers, source/sink APIs, notifier mocks). This is closer to an integration-style unit test setup than a tiny isolated unit.
- **Integration role:** Wires `pcm_float.c` into a runnable executable with enough SOF infrastructure to call `pcm_get_conversion_function()` and execute stream conversions realistically.
- **Risks/constraints:**
  - No build when `CONFIG_FORMAT_FLOAT` is off, so float regressions can hide in non-float configs.
  - `PCM_CONVERTER_GENERIC` validates generic implementation only; optimized/platform-specific converter variants are not covered by this target.
  - Large dependency surface can make failures harder to localize (converter bug vs scaffold behavior).
- **Study notes:** If researching conversion dispatch, pair this with `pcm_converter.c`/`pcm_converter_generic.c` to map how function selection and specialization interact with this test harness.

### FILE: [sources/multimedia/sof/test/cmocka/src/audio/pcm_converter/pcm_float.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/test/cmocka/src/audio/pcm_converter/pcm_float.c)
- **Purpose:** Cmocka test suite validating integer↔float PCM conversions for S16, S24(4LE), and S32 paths, including edge/saturation behavior.
- **Important symbols/configuration:**
  - Precision tolerance: `EPSILON 0.01f` for float assertions.
  - Test vectors: `PCM_TEST_INT_NUMBERS`, `PCM_TEST_FLOAT_NUMBERS`.
  - Range helpers: `INT24_MAX`, `INT24_MIN`, scale ratios `ratio16/24/32`.
  - Shared executor: `_test_pcm_convert(...)` allocates test source/sink buffers, dispatches `pcm_get_conversion_function()`, runs conversion, and validates no buffer overrun via sentinel byte (`0xAB`).
  - Data prep helpers: `mask_array()` (24-bit masking), `scale_array()` (normalization).
  - Conditional compilation blocks:
    - `CONFIG_FORMAT_FLOAT && CONFIG_FORMAT_S16LE`
    - `CONFIG_FORMAT_FLOAT && CONFIG_FORMAT_S24LE`
    - `CONFIG_FORMAT_FLOAT && CONFIG_FORMAT_S32LE`
  - Extra stress tests for S32 output: `test_pcm_convert_f_to_s32_big_neg` and `..._big_pos` (overflow, infinities, mantissa-trim edge cases).
- **Dependencies:** Uses SOF audio/buffer/format/converter APIs, cmocka, and test utilities (`create_test_source/sink`, `free_test_*`, `DUMMY_CHMAP` from `../../util.h`).
- **Integration role:** Serves as the functional verification endpoint for converter function mapping and execution, ensuring expected scaling, sign handling, clipping/saturation, and bounds safety in stream writes.
- **Risks/constraints:**
  - `EPSILON` and float-based assertions can hide small regressions depending on rounding mode.
  - Expected values encode known mantissa-trimming behavior for large 32-bit values; changes in conversion precision policy may break tests even if intentional.
  - Assertions depend on exact integer outputs for many cases; architecture/compiler differences in float-to-int edge handling could be sensitive.
  - Duplicate include of `<ipc/stream.h>` appears redundant (low risk, but noise).
- **Study notes:**
  - `pcm_float_print_values()` is explicitly intended as a debugging aid for converter internals.
  - Sentinel-byte check in `_test_pcm_convert()` is a useful pattern for detecting off-by-one write bugs.
  - Main test registration is config-driven, so effective coverage depends on active `CONFIG_FORMAT_*` combinations at build time.

