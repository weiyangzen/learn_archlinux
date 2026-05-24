# Research: sources/multimedia/sof/src/audio/sound_dose/sound_dose_iir_44k.h

Source group: `group-025799-b84a578f13a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/sound_dose/CMakeLists.txt`

- **Purpose**: Build wiring for Sound Dose component, with split behavior for modular vs built-in builds.
- **Key config/symbols**:
  - `CONFIG_COMP_SOUND_DOSE STREQUAL "m"`: modular path.
  - `add_subdirectory(llext ...)` + `add_dependencies(app sound_dose)`: builds loadable extension and ties it to app build.
  - Else path compiles `sound_dose.c`, `sound_dose-generic.c`, `sound_dose-ipc4.c` directly into `sof`.
- **Dependencies**: Requires CMake functions/macros (`add_local_sources`) from SOF build system.
- **Integration role**: Decides whether Sound Dose ships as LLEXT module (`SNDDOSE`) or static firmware component.
- **Risks**: Build-mode mismatch (Kconfig says modular but CMake path not aligned) could cause missing symbols or duplicate linkage.
- **Study notes**: Verify `llext` subdir contents and `CONFIG_COMP_SOUND_DOSE_MODULE` consistency with `sound_dose.c` compile-time branch.

## `sources/multimedia/sof/src/audio/sound_dose/Kconfig`

- **Purpose**: Feature gate for Sound Dose module selection.
- **Key config/symbols**:
  - `config COMP_SOUND_DOSE` (`tristate`), default `m` when `LIBRARY_DEFAULT_MODULAR`.
  - Depends on `COMP_MODULE_ADAPTER`, `IPC_MAJOR_4`.
  - Selects math blocks: `MATH_IIR`, `MATH_IIR_DF1`, `MATH_EXP`.
- **Dependencies**: IPC4-only module; relies on module adapter infrastructure and fixed-point math libs.
- **Integration role**: Ensures compile-time enablement and pulls required DSP primitives.
- **Risks**: No IPC3 path; enabling in non-IPC4 firmware is blocked by dependency but portability is intentionally narrow.
- **Study notes**: Help text anchors regulatory context (EN 50332-3, MEL/CSD), useful for validating algorithm intent.

## `sources/multimedia/sof/src/audio/sound_dose/README.md`

- **Purpose**: High-level architecture summary and pointers to config/topology artifacts.
- **Important content**:
  - States regulatory objective: cumulative headphone exposure monitoring.
  - Mentions key files (`Kconfig`, `CMakeLists.txt`, `sound_dose.toml`, topology conf and UUID).
- **Dependencies**: Documents coupling to IPC4 + module adapter + math modules.
- **Integration role**: Acts as map from component code to topology declaration and UUID registration.
- **Risks**: Descriptive drift possible (README can lag implementation details).
- **Study notes**: Cross-check listed UUID and topology path against actual generated topology in build pipeline.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose-generic.c`

- **Purpose**: Real-time sample processing and MEL computation for PCM formats.
- **Important symbols/configuration**:
  - `sound_dose_s16`, `sound_dose_s32`: per-format processing (gain apply, passthrough to sink, IIR weighting, energy accumulation).
  - `sound_dose_calculate_mel`: 1-second window aggregation (`report_count`), log conversion, dBFS + offsets + multi-channel correction, then report.
  - `sound_dose_proc_fnmap` + `sound_dose_find_proc_func`: runtime format dispatch.
- **Dependencies**:
  - Source/sink circular buffer APIs, fixed-point math (`Q_MULTSR_32X32`, `base2_logarithm`), IIR DF1.
  - Constants and state from `sound_dose.h`.
- **Integration role**: Core DSP datapath called by `sound_dose_process()` in main module file.
- **Risks**:
  - `int64_t energy[ch]` may grow under high-level long windows; window reset limits risk but saturation behavior is implicit.
  - `weighted * weighted` uses 32-bit multiply before accumulation; overflow risk depends on weighted bounds.
  - Channel-loop assumes interleaved layout and exact frame/channel consistency.
- **Study notes**: Confirm fixed-point scaling chain (Q formats + `SOUND_DOSE_LOG_FIXED_OFFSET`) against reference math model.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose-ipc4.c`

- **Purpose**: IPC4 control/notification plumbing for set/get configuration and MEL payload notifications.
- **Important symbols/configuration**:
  - `sound_dose_notification_init`: builds `SOF_IPC4_MODULE_NOTIFICATION` message with `SOF_IPC4_BYTES_CONTROL_PARAM_ID` and payload control id.
  - `sound_dose_set_config` / `_sound_dose_set_config`: handles setup/volume/gain controls, validates ranges, marks `gain_update`.
  - `sound_dose_get_config` / `_sound_dose_get_config`: returns feature payload only for `SOF_SOUND_DOSE_PAYLOAD_PARAM_ID`.
- **Dependencies**: IPC4 headers/types (`sof_ipc4_control_msg_payload`, notification headers), module private state.
- **Integration role**: Interface between user-space ALSA/control plane and DSP runtime parameters/telemetry.
- **Risks**:
  - Fragmented config (`pos`, `data_offset_size`) is accepted in signature but not truly assembled; assumes single-fragment practical use.
  - In get path, payload-size bounds rely on caller buffer size; uses `memcpy_s` but semantic truncation behavior should be verified.
- **Study notes**: Check control-id ABI with topology control definitions; confirm notification->get_config handshake expected by host driver.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose.c`

- **Purpose**: Component lifecycle, runtime gain smoothing, filter initialization, MEL reporting, module registration.
- **Important symbols/configuration**:
  - Lifecycle ops: `sound_dose_init/prepare/process/reset/free`.
  - `sound_dose_report_mel`: fills `sof_sound_dose` feature fields and computes `stream_time_us` from `total_frames_count`.
  - `sound_dose_filters_init`: chooses 44.1k/48k IIR blob, allocates DF1 delay lines, sets report interval.
  - Build-mode registration split: LLEXT manifest vs static `DECLARE_MODULE_ADAPTER`.
- **Dependencies**:
  - Generated IIR blobs (`sound_dose_iir_44k.h`, `sound_dose_iir_48k.h`), exp conversion (`sofm_db2lin_fixed`), IPC notification helpers.
- **Integration role**: Orchestrator tying processing (`sound_dose_func`) to control/IPC and module framework.
- **Risks**:
  - Unsupported sample rates return error in `prepare` (no 96k/192k path yet).
  - `reset` reinitializes setup/gain but does not explicitly clear accumulated counters/energy here (depends on pipeline behavior/state expectations).
  - Gain ramps are fixed-step; convergence speed depends on period/frame cadence.
- **Study notes**: Validate state-reset semantics and whether stopping/starting pipeline should clear historical MEL timing.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose.h`

- **Purpose**: Public internal header for Sound Dose constants, state structs, and function contracts.
- **Important symbols/configuration**:
  - Fixed-point constants for gain/log/time conversions (`*_Qxx`).
  - `struct sound_dose_comp_data`: full runtime state (IIR, config, ABI payload, energy/timing, gain state, format info).
  - API declarations for process dispatch and IPC/config/filter helpers.
- **Dependencies**: `iir_df1`, module adapter types, user ABI (`user/sound_dose.h`), IPC frame enums.
- **Integration role**: Shared contract across `sound_dose.c`, `sound_dose-generic.c`, `sound_dose-ipc4.c`.
- **Risks**:
  - Comment drift: struct field docs mention `channels_order[]`/`enable`, but actual struct differs (stale comments).
  - Heavy reliance on hardcoded constants; calibration changes require disciplined regeneration/validation.
- **Study notes**: Treat constants as algorithm-critical; map each to formula points in MEL conversion path.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose.toml`

- **Purpose**: IPC4 module descriptor entry for topology/module manifest generation.
- **Important symbols/configuration**:
  - `name = "SNDDOSE"`, `uuid = UUIDREG_STR_SOUND_DOSE`.
  - `instance_count = "40"`, `module_type = "9"`, `load_type = LOAD_TYPE`.
  - Pin and `mod_cfg` arrays define IO and scheduling/buffer constraints.
- **Dependencies**: Consumed by SOF topology/build tooling; depends on macro definitions like `UUIDREG_STR_SOUND_DOSE`.
- **Integration role**: Declares module to firmware/topology so control and pipeline can instantiate it.
- **Risks**:
  - Magic numeric arrays (`pin`, `mod_cfg`) are opaque and easy to misconfigure.
  - `instance_count`/resource settings may be over- or under-provisioned for platform memory.
- **Study notes**: Decode `module_type`/`mod_cfg` fields against IPC4 spec docs during deeper analysis.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose_iir_44k.h`

- **Purpose**: Embedded 44.1 kHz IIR coefficient blob used for sound-dose weighting filter.
- **Important symbols/configuration**:
  - `static const uint32_t sound_dose_iir_44k[51]`.
  - Header comment includes generation command via Octave script (`sof_sound_dose_time_domain_filters.m`).
- **Dependencies**: Parsed as `sof_abi_hdr`/`sof_eq_iir_config` in `sound_dose_filters_init`.
- **Integration role**: Provides filter response used before energy accumulation and MEL calculation.
- **Risks**:
  - Binary-like array is hard to audit manually.
  - Regeneration reproducibility depends on external script/toolchain versions.
- **Study notes**: Keep script + source model under version control for traceability of regulatory tuning.

## `sources/multimedia/sof/src/audio/sound_dose/sound_dose_iir_48k.h`

- **Purpose**: Embedded 48 kHz IIR coefficient blob for weighting filter path.
- **Important symbols/configuration**:
  - `static const uint32_t sound_dose_iir_48k[51]`.
  - Same Octave-based generation workflow/date as 44k variant.
- **Dependencies**: Selected by `sound_dose_filters_init` when `rate == 48000`.
- **Integration role**: Default/common sample-rate filter coefficients for runtime MEL estimation.
- **Risks**:
  - Same maintainability/auditability concerns as 44k blob.
  - Any mismatch between blob format and parser structs can fail at runtime without compile-time guard.
- **Study notes**: Compare blob metadata fields between 44k/48k to ensure only intended coefficients differ.

