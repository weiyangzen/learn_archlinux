# Research: sources/multimedia/sof/src/audio/crossover/crossover_generic.c

Source group: `group-025743-4df4d8599e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/crossover/CMakeLists.txt`
- Purpose: Build wiring for crossover component sources, with optional IPC-specific source selection and LLEXT modular build path.
- Important symbols/config:
  - `CONFIG_COMP_CROSSOVER == "m"` and `CONFIG_LLEXT`: build as loadable extension via `add_subdirectory(llext ...)`.
  - `CONFIG_IPC_MAJOR_3` / `CONFIG_IPC_MAJOR_4`: selects `crossover_ipc3.c` or `crossover_ipc4.c`.
  - Always includes `crossover.c` and `crossover_generic.c`.
- Dependencies: SOF build macros (`add_local_sources`), global config symbols.
- Integration role: Chooses runtime ABI adaptation layer (IPC3 vs IPC4) at compile time and supports static vs modular deployment.
- Risks:
  - Wrong IPC major symbol leads to missing platform glue.
  - LLEXT conditional path changes dependency graph (`add_dependencies(app crossover)`), easy to break in refactors.
- Study notes: Confirm actual target named `crossover` exists in `llext` subdir; verify both IPC variants are kept API-compatible with shared core (`crossover.c`).

## `sources/multimedia/sof/src/audio/crossover/Kconfig`
- Purpose: Feature gate for crossover DSP component.
- Important symbols/config:
  - `config COMP_CROSSOVER` (`tristate`), defaults to module (`m`) under `LIBRARY_DEFAULT_MODULAR`.
  - `select COMP_BLOB`, `select MATH_IIR_DF2T`.
- Dependencies: Kconfig symbol resolution; relies on blob transport and IIR math support.
- Integration role: Enables build inclusion and ensures required subsystems are pulled in.
- Risks:
  - `select MATH_IIR_DF2T` while implementation includes DF1 APIs may create conceptual mismatch for maintainers.
- Study notes: Track whether DF2T select is historical/shared requirement or should be tightened to DF1-related symboling.

## `sources/multimedia/sof/src/audio/crossover/README.md`
- Purpose: High-level architecture and config map for the crossover module.
- Important symbols/config:
  - Documents `COMP_CROSSOVER`, IPC-specific source split, `crossover.toml`, topology widget UUID, and MATLAB tuning scripts.
- Dependencies: References external topology and tuning assets outside this directory.
- Integration role: Human-facing map tying firmware code, topology, and tuning workflow.
- Risks:
  - Documentation can drift from code (especially IPC4 init-config/base_cfg_ext requirements).
- Study notes: Use as orientation only; verify low-level claims against `crossover_ipc4.c` and runtime blob validation paths.

## `sources/multimedia/sof/src/audio/crossover/crossover.c`
- Purpose: Core module lifecycle, configuration/blob handling, sink assignment orchestration, runtime processing dispatch.
- Important symbols/config:
  - `struct comp_data` private state accessed via `module_get_private_data`.
  - `crossover_prepare`, `crossover_process_audio_stream`, `crossover_set_config/get_config`, `crossover_reset/free/init`.
  - Coefficient init path: `crossover_init_coef_lr4` -> `crossover_init_coef_ch` -> `crossover_init_coef`.
  - Runtime function pointers: `cd->crossover_process`, `cd->crossover_split`.
  - Config checks: `crossover_validate_config`, `crossover_check_config`, `crossover_check_sink_assign`.
- Dependencies:
  - Module adapter and SOF component framework.
  - Data blob handler APIs.
  - IIR DF1 runtime (`iir_df1_4th` used via helpers).
  - IPC-specific hooks from `crossover_ipc3.c`/`crossover_ipc4.c`.
- Integration role:
  - Bridges static topology links and dynamic binary config blob.
  - Handles pass-through mode when no config blob is present.
  - Exposes module interface and optional LLEXT manifest.
- Risks:
  - Memory leak edge: `crossover_init_coef_lr4` allocates `coef` then `delay`; failure on second alloc returns without freeing first.
  - `crossover_process_audio_stream`: logs mismatch in assigned sinks but still processes; could hide routing errors.
  - `crossover_set_config/get_config` invoke `crossover_check_config` on raw fragment; IPC3 note indicates fragile reject behavior.
- Study notes:
  - Review error-unwind paths in coefficient setup/reset carefully.
  - Confirm sink index vs output order assumptions with IPC4 pin mapping logic.

## `sources/multimedia/sof/src/audio/crossover/crossover.h`
- Purpose: Internal API/types for crossover component and processing dispatch.
- Important symbols/config:
  - `CROSSOVER_LR4_NUM_BIQUADS`.
  - `struct comp_data`: channel states, IPC4 output-pin metadata, blob/config pointers, function pointers.
  - Function maps: `crossover_proc_fnmap`, `crossover_proc_fnmap_pass`, `crossover_split_fnmap`.
  - Inline selectors: `crossover_find_proc_func`, `crossover_find_proc_func_pass`.
- Dependencies: module interface types, IIR DF1 state, `crossover_common.h`, user config header.
- Integration role: Contract between core (`crossover.c`), generic processing (`crossover_generic.c`), and IPC-specific glue.
- Risks:
  - `crossover_free_config()` uses `rfree`; ownership model must match allocator used by blob/config lifecycle.
- Study notes: Diagram comments are key to understanding phase/branch topology for 2/3/4-way cases.

## `sources/multimedia/sof/src/audio/crossover/crossover.toml`
- Purpose: Module manifest template/config for topology generation and IPC4 runtime metadata.
- Important symbols/config:
  - Module name `XOVER`, UUID macro, `instance_count = "40"`.
  - `init_config = "1"` to require `base_cfg_ext` in IPC payload.
  - Pin and module config arrays (`pin`, `mod_cfg`) and scheduling caps.
- Dependencies: Preprocessor/macros in topology/rimage generation flow.
- Integration role: Declares module capabilities and pin schema consumed by kernel/firmware loader path.
- Risks:
  - Wrong `init_config` or pin declarations breaks IPC4 output pin index mapping at init.
- Study notes: Keep this aligned with `crossover_ipc4.c:crossover_init_output_pins()` assumptions (`1` input, bounded outputs).

## `sources/multimedia/sof/src/audio/crossover/crossover_generic.c`
- Purpose: Signal-processing implementation for 2/3/4-way split plus pass-through and format-specific frame handlers.
- Important symbols/config:
  - Split/merge primitives: `crossover_generic_lr4_split`, `crossover_generic_lr4_merge`.
  - Topology functions: `crossover_generic_split_2way/_3way/_4way`.
  - Format handlers: `crossover_s16_default`, `crossover_s24_default`, `crossover_s32_default`.
  - Dispatch maps: `crossover_proc_fnmap`, `crossover_proc_fnmap_pass`, `crossover_split_fnmap`.
- Dependencies:
  - Audio stream read/write helpers.
  - Fixed-point helpers (`Q_SHIFT_RND`, `sat_int16/24/32`).
  - Function pointers configured by `crossover_prepare`.
- Integration role: Executes per-frame/per-channel DSP after core routing/setup logic is done.
- Risks:
  - `crossover_s32_default` compacts active sinks then writes outputs by compacted index; if `bsinks` has gaps, output-band-to-sink mapping can shift relative to configured sink index.
  - VLA `int32_t out[num_sinks]` assumes small bounded `num_sinks`; currently safe by config limit, but sensitive to future max increase.
- Study notes:
  - 3-way path explicitly phase-aligns low branch via extra LR4 merge; this is crucial behavior to preserve in optimizations.
  - S16/S24 preserve index positions (skip null sinks), unlike S32 compacting behavior; compare for consistency.

## `sources/multimedia/sof/src/audio/crossover/crossover_ipc3.c`
- Purpose: IPC3-specific sink identity, config validation, and no-op params adaptation.
- Important symbols/config:
  - `crossover_get_sink_id()` returns `pipeline_id`.
  - `crossover_check_sink_assign()` validates uniqueness/match against `assign_sink`.
  - `crossover_check_config()` enforces `SOF_CTRL_CMD_BINARY`.
  - `crossover_params()` no-op for IPC3.
- Dependencies: IPC3 control struct layout and classic pipeline IDs.
- Integration role: Provides IPC3-compatible implementations for hooks declared in `crossover.h`.
- Risks:
  - TODO comment notes potential crash path when rejecting topology-embedded blob; indicates error-handling fragility.
- Study notes: IPC3 behavior is simpler than IPC4; assignment keyed by pipeline IDs rather than pin indices.

## `sources/multimedia/sof/src/audio/crossover/crossover_ipc4.c`
- Purpose: IPC4-specific output-pin discovery, sink assignment validation, and stream/buffer format propagation.
- Important symbols/config:
  - `crossover_init_output_pins()` reads `base_cfg_ext` pin formats and fills `cd->output_pin_index[]`.
  - Enforces `num_input_pins == 1` and output pin count <= max streams.
  - `crossover_check_sink_assign()` validates configured `assign_sink` against output pin indices.
  - `crossover_params()` maps IPC4 base config to stream params and updates buffer formats.
- Dependencies:
  - IPC4 base config structs and helpers (`ipc4_base_module_cfg_to_stream_params`, `ipc4_update_buffer_format`).
  - Requires manifest `init_config=1` path to include base_cfg_ext.
- Integration role: Critical glue enabling runtime pin-index-based routing in IPC4.
- Risks:
  - If init payload lacks expected extension, pin parsing assumptions fail early.
  - `crossover_check_config()` currently unconditional success; malformed control payloads are not screened here.
- Study notes: This file is the authoritative explanation for why `crossover.toml` sets `init_config = 1`.

## `sources/multimedia/sof/src/audio/crossover/crossover_user.h`
- Purpose: User/config ABI for crossover binary blob layout and semantic docs.
- Important symbols/config:
  - `SOF_CROSSOVER_MAX_SIZE` (1024).
  - `struct sof_crossover_config`: `size`, `num_sinks`, `assign_sink[]`, flexible `coef[]`.
  - Extensive comments define sink mapping and LR4 coefficient ordering.
- Dependencies: `user/eq.h` biquad definition and common crossover constants.
- Integration role: Shared contract between tuning tools/topology payload generation and firmware parser.
- Risks:
  - Comment says `num_sinks` can be `1=passthrough`, but runtime validator in `crossover.c` enforces minimum `2` when config exists; semantic mismatch can confuse tool authors.
- Study notes:
  - Treat passthrough as “no config blob” path in current implementation, not `num_sinks=1` config.
  - Coefficient order/format comments are essential for external tuning script correctness.

