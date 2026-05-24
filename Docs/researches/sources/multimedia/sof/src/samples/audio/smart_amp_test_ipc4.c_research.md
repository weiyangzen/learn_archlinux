# Research: sources/multimedia/sof/src/samples/audio/smart_amp_test_ipc4.c

Source group: `group-026087-39f900a28b9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/samples/audio/CMakeLists.txt`
- **Purpose**: Build-time wiring for audio sample components (smart amp, keyphrase detector, NN keyphrase detector).
- **Important config/symbols**: `CONFIG_IPC_MAJOR_3/4` selects `ipc_suffix`; `CONFIG_SAMPLE_SMART_AMP` supports `y` and modular `"m"`; `CONFIG_SAMPLE_KEYPHRASE`; `CONFIG_KWD_NN_SAMPLE_KEYPHRASE`.
- **Dependencies**: SOF CMake helpers (`add_local_sources`, `add_subdirectory`, app dependency graph).
- **Integration role**: Chooses which sample sources are compiled into firmware image and whether smart amp is linked as LLEXT module.
- **Risks**: If neither IPC3 nor IPC4 is set, `smart_amp_test_${ipc_suffix}.c` becomes undefined; modular path depends on `CONFIG_LLEXT` being defined correctly.
- **Study notes**: Verify Kconfig/CMake consistency for tristate semantics (`m` path vs built-in path).

### `sources/multimedia/sof/src/samples/audio/Kconfig`
- **Purpose**: User-selectable feature flags for sample audio components.
- **Important config/symbols**: `SAMPLE_SMART_AMP` (`tristate`, default modular when `LIBRARY_DEFAULT_MODULAR`), `SAMPLE_KEYPHRASE` (platform-gated), `KWD_NN_SAMPLE_KEYPHRASE` (IMX-only, disabled by default).
- **Dependencies**: Platform symbols (`CAVS`, `IMX`, `ACE`) and build system tristate handling.
- **Integration role**: Drives source inclusion and behavior branching across IPC/sample implementations.
- **Risks**: `KWD_NN_SAMPLE_KEYPHRASE` can coexist with generic keyphrase config; behavior then depends on compile-time `#if` in detector code.
- **Study notes**: Confirm intended mutual exclusivity (or explicit coexistence) between default keyphrase and NN keyphrase paths.

### `sources/multimedia/sof/src/samples/audio/detect_test.c`
- **Purpose**: Keyword-detect sample component; supports simple threshold detector and optional NN-backed detector hook.
- **Important symbols/configuration**:
  - `struct comp_data`: runtime state, config, model blob handler, detection state, notification message, optional NN input buffer.
  - Default detector constants: `ACTIVATION_DEFAULT_SHIFT`, default thresholds per sample width.
  - IPC split:
    - IPC4: `set/get_large_config`, base module cfg, IPC4 voice notification.
    - IPC3: `cmd` path with `SOF_CTRL_CMD_BINARY`.
  - Notification split: `CONFIG_AMS` (AMS producer) vs notifier/KPB event.
- **Dependencies**: SOF component framework, IPC message APIs, data blob APIs, audio stream helpers, AMS/notifier, optional `kwd_nn_detect_test`.
- **Integration role**: Capture-direction component (`SOF_COMP_KEYWORD_DETECT`) in pipeline; consumes source audio, emits KD event + KPB drain request on trigger.
- **Risks**:
  - Single-channel assumption enforced at params time.
  - Format support limited to enabled `S16/S24/S32` compile flags.
  - IPC3 config updates rejected while not `COMP_STATE_READY` (`-EBUSY`), so runtime retune depends on resume behavior.
  - `prepare()` comment indicates possible dead condition for IPC4 format-change check.
- **Study notes**: Trace `detect_test_notify()` end-to-end (host notif + KPB/AMS) and verify drain behavior when `drain_req == 0` (fallback to config default).

### `sources/multimedia/sof/src/samples/audio/detect_test.toml`
- **Purpose**: Module manifest entry for `KDTEST` in topology/module description.
- **Important config/symbols**: module name/UUID, one instance, capture-like pin layout (`pin` array), scheduler caps, `mod_cfg` timing/buffer parameters.
- **Dependencies**: UUID registry (`UUIDREG_STR_KEYWORD`), manifest generation tooling (`__COUNTER__`).
- **Integration role**: Declares how firmware loader/topology instantiates keyword detector module.
- **Risks**: Hex-encoded pin/mod_cfg values are opaque; misalignment with runtime expectations (channel/sample/container) can break params negotiation.
- **Study notes**: Cross-check `pin`/`mod_cfg` against `test_keyword_set_params()` expectations for valid bit depth/channels/rate.

### `sources/multimedia/sof/src/samples/audio/kwd_nn_detect_test.c`
- **Purpose**: NN-based keyword detection routine used by `detect_test` when `CONFIG_KWD_NN_SAMPLE_KEYPHRASE` is enabled.
- **Important symbols/configuration**:
  - Static aligned buffers: `preprocessed_data`, `confidences`.
  - Sliding-window logic: accumulate 1s audio (`KWD_NN_KEY_LEN`), infer, then shift by 0.5s on non-detect.
  - Detection thresholding via `KWD_NN_MIN_ACCEPTABLE_CONFIDENCE`.
- **Dependencies**: `kwd_nn_preprocess_1s`, `kwd_nn_process_data`, accessor helpers exported by `detect_test.c`.
- **Integration role**: Plug-in detection backend invoked through function pointer `cd->detect_func`.
- **Risks**:
  - Non-16-bit path stores `int32_t` sample into `int16_t` buffer (possible truncation).
  - Buffer-shift is O(n) per non-detect window; can be CPU-heavy.
  - Uses shared static scratch buffers; concurrency assumptions rely on component execution model.
- **Study notes**: Validate model input scaling for 24/32-bit formats and confirm confidence index mapping (`SILENCE/UNKNOWN/YES/NO`) matches model output order.

### `sources/multimedia/sof/src/samples/audio/smart_amp_test.toml`
- **Purpose**: Manifest entry for smart amp test module (`SMATEST`), including platform-specific `mod_cfg`.
- **Important config/symbols**: `LOAD_TYPE` macro override, `module_type = 0xD`, three pins (source, feedback, sink), per-platform `mod_cfg` (`METEORLAKE` vs `LUNARLAKE/ACE`).
- **Dependencies**: Platform Kconfig symbols and UUID registry (`UUIDREG_STR_SMART_AMP_TEST`).
- **Integration role**: Declares module instance and runtime scheduling/buffer settings for smart amp sample pipeline.
- **Risks**: No default `mod_cfg` fallback if platform macros do not match; build/runtime behavior may be undefined for other SoCs.
- **Study notes**: Compare configured channel/container fields with runtime channel-map behavior in smart amp processing code.

### `sources/multimedia/sof/src/samples/audio/smart_amp_test_ipc3.c`
- **Purpose**: IPC3 component implementation of smart amp sample (`SOF_COMP_SMART_AMP`), mostly channel-mapped passthrough with optional feedback input.
- **Important symbols/configuration**:
  - `struct smart_amp_data`: config/model blob/buffer pointers/process fn/in-out channel counts.
  - Control plane: binary config/model via `COMP_CMD_SET_DATA`/`GET_DATA`.
  - Data plane: `smart_amp_process_s16/s32` uses channel maps from config.
- **Dependencies**: SOF comp framework, IPC control structs, blob handler, audio stream/buffer APIs.
- **Integration role**: Runs as standard IPC3 component; reads source (and optional demux feedback), writes mapped channels to sink.
- **Risks**:
  - Feedback and source writes share sink; overlap behavior depends entirely on channel-map correctness.
  - `prepare()` source classification relies on producer type check (`SOF_COMP_DEMUX`) heuristic.
  - No substantive DSP logic; this is a test/mapping component, easy to misuse as production smart amp.
- **Study notes**: Audit expected `source_ch_map`/`feedback_ch_map` contracts in `sof_smart_amp_config` and test with overlapping maps.

### `sources/multimedia/sof/src/samples/audio/smart_amp_test_ipc4.c`
- **Purpose**: IPC4 module-adapter variant of smart amp sample for processing-module framework.
- **Important symbols/configuration**:
  - `module_interface` entry points: `init/prepare/process/set_configuration/get_configuration/reset/free`.
  - `struct smart_amp_data` contains IPC4 pin-format cfg, config blob, process function.
  - Supports modular build path via `SOF_LLEXT_MODULE_MANIFEST` when `CONFIG_SAMPLE_SMART_AMP_MODULE`.
- **Dependencies**: IPC4 module APIs (`processing_module`, sources/sinks abstraction), blob handlers, module adapter infra.
- **Integration role**: IPC4 module with up to two sources (main + feedback), one sink; copies samples according to selected 16/32-bit processor.
- **Risks**:
  - Potential pin-format copy indexing issue: output pin copy uses `pin_formats[in_size]` where `in_size` is bytes, not element count.
  - If feedback `source_get_data()` returns `-EBUSY`, function returns early and skips main source processing for that cycle.
  - Processing remains pass-through style; correctness depends on topology pin routing more than algorithmic safeguards.
- **Study notes**: Prioritize verifying pin-format memcpy indexing and feedback `-EBUSY` flow in integration tests.

