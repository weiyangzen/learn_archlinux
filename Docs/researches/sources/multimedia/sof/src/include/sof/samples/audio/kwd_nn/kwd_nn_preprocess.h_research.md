# Research: sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn/kwd_nn_preprocess.h

Source group: `group-025900-15f11c84c892`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn/kwd_nn_config.h`

**Purpose**
Defines fixed compile-time parameters and helper macros for keyword-detection NN input framing, preprocessing dimensions, and output interpretation thresholds.

**Important symbols / configuration**
- `KWD_NN_MS_TO_SAMPLES(samplerate, time)`: ms → samples conversion.
- `KWD_NN_SIZE_FROM_STRIDE_SIZE(stride, size, no_windows)`: reconstructs total span from overlapping windows.
- Raw audio assumptions:
  - `KWD_NN_CONFIG_SAMPLERATE = 16000`
  - `KWD_NN_CONFIG_NO_CHANNELS = 1`
  - `KWD_NN_CONFIG_WINDOW_STRIDE = 20 ms` (320 samples)
  - `KWD_NN_CONFIG_WINDOW_SIZE = 30 ms` (480 samples)
  - `KWD_NN_CONFIG_NO_WINDOWS = 49`
  - `KWD_NN_CONFIG_RAW_SIZE` derived from overlap math.
- Preprocess tensor shape assumptions:
  - Height = `NO_WINDOWS` (49)
  - Width = `43`
  - Spectrogram size = `256`
  - Avgpool width = `6`
  - Flat size = `49 * 43`
- Inference output:
  - `KWD_NN_CONFIDENCES_SIZE = 4` (YES/NO/UNKNOWN/SILENCE per comment)
  - `KWD_NN_MIN_ACCEPTABLE_CONFIDENCE = 128`

**Dependencies**
Standalone macro/header dependency; consumed by preprocess/process APIs and any caller allocating buffers.

**Integration role**
Acts as ABI-like contract between capture, preprocessing, NN inference, and post-classification logic. Buffer sizes and array signatures in other headers depend on these values.

**Risks**
- Tight coupling: changing one macro can silently break model compatibility or buffer sizing downstream.
- Integer macro math has no type safety/range checks.
- Confidence threshold is static; may be deployment-specific and require tuning.

**Study notes**
Track where these macros are consumed in `.c` files and model blobs; verify whether dimensions (`49x43`, 4 classes) match trained model metadata.

---

## `sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn/kwd_nn_preprocess.h`

**Purpose**
Declares preprocessing entry points that transform raw 16-bit PCM audio into 8-bit NN-ready features.

**Important symbols**
- `int kwd_nn_preprocess(const int16_t *input, uint8_t *output);`
- `void kwd_nn_preprocess_1s(const int16_t *raw_data, uint8_t *preprocessed_data);`

**Dependencies**
- `<stdint.h>` types.
- Implicit dependency on config-defined expected input/output lengths (not encoded in signature).

**Integration role**
Boundary between audio acquisition and inference: callers pass PCM input buffer and receive quantized feature buffer for `kwd_nn_process_data`.

**Risks**
- Pointer+size-less API: correctness relies on callers providing correctly sized buffers per config.
- Two similarly named functions suggest different scopes/flows; misuse risk without docs/implementation context.
- Return semantics only present on one function (`int`), error contract unknown from header alone.

**Study notes**
Inspect implementation to determine:
- exact expected sample count,
- normalization/FFT/spectrogram steps,
- quantization scheme,
- meaning of `int` return code and when to use `_1s` variant.

---

## `sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn/kwd_nn_process.h`

**Purpose**
Declares NN inference processing API that converts preprocessed feature vector into class confidence outputs.

**Important symbols**
- `kwd_nn_process_data(uint8_t preprocessed_data[KWD_NN_CONFIG_PREPROCESSED_SIZE], uint8_t confidences[KWD_NN_CONFIDENCES_SIZE]);`
- Uses `kwd_nn_config.h` constants for compile-time array extents.

**Dependencies**
- Direct include of `kwd_nn_config.h`.
- Implicit dependency on underlying model/inference runtime implementation.

**Integration role**
Core inference stage in pipeline: consumes preprocess output and produces 4-class confidence vector for decision logic (with thresholding likely done elsewhere).

**Risks**
- Fixed-size/class-count contract can drift from model artifacts if retrained/replaced.
- `uint8_t` confidences imply quantized scores; interpretation/calibration details are external.
- No status return; failures (if any) may be non-obvious unless implementation guarantees infallible behavior.

**Study notes**
Follow implementation to identify:
- mapping order of the 4 confidence indices,
- whether output is logits/probabilities/quantized scores,
- where `KWD_NN_MIN_ACCEPTABLE_CONFIDENCE` is applied in decision flow.

