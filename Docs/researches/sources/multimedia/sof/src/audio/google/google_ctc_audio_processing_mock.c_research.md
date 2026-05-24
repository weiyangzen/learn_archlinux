# Research: sources/multimedia/sof/src/audio/google/google_ctc_audio_processing_mock.c

Source group: `group-025757-069cc9c25d92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/google/CMakeLists.txt`
- **Purpose**: Build wiring for Google audio components (Hotword, RTC AEC, CTC) across Zephyr and non-Zephyr/static-library flows.
- **Important symbols/config**: `CONFIG_COMP_GOOGLE_*`, `CONFIG_IPC_MAJOR_3/4`, `CONFIG_LLEXT`, `*_MOCK`, `ipc_suffix` (`ipc3`/`ipc4`), `THIRD_PARTY`.
- **Dependencies**: External third-party headers/libs (`google_rtc_audio_processing`, `google_ctc_audio_processing`, `libhifi3_google_hotword_dsp_api.a`) plus C/C++ runtime libs.
- **Integration role**: Selects source files, IPC-specific CTC config handler, mock vs real implementations, and optional LLEXT module subdirectories.
- **Risks**: Heavy link-time coupling to prebuilt proprietary libs; duplicated link logic in Zephyr/non-Zephyr branches can drift; IPC suffix must match available source files.

### FILE: `sources/multimedia/sof/src/audio/google/Kconfig`
- **Purpose**: Feature-gating and tunables for Google components.
- **Important symbols/config**: `COMP_GOOGLE_HOTWORD_DETECT`, `COMP_GOOGLE_RTC_AUDIO_PROCESSING` (tristate), RTC tuning knobs (sample rate, channel caps, memory buffer size, delay, headroom), `COMP_GOOGLE_CTC_AUDIO_PROCESSING`, and `*_MOCK`.
- **Dependencies**: `select COMP_BLOB`; CTC depends on `ZEPHYR_SOF_MODULE`; mock defaults link to `COMP_STUBS`.
- **Integration role**: Drives compile-time code paths, memory footprint, channel limits, and mock behavior for CI/build-only environments.
- **Risks**: Tunables are performance/latency sensitive; incorrect channel/rate settings can mismatch runtime topology expectations.

### FILE: `sources/multimedia/sof/src/audio/google/README.md`
- **Purpose**: Architectural orientation for Google-specific components and their config/build touchpoints.
- **Important symbols/config**: Documents Kconfig options, CMake linking strategy, topology TOML/CONF artifacts, and UUID/module references.
- **Dependencies**: References topology include files and third-party libs rather than implementing logic.
- **Integration role**: Navigation map across build, config, and topology layers.
- **Risks**: Documentation can lag source; UUID/pin/channel assumptions should be validated against actual topology files in use.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing.c`
- **Purpose**: Runtime CTC module adapter implementation (format conversion, buffering in chunks, process/reconfigure/reset lifecycle).
- **Important symbols/config**: `kChunkFrames=48`, `kMaxChannels=2`, `google_ctc_audio_processing_comp_data`, `ctc_*_default()` per sample format, `cd->enabled`, `cd->reconfigure`.
- **Dependencies**: SOF module adapter/data blob framework, external CTC API (`CreateWithConfig`, `Process`, `Reconfigure`, `Free`), IPC handler functions from IPC3/IPC4 companion files.
- **Integration role**: Converts PCM to float, invokes CTC engine per chunk, outputs converted PCM, supports tuning blob updates.
- **Risks**: Hard 2-channel cap; strict config size check (`CTC_BLOB_CONFIG_SIZE`) may reject variant payloads; chunked buffering can add latency and partial-output edge cases.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing.h`
- **Purpose**: Shared interface/state definitions for CTC implementation and IPC-specific config handlers.
- **Important symbols/config**: `google_ctc_audio_processing_comp_data`, `ctc_func` callback type, `google_ctc_config`, `CTC_BLOB_DATA_SIZE=4100`, `CTC_BLOB_CONFIG_SIZE`.
- **Dependencies**: SOF module/audio headers and external `google_ctc_audio_processing.h` API.
- **Integration role**: Contract between core CTC processing file and IPC3/IPC4 control files.
- **Risks**: ABI sensitivity around packed blob struct/size constants; mismatched expectations between host payload and this struct will fail reconfigure.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing.toml`
- **Purpose**: Topology/module manifest entry for CTC module instance(s).
- **Important symbols/config**: `name="CTC"`, UUID macro, `instance_count="40"`, `module_type="9"`, pin descriptors, `mod_cfg` (`IS_BYTES=4096`, scheduling/buffer fields).
- **Dependencies**: Consumed by SOF topology/module loader pipeline.
- **Integration role**: Declares runtime module identity, pins, scheduling caps, and buffering defaults.
- **Risks**: Encoded numeric pin/mod_cfg fields are opaque and error-prone; mismatch with code assumptions (channels/rates) causes runtime prepare failures.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing_ipc3.c`
- **Purpose**: IPC3 control-plane handlers for CTC blob config and enable/disable switch.
- **Important symbols/config**: `ctc_set_config()`, `ctc_get_config()`, handles `SOF_CTRL_CMD_BINARY` and `SOF_CTRL_CMD_SWITCH`, validates `CTC_BLOB_CONFIG_SIZE` and `config->size`.
- **Dependencies**: SOF IPC3 control structs and data blob helpers.
- **Integration role**: Bridges host control writes into module reconfigure flow (`cd->reconfigure = true`).
- **Risks**: Switch read path uses blob getter rather than explicit enabled-state export; strict blob-size validation limits forward compatibility.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing_ipc4.c`
- **Purpose**: IPC4 counterpart of CTC control handling.
- **Important symbols/config**: `param_id` handling (`SOF_IPC4_SWITCH_CONTROL_PARAM_ID` plus binary/default `param_id=0` path), fragment-based blob assembly (`comp_data_blob_set`).
- **Dependencies**: SOF IPC4 payload structs and blob framework.
- **Integration role**: Accepts switch and binary control payloads, validates blob size/header, schedules deferred reconfigure.
- **Risks**: `ctc_get_config()` casts to IPC3-style `sof_ipc_ctrl_data`; may reflect compatibility assumption that deserves verification in IPC4 environments.

### FILE: `sources/multimedia/sof/src/audio/google/google_ctc_audio_processing_mock.c`
- **Purpose**: Stubbed CTC engine for build/flow testing without proprietary library.
- **Important symbols/config**: Mock `Create*`, `Free`, `Process` (memcpy pass-through), `Reconfigure` returns success.
- **Dependencies**: SOF allocator (`rballoc/rfree`) and safe copy utility.
- **Integration role**: Enables compilation and basic data-path validation when `GOOGLE_CTC_AUDIO_PROCESSING_MOCK` is enabled.
- **Risks**: No real processing or config validation; tests can pass while production behavior fails.

### FILE: `sources/multimedia/sof/src/audio/google/google_hotword_detect.c`
- **Purpose**: Keyword detector component integrating Google hotword DSP with KPB and host event notification.
- **Important symbols/config**: `GOOGLE_HOTWORD_DETECT_MODEL` blob type, `comp_data` state, `ghd_setup_model`, `ghd_detect`, `notify_host`, `notify_kpb`, IPC3 `cmd` handlers.
- **Dependencies**: `hotword_dsp_api.h`, SOF component framework, data blob infra, KPB notifier/event paths, IPC message transport.
- **Integration role**: Loads model blob, enforces mono/S16/16k input constraints, runs detection in copy path, emits KD event + KPB drain request on hit.
- **Risks**: Appears to contain a probable variable-name defect in `ghd_copy` (`source` declared but `sourceb` used); strict single-format/single-rate constraints; CRC/model validation intentionally skipped for XRUN concerns.

### FILE: `sources/multimedia/sof/src/audio/google/google_rtc_audio_processing.c`
- **Purpose**: Real-time AEC module integrating Google RTC processing with dual-input (mic+reference) pipeline handling.
- **Important symbols/config**: `aec_mem_blob` sized by `CONFIG_COMP_GOOGLE_RTC_AUDIO_PROCESSING_MEMORY_BUFFER_SIZE_KB`, `NUM_FRAMES=sample_rate/100`, `CHAN_MAX`, dynamic `reconfigure`, IPC3/IPC4 config paths, `mod_process`.
- **Dependencies**: External RTC APIs (`CreateWithConfig`, `SetStreamFormats`, `AnalyzeRender`, `ProcessCapture`, `Parameters`, `Reconfigure`), SOF module adapter/source-sink APIs, IPC4 format workaround helper.
- **Integration role**: Converts PCM<->float, batches frame blocks, processes reference and capture streams, supports runtime blob tuning for algorithm parameters and channel counts.
- **Risks**: 2-channel cap by config constant; explicit comment notes potential race around immediate blob acceptance/freeing; strict sample-rate/format checks can reject topology misconfigurations; sink backpressure logs warning and may delay processing output.

### FILE: `sources/multimedia/sof/src/audio/google/google_rtc_audio_processing.toml`
- **Purpose**: Topology/module manifest entry for RTC_AEC module.
- **Important symbols/config**: `name="RTC_AEC"`, `instance_count="1"`, `domain_types="1"`, `module_type="10"`, `init_config="1"`, three pins (2 inputs + 1 output), `mod_cfg`.
- **Dependencies**: SOF topology/module loader.
- **Integration role**: Declares module identity and IO pin contract expected by runtime `prepare` logic.
- **Risks**: Pin/channel encoding must align with runtime source selection and IPC4 format workaround assumptions.

### FILE: `sources/multimedia/sof/src/audio/google/google_rtc_audio_processing_mock.c`
- **Purpose**: Mock RTC processing backend for non-proprietary builds/tests.
- **Important symbols/config**: `GoogleRtcAudioProcessingState`, `SetFormats`, `ProcessCapture_float32` (mic + stored ref mix behavior), no-op parameter/reconfigure parser defaults.
- **Dependencies**: SOF allocators and lightweight format/math headers.
- **Integration role**: Provides ABI-compatible functions consumed by main RTC module when mock mode is enabled.
- **Risks**: Behavior is synthetic (simple additive path), message parser always reports no config fields present, so runtime tuning coverage is minimal.

**Study notes**
- Cross-check IPC4 `get_config` shape for CTC (`sof_ipc_ctrl_data` cast) against framework expectations.
- Validate whether `google_hotword_detect.c` `source` vs `sourceb` is a transcription artifact or real compile/runtime defect.
- For performance tuning, inspect topology `mod_cfg`/IBS/OBS against `NUM_FRAMES` and runtime checks in RTC prepare path.

