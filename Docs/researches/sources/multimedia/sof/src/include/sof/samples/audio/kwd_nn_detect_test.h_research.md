# Research: sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn_detect_test.h

Source group: `group-025899-1a0a1b138e63`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/include/sof/samples/audio/detect_test.h`

- **Purpose**: Public interface/config header for a sample/test audio detection component (“detect_test”), defining IPC blob IDs, runtime config layout, and helper accessors around component-private detection state.
- **Important symbols/configuration**:
  - `SOF_DETECT_TEST_CONFIG` / `SOF_DETECT_TEST_MODEL`: blob type selectors.
  - `struct sof_detect_test_config` (`__packed`): includes synthetic load knobs (`load_mips`, `load_memory_size`), activation timing (`preamble_time`), activation shaping (`activation_shift`, `activation_threshold`), sample format hint (`sample_width`, ignored on IPC4), and drain behavior (`drain_req`).
  - `SOF_DETECT_TEST_MAX_CFG_SIZE`: sanity-check bound for blob size validation.
  - State APIs: `test_keyword_get/set_detected`, `test_keyword_get/set_drain_req`, `detect_test_notify`.
  - Conditional keyphrase sample buffer APIs under `#if CONFIG_KWD_NN_SAMPLE_KEYPHRASE`.
- **Dependencies**:
  - `<stdint.h>` for fixed-width types.
  - `struct comp_dev` is referenced but not declared here; requires component framework headers in users of this API.
  - Compile-time feature gate: `CONFIG_KWD_NN_SAMPLE_KEYPHRASE`.
- **Integration role**:
  - Acts as the ABI contract between IPC blob parsing and runtime detect-test behavior.
  - Provides lightweight accessor layer for internal keyword-test state that other detect-test source files can use consistently.
- **Risks / gotchas**:
  - `__packed` + mixed 16/32-bit fields means strict binary layout expectations; host/firmware struct mismatch would break config parsing.
  - `sample_width` semantics differ for IPC4 (“ignored”), so shared configs across IPC generations may behave differently.
  - Conditional APIs can cause build/link issues if callers don’t match `CONFIG_KWD_NN_SAMPLE_KEYPHRASE`.
- **Study notes**:
  - Next files to inspect: implementation of these `test_keyword_*` functions and where `detect_test_notify` is called to understand detection event propagation.
  - Confirm how `drain_req` is consumed in pipeline draining logic and whether units are always bytes end-to-end.

---

### FILE: `sources/multimedia/sof/src/include/sof/samples/audio/kwd_nn_detect_test.h`

- **Purpose**: Interface for NN-based keyword-detection test path, exposing post-processing and frame-based detection entrypoint plus fixed constants for buffer sizing and class labels.
- **Important symbols/configuration**:
  - Class IDs: `KWD_NN_SILENCE`, `KWD_NN_UNKNOWN`, `KWD_NN_YES_KEYWORD`, `KWD_NN_NO_KEYWORD`.
  - Window/buffer constants:
    - `KWD_NN_KEY_LEN` = `990 * 16 * 1` (comment indicates ~990 ms at 16 kHz).
    - `KWD_NN_NUM_OF_CHANNELS` = `1`.
    - `KWD_NN_IN_BUFF_SIZE` = about 2 seconds of mono samples.
  - APIs:
    - `kwd_nn_postprocess(uint8_t confidences[KWD_NN_CONFIDENCES_SIZE])`
    - `kwd_nn_detect_test(struct comp_dev *dev, const struct audio_stream *source, uint32_t frames)`
- **Dependencies**:
  - `"kwd_nn/kwd_nn_config.h"` (for `KWD_NN_CONFIDENCES_SIZE` and NN config definitions).
  - `<sof/audio/component.h>` and likely stream definitions transitively.
- **Integration role**:
  - Bridges generic audio component runtime (`comp_dev`, `audio_stream`) to NN KWD inference/post-processing logic in the sample detect pipeline.
  - Constants define expected input buffering contract for the detector.
- **Risks / gotchas**:
  - Hardcoded timing/sample-rate assumptions (16 kHz, mono) may fail or degrade if stream format differs unless conversion/upstream constraints exist.
  - `uint8_t` confidences imply quantized outputs; thresholding behavior depends on implementation not visible here.
  - Buffer sizing comments and macros should be validated against actual frame format (bytes vs samples) in implementation.
- **Study notes**:
  - Inspect implementation for how `frames` are accumulated vs `KWD_NN_KEY_LEN`.
  - Verify mapping between model output indices and the four class constants.

---

### FILE: `sources/multimedia/sof/src/include/sof/samples/audio/smart_amp_test.h`

- **Purpose**: Configuration/interface definitions for a smart amplifier test component, including channel mapping model, model blob container, and IPC4-specific pin/config controls.
- **Important symbols/configuration**:
  - Blob IDs: `SOF_SMART_AMP_CONFIG`, `SOF_SMART_AMP_MODEL`.
  - `SMART_AMP_MAX_STREAM_CHAN` = 8.
  - `struct smart_amp_model_data`: model payload tracking (`data_size`, pointer, `crc`, `data_pos`).
  - `struct sof_smart_amp_config`:
    - `feedback_channels`
    - `source_ch_map[PLATFORM_MAX_CHANNELS]`
    - `feedback_ch_map[PLATFORM_MAX_CHANNELS]`
    - Channel maps use `-1` sentinel to indicate “no source channel”.
  - IPC4-only:
    - `SOF_SMART_AMP_FEEDBACK_QUEUE_ID`
    - Pin counts (`SMART_AMP_NUM_IN_PINS`, `SMART_AMP_NUM_OUT_PINS`)
    - `struct sof_smart_amp_ipc4_config` with input/output pin formats
    - `enum smart_amp_config_params` (`SET_MODEL`, `SET_CONFIG`, `GET_CONFIG`)
- **Dependencies**:
  - `<sof/audio/component.h>`, `<sof/audio/data_blob.h>`.
  - IPC4 path depends on `<ipc4/base-config.h>` and `CONFIG_IPC_MAJOR_4`.
  - Uses `PLATFORM_MAX_CHANNELS` from platform-level headers.
- **Integration role**:
  - Defines the control-plane contract for mapping playback + feedback streams into smart-amp processing channels.
  - Supports dual-IPC generation behavior with explicit IPC4 pin-format/config parameter interfaces.
- **Risks / gotchas**:
  - Channel-map misconfiguration (out-of-range indices, inconsistent stream channel counts) can silently route wrong signals.
  - `smart_amp_model_data.data` is a raw pointer; lifecycle/ownership must be handled carefully in implementation.
  - IPC3/IPC4 divergence increases maintenance risk; config tools must send the right structure per IPC major.
- **Study notes**:
  - Review parser/validator code for `source_ch_map`/`feedback_ch_map` bounds checking.
  - Confirm how `crc` and `data_pos` are used during model download/update and recovery paths.


