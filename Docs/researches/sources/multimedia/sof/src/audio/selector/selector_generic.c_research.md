# Research: sources/multimedia/sof/src/audio/selector/selector_generic.c

Source group: `group-025793-16da843a239a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/selector/CMakeLists.txt`
- **Purpose**: Build wiring for the selector component.
- **Important symbols/config**:
  - `CONFIG_COMP_SEL == "m"` + `CONFIG_LLEXT` triggers `add_subdirectory(llext ...)`, adds dependency `app -> selector`, then `return()`.
  - Otherwise builds static/local sources: `selector_generic.c`, `selector.c`.
- **Dependencies**: Build-time dependency on Zephyr LLEXT path and SOF local source helpers.
- **Integration role**: Chooses dynamic module path vs in-tree component compilation.
- **Risks**:
  - Build behavior changes significantly by config; missing/incorrect `CONFIG_LLEXT` can switch packaging path unexpectedly.
- **Study notes**:
  - Verify where `llext/` provides the `selector` target and how it maps to runtime module loading.

## `sources/multimedia/sof/src/audio/selector/Kconfig`
- **Purpose**: Exposes selector enablement option.
- **Important symbols/config**:
  - `config COMP_SEL` is `tristate`.
  - Defaults: `m` when `LIBRARY_DEFAULT_MODULAR`, else `y`.
- **Dependencies**: Consumed by CMake (`CONFIG_COMP_SEL`) and compile-time `#if` paths.
- **Integration role**: Controls whether selector is built-in or modular.
- **Risks**:
  - `tristate` defaulting to `y` can unintentionally include selector in non-modular builds.
- **Study notes**:
  - Cross-check with platform defconfigs to see intended default (`m` vs `y`) per product line.

## `sources/multimedia/sof/src/audio/selector/README.md`
- **Purpose**: High-level architecture and topology metadata summary.
- **Important symbols/config**:
  - Component name `MICSEL`.
  - UUID references: `UUIDREG_STR_SELECTOR4` and topology UUID `c1:92:fe:32:...`.
  - Notes instance cap (`8`) and chipset-specific `mod_cfg` limits (MTL/LNL/ACE).
- **Dependencies**: Points to `Kconfig`, `CMakeLists.txt`, `selector.toml`, topology include `micsel.conf`.
- **Integration role**: Connects code to topology/tooling and deployment config.
- **Risks**:
  - Doc drift risk: config/UUID/topology details can become stale as code evolves.
- **Study notes**:
  - Treat as orientation; validate UUID/module-type/limits against `selector.toml` and runtime manifests.

## `sources/multimedia/sof/src/audio/selector/selector.c`
- **Purpose**: Core selector component/module lifecycle, parameter validation, runtime config handling, processing dispatch.
- **Important symbols/config**:
  - Compile split by `CONFIG_IPC_MAJOR_3` vs IPC4 path.
  - IPC3 driver: `comp_selector` with ops (`create/free/params/cmd/trigger/copy/prepare/reset`).
  - IPC4 module interface: `selector_interface` with `init/prepare/process/set/get/reset/free`.
  - `selector_verify_params()` validates channel counts and direction-dependent behavior.
  - `selector_set_config()` handles `IPC4_SELECTOR_COEFFS_CONFIG_ID` blob updates; supports multi-profile coeff configs.
  - `selector_find_coefficients()` picks profile by `(source_channels, sink_channels)` and enables passthrough optimization when coefficients are identity.
  - Modular registration path under `CONFIG_COMP_SEL_MODULE` emits LLEXT manifest: `"MICSEL"`, UUID `selector4`, max instances `8`.
- **Dependencies**:
  - SOF component/pipeline/buffer APIs, IPC control/stream/topology structs, module adapter APIs, selector processing function from `selector_generic.c`.
- **Integration role**:
  - Runtime bridge between topology/init payload/config blobs and actual stream processing behavior.
  - Handles both legacy IPC3 component model and IPC4 processing module model.
- **Risks**:
  - `selector_get_config()` is stubbed (`TODO`, returns `0`), so readback semantics are incomplete.
  - IPC3 channel constraints are narrow (input 2/4, output 1/2/4 with passthrough restriction), may reject broader topologies.
  - Runtime blob validation is strict; malformed size/fragment position fails hard.
  - Coeff update relies on `new_config` flag; timing issues could defer application until next process/prepare.
- **Study notes**:
  - Track call path: `init/params/prepare -> sel_get_processing_function -> process`.
  - Inspect `sof/audio/selector.h` for struct/layout constants referenced here (`SEL_*`, coeff structs, function pointer types).

## `sources/multimedia/sof/src/audio/selector/selector.toml`
- **Purpose**: IPC4 module manifest/config template for MICSEL instances and performance envelopes.
- **Important symbols/config**:
  - `module.entry`: `name="MICSEL"`, `uuid=UUIDREG_STR_SELECTOR4`, `instance_count="8"`, `module_type="0xC"`, `init_config="1"`.
  - Pin descriptors and per-platform `mod_cfg` tables under `CONFIG_METEORLAKE` / `CONFIG_LUNARLAKE` / `CONFIG_SOC_ACE30 || CONFIG_SOC_ACE40`.
  - `load_type` is externally overrideable via `LOAD_TYPE` macro.
- **Dependencies**:
  - Consumed by topology/build tooling that generates module descriptors.
  - Aligned with IPC4 code path in `selector.c`.
- **Integration role**:
  - Declares sched/resource characteristics and per-profile CPS/IBS/OBS-like limits for platform tuning.
- **Risks**:
  - Large hardcoded `mod_cfg` tables are error-prone; mismatched platform values can cause performance/scheduling issues.
  - Macro-guarded branches mean unsupported SoCs may lack config unless handled elsewhere.
- **Study notes**:
  - Map each `mod_cfg` row index to expected channel conversion profile definitions used by runtime coefficients.

## `sources/multimedia/sof/src/audio/selector/selector_generic.c`
- **Purpose**: Format-specific audio processing implementations and dispatch table for selector operations.
- **Important symbols/config**:
  - `func_table[]` maps frame format (+ output channels for IPC3) to processing function.
  - IPC3 path:
  - `sel_s16le_1ch`, `sel_s32le_1ch`: extract one selected channel.
  - `sel_*_nch`: passthrough copy for 2/4 channel cases.
  - IPC4 path:
  - `process_frame_s16le/s24le/s32le`: per-frame matrix mix using Q10 coeffs with rounding/saturation.
  - `sel_s16le/s24le/s32le`: frame loop + wrap-safe ring-buffer traversal + `module_update_buffer_position`.
  - `sel_get_processing_function(...)` chooses function based on source format (and out_channels in IPC3).
- **Dependencies**:
  - Audio stream ring-buffer APIs (`audio_stream_get_rptr/wptr`, wrap, bytes_without_wrap, frame_bytes).
  - Selector runtime state (`comp_data`, coefficient config).
  - Saturation helpers (`sat_int16/int24/int32`).
- **Integration role**:
  - Provides DSP hot path invoked by `selector_copy` (IPC3) or `selector_process` (IPC4).
- **Risks**:
  - IPC4 channel limits clamp via `MIN(SEL_*_MAX, actual_channels)`; misconfigured channel counts beyond limits are truncated in processing logic.
  - Correctness depends on coefficient matrix matching active channel topology.
  - Performance depends on per-sample multiply-accumulate loops when not in passthrough.
- **Study notes**:
  - Verify coefficient Q-format assumptions end-to-end (`Q10`) with producer of config blobs.
  - Compare IPC3 “selector” semantics (single-channel extraction/passthrough) vs IPC4 “matrix mix” semantics to avoid migration confusion.

