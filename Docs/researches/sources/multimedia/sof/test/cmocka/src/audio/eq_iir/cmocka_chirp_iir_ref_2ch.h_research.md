# Research: sources/multimedia/sof/test/cmocka/src/audio/eq_iir/cmocka_chirp_iir_ref_2ch.h

Source group: `group-026103-ce3d294dceb6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/test/cmocka/src/audio/eq_iir/CMakeLists.txt`

**Purpose**
Builds the `eq_iir_process` cmocka test and a reduced static audio library (`audio_for_eq_iir`) containing just enough SOF sources to run EQ IIR processing in unit tests.

**Important symbols/config**
- `cmocka_test(eq_iir_process eq_iir_process.c)`
- `add_compile_options(-DUNIT_TEST)` enables unit-test code paths.
- `add_library(audio_for_eq_iir STATIC ...)` pulls EQ/IIR math, module adapter, buffer/stream, IPC helpers, pipeline pieces, and notifier mocks.
- `sof_append_relative_path_definitions(audio_for_eq_iir)` applies SOF path defs.
- Linking:
  - `audio_for_eq_iir` -> `sof_options`
  - `eq_iir_process` -> `audio_for_eq_iir`

**Dependencies**
- cmocka test macros/tooling.
- SOF core/component/audio/math/module/IPC/pipeline source files.

**Integration role**
Acts as the test harness build glue for repository-side EQ IIR regression coverage without linking full firmware.

**Risks**
- `add_compile_options(-DUNIT_TEST)` is directory-scoped and can affect other targets in this subtree.
- Very broad source list can drift from real production linkage and mask/introduce test-only behavior.

**Study notes**
- If test link issues appear, inspect this file first; the “small version of libaudio” is intentional and may omit transitive behavior.


## `sources/multimedia/sof/test/cmocka/src/audio/eq_iir/cmocka_chirp_iir_ref_2ch.h`

**Purpose**
Provides golden reference output for a 2-channel chirp passed through EQ IIR.

**Important symbols/config**
- `#define CHIRP_IIR_REF_2CH_LENGTH 9600`
- `int32_t chirp_iir_ref_2ch[CHIRP_IIR_REF_2CH_LENGTH] = {...}`

**Dependencies**
- Consumed by `eq_iir_process.c` verification paths (`verify_sink_s16/s24/s32`).

**Integration role**
Defines expected sample-by-sample outputs used for strict regression checking (with format-specific tolerances).

**Risks**
- Header defines a non-`static` global array: multiple inclusions across translation units would cause duplicate symbol errors.
- Large embedded dataset increases compile time/object size.
- Many values saturate at `INT32_MAX/INT32_MIN`; tolerance policy must account for clipping behavior.

**Study notes**
- Treat as generated test vector data; do not hand-edit unless regenerating vectors and matching coefficient blob/reference pipeline.


## `sources/multimedia/sof/test/cmocka/src/audio/eq_iir/cmocka_iir_coef_2ch.h`

**Purpose**
Contains binary EQ IIR configuration blob used to program the module under test.

**Important symbols/config**
- `uint32_t iir_coef_2ch[51] = {...}`
- In `eq_iir_process.c`, this is cast to `struct sof_abi_hdr *` and sent via `set_configuration()`.

**Dependencies**
- SOF ABI header layout expectations (`magic/type/size/abi + payload`).
- Module adapter configuration path (`SOF_CTRL_CMD_BINARY`).

**Integration role**
Supplies deterministic filter coefficients/settings so processing output can be compared to the reference vector.

**Risks**
- Non-`static` global in a header has duplicate-definition risk if included elsewhere.
- Hard-cast to ABI struct means endian/layout/size assumptions are critical; malformed blob would break config or misconfigure filter silently.

**Study notes**
- This is effectively serialized control IPC content; any update must stay synchronized with reference output vector and ABI expectations.


## `sources/multimedia/sof/test/cmocka/src/audio/eq_iir/eq_iir_process.c`

**Purpose**
End-to-end cmocka test for EQ IIR audio processing across sample formats, validating output against a golden chirp reference.

**Important symbols/config**
- Error tolerances:
  - `ERROR_TOLERANCE_S16 = 2`
  - `ERROR_TOLERANCE_S24 = 128`
  - `ERROR_TOLERANCE_S32 = 32768`
- Random frame jitter:
  - `frames_jitter()` with `THR_RAND_PLUS_ONE/MINUS_ONE` to test slight period variance.
- Setup path:
  - `setup_group()` registers SOF component/module interface.
  - `create_eq_iir_comp_ipc()` creates module-adapter IPC descriptor with EQ IIR UUID.
  - `eq_iir_send_config()` pushes `iir_coef_2ch` blob via adapter `set_configuration`.
  - `prepare_source()/prepare_sink()` create test buffers and set `mpd.in_buff_size/out_buff_size`.
- Processing loop:
  - `fill_source_s16/s24/s32()` write chirp samples in selected format.
  - `module_process_legacy()` executes module.
  - `verify_sink_s16/s24/s32()` compare against `chirp_iir_ref_2ch` with tolerance.
- Test matrix (`parameters[]`):
  - same-format: s16->s16, s24->s24, s32->s32
  - conversion: s32->s16, s32->s24 (when enabled by format config macros).

**Dependencies**
- cmocka (`assert_*`, group tests).
- SOF component/module/audio stream/buffer APIs.
- Test helpers from `../../util.h`.
- Data headers: input chirp, reference chirp, IIR coefficients.

**Integration role**
Validates integration of EQ IIR module adapter path, runtime config loading, frame-by-frame processing, and output formatting/conversion behavior.

**Risks**
- Global mutable indices (`buffer_fill_data`, `buffer_verify_data`) are shared state; not thread-safe for parallel test execution.
- `rand()` is unseeded here; jitter pattern may depend on libc defaults.
- Header-defined globals (coef/reference arrays) can create ODR/link issues if reused elsewhere.
- Tolerances are intentionally loose for fixed-point vs float reference; can hide subtle regressions.
- Assumes produced output size/sample alignment (`>>1`/`>>2`) stays consistent with stream format.

**Study notes**
- Core verification target is behavioral regression, not bit-exact DSP equivalence.
- If failures occur, inspect:
  - blob parsing/configure path (`eq_iir_send_config`)
  - format conversion branches
  - saturation and Q-format shifts in fill/verify functions.

