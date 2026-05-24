# Research: sources/multimedia/sof/src/audio/multiband_drc/multiband_drc_generic.c

Source group: `group-025780-126402e8d7b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/multiband_drc/CMakeLists.txt`
- **Purpose:** Build wiring for the multiband DRC component, with static vs loadable-module (`llext`) selection.
- **Important config/symbols:** `CONFIG_COMP_MULTIBAND_DRC`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`.
- **Dependencies/integration:**  
  - Modular path: `add_subdirectory(llext ...)`, `add_dependencies(app multiband_drc)`.  
  - Built-in path: always compiles `multiband_drc.c` + `multiband_drc_generic.c`, plus exactly one IPC shim (`ipc3` or `ipc4`).
- **Risks:** If IPC major flags are misconfigured (neither 3 nor 4), control-path source may be missing in non-module build.
- **Study notes:** Build split is clean: DSP core logic is IPC-agnostic; IPC behavior is selected at compile time.

## `sources/multimedia/sof/src/audio/multiband_drc/Kconfig`
- **Purpose:** Feature gate for Multiband DRC component.
- **Important config/symbols:** `COMP_MULTIBAND_DRC` (`tristate`), depends on `COMP_IIR && COMP_CROSSOVER && COMP_DRC`; selects `CORDIC_FIXED`, `COMP_BLOB`; default `m` under `LIBRARY_DEFAULT_MODULAR`.
- **Dependencies/integration:** Hard dependency chain ensures required sub-blocks (EQ/IIR, crossover, DRC core) exist.
- **Risks:** Enabling this without matching topology/control blobs will build but may not function as intended at runtime.
- **Study notes:** `tristate` aligns with CMake’s module vs built-in branch.

## `sources/multimedia/sof/src/audio/multiband_drc/README.md`
- **Purpose:** High-level architecture and config/tuning map.
- **Important config/symbols:** Documents `COMP_MULTIBAND_DRC`, IPC-specific C files, `multiband_drc.toml`, topology UUIDs, MATLAB tuning outputs.
- **Dependencies/integration:** Clarifies composition: emphasis EQ -> crossover -> per-band DRC -> deemphasis EQ, plus topology/control blob generation flow.
- **Risks:** README references external topology/tuning artifacts; drift between docs and code/config schema is possible.
- **Study notes:** Useful orientation doc for tracing from DSP algorithm to deployment artifacts (`.m4/.bin/.txt` blobs).

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc.c`
- **Purpose:** Component lifecycle and runtime orchestration (init/prepare/process/reset/free), plus coefficient/state setup.
- **Important symbols/configuration:**
  - State setup/reset: `multiband_drc_reset_state()`, `multiband_drc_init_coef()`, `multiband_drc_setup()`.
  - Blob/config path: `mod_data_blob_handler_*`, `comp_is_new_data_blob_available()`.
  - Runtime dispatch: `cd->multiband_drc_func`, `cd->crossover_split`.
  - Module registration: LLEXT manifest vs static adapter registration.
- **Dependencies/integration:** Integrates crossover module, DRC algorithm (`drc_algorithm.h`), IIR state, IPC config shims (`set/get config` calls delegated).
- **Risks:**
  - `cd->multiband_drc_func` must be resolved in `prepare`; unsupported frame formats fail with `-EINVAL`.
  - Heavy reliance on correctness of incoming blob (`sof_multiband_drc_config`); invalid band/channel counts are guarded but semantic blob errors can still degrade behavior.
  - IPC4 compatibility workaround initializes processing enabled by default (documented behavior divergence for older kernels).
- **Study notes:** Good control-flow anchor: `prepare()` sets format/config, `process()` hot-swaps config blob when updated.

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc.h`
- **Purpose:** Public/internal interface for multiband DRC state, function dispatch, and IPC hooks.
- **Important symbols/configuration:**
  - Core structs: `multiband_drc_state`, `multiband_drc_comp_data`, `multiband_drc_proc_fnmap`.
  - Function maps: `multiband_drc_proc_fnmap`, `multiband_drc_proc_fnmap_pass`, `multiband_drc_proc_fncount`.
  - Inline helpers: `multiband_drc_find_proc_func()`, reset helper, enable/config/params APIs.
- **Dependencies/integration:** Bridges module adapter, crossover, IIR DF1, DRC headers, and user ABI (`user/multiband_drc.h`).
- **Risks:** `multiband_drc_find_proc_func_pass()` iterates with `drc_proc_fncount` (from another module namespace) instead of multiband-specific count; potential correctness/maintenance hazard.
- **Study notes:** Header reveals clear separation: algorithm/data-plane in generic file, control-plane in IPC-specific files.

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc.toml`
- **Purpose:** Module manifest/template entry for topology/module loader.
- **Important config/symbols:** `name="MB_DRC"`, `uuid=UUIDREG_STR_MULTIBAND_DRC`, `instance_count="40"`, `module_type="9"`, `load_type=LOAD_TYPE`, pin/mod_cfg arrays.
- **Dependencies/integration:** Consumed by topology/build tooling to describe load policy, scheduling capability, I/O pin constraints, and module config footprint.
- **Risks:** Magic-number-heavy fields (`pin`, `mod_cfg`, `sched_caps`) are brittle without synchronized schema knowledge.
- **Study notes:** `LOAD_TYPE` macro allows reuse across static/modular packaging modes.

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc_generic.c`
- **Purpose:** Audio data-path implementation: per-format processing, crossover split, per-band DRC, remix, optional emp/deemp EQ.
- **Important symbols/configuration:**
  - Bypass: `multiband_drc_default_pass()`.
  - Stage helpers: `multiband_drc_process_emp_crossover()`, `multiband_drc_*_process_drc()`, `multiband_drc_process_deemp()`.
  - Format entrypoints: `multiband_drc_s16_default`, `_s24_default`, `_s32_default`.
  - Dispatch tables: `multiband_drc_proc_fnmap`, `multiband_drc_proc_fnmap_pass`.
- **Dependencies/integration:** Uses IIR DF1, crossover split callback, DRC envelope/detector/compression functions, SOF audio stream wrap helpers.
- **Risks:**
  - Per-call stack buffers sized by `PLATFORM_MAX_CHANNELS * SOF_MULTIBAND_DRC_MAX_BANDS`; stack pressure depends on platform limits.
  - Saturation/shift paths differ by sample format; tuning errors can cause clipping/pumping artifacts.
  - DRC update cadence tied to `DRC_DIVISION_FRAMES_MASK` (frame-block behavior); latency/dynamics are parameter-sensitive.
- **Study notes:** Dataflow is explicit and easy to trace; the embedded buffer diagram matches implementation stages closely.

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc_ipc3.c`
- **Purpose:** IPC3 control/config adapter for multiband DRC.
- **Important symbols/configuration:**
  - Default enable state: `multiband_drc_process_enable()` sets `false`.
  - Switch control handling via `SOF_CTRL_CMD_SWITCH`.
  - Blob handling via `SOF_CTRL_CMD_BINARY` and `comp_data_blob_set/get_cmd`.
- **Dependencies/integration:** Hooks into IPC3 `sof_ipc_ctrl_data` command model; delegates payload storage to common blob handler.
- **Risks:** Non-binary commands are narrowly accepted; malformed `num_elems` triggers errors/warnings.
- **Study notes:** Minimal shim; keeps IPC3 specifics out of core DSP logic.

## `sources/multimedia/sof/src/audio/multiband_drc/multiband_drc_ipc4.c`
- **Purpose:** IPC4 control/config adapter and stream-parameter reconciliation.
- **Important symbols/configuration:**
  - Default enable state: `multiband_drc_process_enable()` sets `true`.
  - Control handling keyed by `param_id` (`SOF_IPC4_SWITCH_CONTROL_PARAM_ID`, enum rejection path).
  - `multiband_drc_params()` derives component params from IPC4 base audio format, converts frame format, sets sink buffer params.
- **Dependencies/integration:** Uses IPC4 payload structs, base module cfg (`mod->priv.cfg.base_cfg.audio_fmt`), and buffer param APIs.
- **Risks:**
  - Strict switch validation (`id == 0`, `num_elems == 1`) may reject broader control payload variants.
  - Param derivation depends on correctness of IPC4 base config fields and channel-map packing.
- **Study notes:** IPC4 path is more involved than IPC3 because it actively reconstitutes stream params before processing.

