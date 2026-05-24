# Research: sources/multimedia/sof/src/audio/eq_iir/eq_iir_generic.c

Source group: `group-025754-92b96cfec70d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/eq_iir/CMakeLists.txt`
- **Purpose**: Build wiring for the IIR EQ component, with split behavior for loadable module (`llext`) vs built-in component.
- **Important symbols/configuration**:
  - `CONFIG_COMP_IIR == "m"` and `CONFIG_LLEXT`: build `llext` subdir and depend `app` on `eq_iir`.
  - Else: compile `eq_iir.c`, `eq_iir_generic.c`, plus IPC-specific file chosen by `CONFIG_IPC_MAJOR_3` or `CONFIG_IPC_MAJOR_4`.
- **Dependencies**: Zephyr/Kconfig config values and SOF build helpers (`add_local_sources`, `add_subdirectory`).
- **Integration role**: Decides whether EQIIR is dynamically linked module or statically linked into `sof`.
- **Risks**:
  - Mis-set IPC major can omit required IPC glue file.
  - Divergence risk between module and built-in paths.

## `sources/multimedia/sof/src/audio/eq_iir/Kconfig`
- **Purpose**: Declares feature toggle for the IIR component.
- **Important symbols/configuration**:
  - `COMP_IIR` is `tristate`, defaults to `m` under `LIBRARY_DEFAULT_MODULAR`, otherwise `y`.
  - `depends on COMP_MODULE_ADAPTER`.
  - `select COMP_BLOB` and `select MATH_IIR_DF1`.
- **Dependencies**: Module adapter framework, blob config handling, DF1 IIR math backend.
- **Integration role**: Enables compilation and ensures required subsystems are pulled in.
- **Risks**: `select` can force dependencies on constrained targets; modular default behavior can change runtime loading expectations.

## `sources/multimedia/sof/src/audio/eq_iir/README.md`
- **Purpose**: High-level architecture and configuration/tuning map for EQIIR.
- **Important symbols/configuration**:
  - References `COMP_IIR`, `MATH_IIR_DF1`, `eq_iir.toml`, topology `eqiir.conf`, and tuning scripts under `tune/`.
  - Notes a fixed EQ widget UUID for topology integration.
- **Dependencies**: Topology generator, IPC blob transport, MATLAB tuning workflow for coefficient generation.
- **Integration role**: Documentation bridge from DSP design artifacts to firmware component config.
- **Risks**:
  - README can drift from actual code/config behavior.
  - External tuning scripts are process-critical but not enforced by build/tests.
- **Study notes**: Treat as orientation; verify operational details in `eq_iir_*` C files and topology sources.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir.c`
- **Purpose**: Core module lifecycle and runtime control path for EQIIR (init/prepare/process/config/reset/free + registration).
- **Important symbols/configuration**:
  - Lifecycle: `eq_iir_init`, `eq_iir_prepare`, `eq_iir_process`, `eq_iir_reset`, `eq_iir_free`.
  - Blob control: `eq_iir_set_config`, `eq_iir_get_config`, `comp_is_new_data_blob_available`.
  - Function dispatch: `cd->eq_iir_func` selected via IPC-specific helpers.
  - Registration split:
    - `CONFIG_COMP_IIR_MODULE`: LLEXT manifest (`SOF_LLEXT_MODULE_MANIFEST`).
    - Else: module adapter macros (`DECLARE_MODULE_ADAPTER`, `SOF_MODULE_INIT`).
- **Dependencies**: Module adapter API, data blob handler, audio stream/buffer APIs, IPC control structures, DF1 reset/setup helpers.
- **Integration role**: Orchestrates config updates and stream processing; delegates coefficient/setup logic and IPC policy to companion files.
- **Risks**:
  - If no valid processing function is found in prepare, returns `-EINVAL`.
  - Runtime blob changes can fail and interrupt processing path.
  - Assumes exactly one input and one output buffer.
- **Study notes**: Main control plane is here; data-plane kernels are in `eq_iir_generic.c` and format policy in `eq_iir_ipc3.c`/`eq_iir_ipc4.c`.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir.h`
- **Purpose**: Public internal header defining EQIIR private state, function types, and cross-file APIs.
- **Important symbols/configuration**:
  - `struct comp_data`: per-channel DF1 states, blob handler, config pointer, delay buffer, selected processing function.
  - `eq_iir_func` and `struct eq_iir_func_map` for format-dispatch.
  - Helpers/macros: byte-to-sample conversions for 16/32-bit sample widths.
  - Declares setup/prepare/passthrough and per-format processing entry points.
- **Dependencies**: Generic module interface, DF1/DF2T math headers, SOF IPC frame enums.
- **Integration role**: Contract between lifecycle (`eq_iir.c`), kernels (`eq_iir_generic.c`), and IPC policy files.
- **Risks**: Header includes both DF1 and DF2T headers, but current implementation emphasis is DF1; potential confusion for maintainers.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir.toml`
- **Purpose**: Module/topology metadata for EQIIR instance creation and scheduling/resource presets.
- **Important symbols/configuration**:
  - Module identity: `name = "EQIIR"`, `uuid = UUIDREG_STR_EQ_IIR`, `module_type = "9"`.
  - Runtime shape: `instance_count = "40"`, pin definitions, scheduler caps.
  - Platform-conditional `mod_cfg` blocks for Meteor Lake vs Lunar Lake/ACE30/ACE40.
- **Dependencies**: Topology build/preprocess system and platform config macros.
- **Integration role**: Supplies per-platform module config vectors consumed by topology/firmware integration.
- **Risks**:
  - Platform-specific `mod_cfg` values are opaque and easy to mis-tune.
  - Missing `mod_cfg` branch for other platforms may require explicit handling elsewhere.
- **Study notes**: Correlate `mod_cfg` fields with platform docs to understand CPS/IBS/OBS implications.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir_generic.c`
- **Purpose**: DSP kernel implementations and coefficient/delayline setup logic shared by IPC3/IPC4 frontends.
- **Important symbols/configuration**:
  - Kernels: `eq_iir_s16_default`, `eq_iir_s24_default`, `eq_iir_s32_default` (compile-gated by `CONFIG_FORMAT_*`).
  - Config parse/init: `eq_iir_init_coef`, `eq_iir_setup`, `eq_iir_init_delay`, `eq_iir_free_delaylines`.
  - Bypass/copy: `eq_iir_pass`.
- **Dependencies**: `user/eq.h` config structs (`sof_eq_iir_config`, headers/section counts), DF1 math APIs (`iir_df1*`), stream wrap/copy helpers.
- **Integration role**: Converts uploaded coefficient blob into per-channel DF1 state and executes sample processing loops.
- **Risks**:
  - Blob integrity is critical; malformed response/channel mapping returns errors.
  - Delay allocation sized from config-derived section counts; incorrect sizing logic would be high-impact.
  - Per-channel/channel-map behavior for `channels_in_config < stream channels` intentionally reuses previous mapping; easy to misunderstand.
- **Study notes**: Two-phase init (coefficients then shared delay buffer pointers) is key to memory model.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir_ipc3.c`
- **Purpose**: IPC3-specific format negotiation, conversion-capable function mapping, and parameter verification.
- **Important symbols/configuration**:
  - Processing/conversion functions: `eq_iir_s32_16_default`, `eq_iir_s32_24_default`.
  - Passthrough converters: `eq_iir_s32_s16_pass`, `eq_iir_s32_s24_pass`.
  - Dispatch tables: `fm_configured`, `fm_passthrough`.
  - Policy functions: `eq_iir_verify_params`, `eq_iir_new_blob`, `eq_iir_set_passthrough_func`, `eq_iir_prepare_sub`.
- **Dependencies**: IPC3 stream params validation (`comp_verify_params`), frame-format enums, saturating shift helpers.
- **Integration role**: Chooses active EQ kernel vs passthrough/conversion based on format pair and whether blob produced active filters.
- **Risks**:
  - Some format pairs are explicitly `NULL` (unsupported); negotiation fallback behavior matters.
  - Incorrect buffer flag handling could mask format mismatch issues.
- **Study notes**: IPC3 path is format-pair driven; behavior differs materially from IPC4’s bit-depth-centric selection.

## `sources/multimedia/sof/src/audio/eq_iir/eq_iir_ipc4.c`
- **Purpose**: IPC4-specific setup using module audio format metadata rather than IPC3-style source/sink pair tables.
- **Important symbols/configuration**:
  - Function select by `valid_bit_depth`: `eq_iir_find_func`.
  - `eq_iir_params`: derives stream params from `mod->priv.cfg.base_cfg.audio_fmt` and applies to sink buffer.
  - `eq_iir_new_blob`: active uses selected default kernel; bypass uses direct `eq_iir_pass`.
  - `eq_iir_prepare_sub`: applies params and resets component state on failure.
- **Dependencies**: IPC4 module config layout, `audio_stream_fmt_conversion`, buffer param application.
- **Integration role**: Bridges IPC4 module descriptor fields to runtime stream params and EQ kernel selection.
- **Risks**:
  - Unsupported `valid_bit_depth` yields no function and processing failure path.
  - Error string typo (`set_fir_func`, `valid_bith_depth`) hints copy/paste and possible maintenance blind spots.
- **Study notes**: Comments explain historical 16-bit memory tradeoffs and why conversion complexity was reduced in IPC4 path.

