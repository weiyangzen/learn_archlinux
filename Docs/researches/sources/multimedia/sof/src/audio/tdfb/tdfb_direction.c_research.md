# Research: sources/multimedia/sof/src/audio/tdfb/tdfb_direction.c

Source group: `group-025814-56ae3a0a500c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/audio/tdfb/CMakeLists.txt`
- Purpose: selects how TDFB is built (in-tree sources vs. modular `llext` artifact).
- Important config: `CONFIG_COMP_TDFB=="m"` with `CONFIG_LLEXT` builds `llext` subdir and adds `app -> tdfb` dependency.
- IPC split: includes `tdfb_ipc3.c` or `tdfb_ipc4.c` based on `CONFIG_IPC_MAJOR_3/4`.
- Dependencies: core files `tdfb.c`, `tdfb_generic.c`, `tdfb_hifiep.c`, `tdfb_hifi3.c`, `tdfb_direction.c`.
- Integration role: build-time switch that determines deployment model and control-plane implementation.

## FILE: `sources/multimedia/sof/src/audio/tdfb/Kconfig`
- Purpose: defines `COMP_TDFB` feature gate.
- Important symbols: `tristate`, depends on `COMP_MODULE_ADAPTER`, selects FIR/IIR/math helpers and `COMP_BLOB`.
- Defaults: `m` for modular-default builds, otherwise `y`.
- Integration role: ensures required DSP/math subsystems are enabled when TDFB is selected.
- Risk: disabling `COMP_MODULE_ADAPTER` blocks TDFB entirely.

## FILE: `sources/multimedia/sof/src/audio/tdfb/README.md`
- Purpose: high-level map of TDFB architecture, build/config paths, topology, and tuning flow.
- Key configuration links: Kconfig/CMake, `tdfb.toml`, topology widget definition, MATLAB/Octave tuning scripts.
- Integration role: connects firmware component to topology UUID/control model and external blob-generation workflow.
- Dependency notes: topology and tune scripts are critical to produce valid beamforming blobs.
- Study note: this is descriptive documentation, not normative behavior; verify against `tdfb.c` and IPC files for actual runtime rules.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb.c`
- Purpose: main module lifecycle and orchestration (init/prepare/process/reset/free), config parsing, FIR setup, pass-through fallback, and direction-notification trigger.
- Important symbols:
  - `set_func()` / `set_pass_func()` choose sample-format-specific processing function.
  - `tdfb_init_coef()` validates blob and maps packed data (`input_channel_select`, `output_channel_mix`, `filter_angles`, mic locations).
  - `tdfb_setup()` selects beamforming vs pass path and allocates shared FIR delay memory.
  - `tdfb_process()` handles hot blob updates, enum/switch updates, audio processing, DoA estimation, IPC notification.
- Dependencies: SOF module adapter, audio stream/buffer APIs, FIR backends, blob handler, IPC helper functions, direction estimator.
- Integration role: central bridge between control plane (IPC/config blob) and dataplane (FIR/pass-through processing).
- Risks:
  - strict blob ABI/size checks reject older or malformed configs;
  - frame processing forces even frame counts (`& ~0x1`);
  - semantic ambiguity around `beam_on` naming/comments can confuse maintenance;
  - correctness depends on packed blob layout matching `tdfb.h`.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb.h`
- Purpose: public TDFB ABI definitions and hard limits.
- Important symbols/config: max sizes/counts (`SOF_TDFB_FIR_MAX_COUNT`, `SOF_TDFB_MAX_ANGLES`, mic limits), control indexes, packed structs `sof_tdfb_config`, `sof_tdfb_angle`, `sof_tdfb_mic_location`.
- Integration role: contract between topology/blob generator/host controls and firmware parser.
- Dependencies: integer/fixed-point layout expectations.
- Risks: packed flexible-array ABI is brittle; any producer/consumer mismatch breaks parsing.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb.toml`
- Purpose: module manifest/template entry (module name, UUID, instance count, pins, scheduling caps, buffer/cycle config).
- Important config: `UUIDREG_STR_TDFB`, `instance_count=40`, `mod_cfg` includes bytes/CPS/IBS/OBS budgets.
- Integration role: used by topology/build tooling to instantiate module metadata.
- Dependencies: preprocessor `LOAD_TYPE`, UUID registry, module framework expectations.
- Risk: wrong pin/mod_cfg values can cause runtime format/buffer mismatch.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_comp.h`
- Purpose: private runtime state and cross-file interface for TDFB implementation.
- Important symbols:
  - backend selection macros (`TDFB_HIFI3`, `TDFB_HIFI2`, `TDFB_GENERIC`);
  - `struct tdfb_comp_data` (FIR states, blob pointers, control state, direction state, function pointer);
  - direction helper API and IPC helper API declarations.
- Dependencies: FIR/IIR math libs, module adapter, platform channel limits.
- Integration role: shared internal contract across `tdfb.c`, backend FIR files, direction estimator, IPC variants.
- Risk: comments around `beam_on` are inconsistent with behavior and can lead to misinterpretation.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_direction.c`
- Purpose: direction-of-arrival (DoA) estimation pipeline using emphasized samples, cross-correlation lag estimation, iterative azimuth fit, and throttled control updates.
- Important symbols/config:
  - emphasis IIR tables for `16k` and `48k`;
  - gating constants (`POWER_THRESHOLD`, `CONTROL_UPDATE_MIN_TIME`, `CONTROL_UPDATE_MIN_MASK`);
  - `tdfb_direction_init()`, `tdfb_direction_copy_emphasis()`, `tdfb_direction_estimate()`.
- Dependencies: fixed-point trig/sqrt/IIR utils, microphone geometry from blob.
- Integration role: optional side-channel estimator feeding `az_value_estimate` and IPC notification logic.
- Risks:
  - only 16 kHz / 48 kHz supported;
  - TODO notes precision/saturation limits for larger source/array geometries;
  - simplistic level-trigger logic may be noisy in challenging acoustic environments.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_generic.c`
- Purpose: architecture-neutral FIR beamforming implementation for S16/S24/S32.
- Important symbols: `tdfb_core()` filter-bank mix loop, format-specific `tdfb_fir_s16/s24/s32`.
- Dependencies: generic FIR `fir_32x16_2x`, stream wrap helpers, direction emphasis copy hook.
- Integration role: fallback datapath when no HiFi-optimized backend is selected.
- Risks:
  - assumes 2-frame processing granularity;
  - output scaling/saturation must stay consistent with Q-format assumptions.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_hifi3.c`
- Purpose: HiFi3-optimized FIR beamforming path using Xtensa AE intrinsics.
- Important symbols: format-specific `tdfb_fir_*` using `fir_core_setup_circular` and vectorized load/store/round/saturate operations.
- Dependencies: HiFi3 FIR library/intrinsics, same control metadata as generic backend.
- Integration role: performance-tuned datapath on capable DSP targets.
- Risks:
  - highly architecture-specific and sensitive to alignment/wrap assumptions;
  - Q-format shifts (`out_shift`, `>>4`, `<<4`) must match generic behavior.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_hifiep.c`
- Purpose: HiFi2EP-optimized FIR beamforming path.
- Important symbols: `tdfb_core()` with `fir_hifiep_setup_circular`, `fir_get_lrshifts`, and `fir_32x16_2x`.
- Dependencies: HiFi2EP FIR backend and same stream/control plumbing.
- Integration role: intermediate optimized backend for HiFi2EP-class targets.
- Risks:
  - same 2-frame and scaling assumptions as other backends;
  - behavior parity with generic/HiFi3 must be preserved across formats.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_ipc3.c`
- Purpose: IPC3-specific control/config handling and host notification mechanism.
- Important symbols:
  - `init_get_ctl_ipc()`/`send_get_ctl_ipc()` notification message construction;
  - enum/switch get/set handlers for process, direction, azimuth, azimuth estimate;
  - binary blob pass-through via `comp_data_blob_get_cmd` / `comp_data_blob_set`.
- Dependencies: IPC3 control structs, SOF IPC message transport, blob handler.
- Integration role: maps ALSA/IPC3 controls into `tdfb_comp_data` state and runtime reconfiguration flags (`update`, `direction_updates`).
- Risks: strict `num_elems==1`/index checks; malformed controls are rejected with `-EINVAL`.

## FILE: `sources/multimedia/sof/src/audio/tdfb/tdfb_ipc4.c`
- Purpose: IPC4-specific control/config handling and module notification emission.
- Important symbols:
  - `tdfb_notification_init()` builds IPC4 module-event payload;
  - `tdfb_set_ipc_config()` routes switch/enum/binary updates by `param_id`;
  - `tdfb_params()` validates pin counts and applies IPC4 base/audio format config to buffers.
- Dependencies: IPC4 notification/module/header/base-config APIs, stream/buffer update helpers.
- Integration role: IPC4 control-plane adapter plus runtime format/period setup path.
- Risks:
  - `tdfb_get_ipc_config()` is unsupported and intentionally errors;
  - incorrect pin counts or control payload shape fail fast;
  - binary updates rely on correct fragment sequencing in blob handler.

