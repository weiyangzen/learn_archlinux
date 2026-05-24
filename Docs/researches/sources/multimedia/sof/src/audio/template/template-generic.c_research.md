# Research: sources/multimedia/sof/src/audio/template/template-generic.c

Source group: `group-025817-9aec09dd2078`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/template/CMakeLists.txt`
- Purpose: Build wiring for the template audio component, with split path for built-in vs loadable-extension (`llext`) builds.
- Important symbols/configuration: `CONFIG_COMP_TEMPLATE`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`; sources selected are `template.c`, `template-generic.c`, plus IPC-specific file.
- Dependencies: SOF build macros (`add_local_sources`, `add_subdirectory`, `add_dependencies`) and Zephyr/CMake config variables.
- Integration role: Decides whether template is compiled into `sof` image or built as extension target (`template` via `llext` subdir).
- Risks: If neither IPC major flag is set, control-plane source won’t be added; if config combinations are inconsistent, build may succeed with missing runtime behavior.
- Study notes: Check sibling `llext/` folder and top-level config defaults to confirm when this component is static vs module.

## `sources/multimedia/sof/src/audio/template/Kconfig`
- Purpose: Exposes template component as a selectable build option.
- Important symbols/configuration: `COMP_TEMPLATE` is `tristate`, default `y`; help text states it is an example/placeholder component with channel swap/reverse behavior.
- Dependencies: Kconfig system only; no explicit `depends on` in this snippet.
- Integration role: Primary user-facing toggle that enables/disables template component build paths.
- Risks: Default `y` may include demo component unintentionally in production images unless overridden.
- Study notes: Trace where `COMP_TEMPLATE` maps to module/static symbols (`*_MODULE`) in broader SOF Kconfig.

## `sources/multimedia/sof/src/audio/template/README.md`
- Purpose: Human-oriented architectural summary of the template component directory.
- Important symbols/configuration: Mentions `COMP_TEMPLATE`, IPC-specific sources, `template.toml`, UUID binding, and topology registration (`template_comp` effect widget).
- Dependencies: References topology include file and UUID registry entries outside this directory.
- Integration role: Connects code, build config, manifest, and topology-level component registration.
- Risks: Documentation can drift; e.g., “Generates a Zephyr llext by default” depends on current config logic, not always true.
- Study notes: Use as map, then verify each claim against `CMakeLists`, `template.toml`, and topology files.

## `sources/multimedia/sof/src/audio/template/template-generic.c`
- Purpose: Format-specific PCM processing implementation for channel reordering.
- Important symbols/configuration: `template_s16`, `template_s32`, `template_proc_fnmap`, `template_find_proc_func`; compile guards `CONFIG_FORMAT_S16LE/S24LE/S32LE`.
- Dependencies: Module adapter API, source/sink APIs, circular-buffer access helpers (`source_get_data_*`, `sink_get_buffer_*`, `source_release_data`, `sink_commit_buffer`).
- Integration role: Provides DSP “work” function chosen at prepare-time by source frame format.
- Risks: Assumes `cd->channel_map` and `cd->channels` are valid; frame-step loops depend on channel count integrity; unsupported formats return `NULL` and fail prepare.
- Study notes: Key logic is wrap-safe chunk processing in circular buffers and per-frame channel remap (`y[ch] = x[channel_map[ch]]` conceptually).

## `sources/multimedia/sof/src/audio/template/template-ipc3.c`
- Purpose: IPC3 control handler for runtime config get/set.
- Important symbols/configuration: `template_set_config`, `template_get_config`; supports only `SOF_CTRL_CMD_SWITCH` with `index==0` and `num_elems==1`.
- Dependencies: IPC3 control payload struct `sof_ipc_ctrl_data`, module private data access, component logging/error paths.
- Integration role: Bridges ALSA/topology control messages to `cd->enable` state used by processing path.
- Risks: No fragment/size validation here beyond command fields; enum/binary controls hard-rejected.
- Study notes: This file is control-plane only; data-plane processing is elsewhere.

## `sources/multimedia/sof/src/audio/template/template-ipc4.c`
- Purpose: IPC4 variant of runtime control handling.
- Important symbols/configuration: `template_set_config` switches on `param_id`; supports `SOF_IPC4_SWITCH_CONTROL_PARAM_ID` (`id==0`, `num_elems==1`); `template_get_config` is stub returning `0`.
- Dependencies: IPC4 payload type `sof_ipc4_control_msg_payload`, shared module/component APIs.
- Integration role: IPC4 control-plane adapter for same `cd->enable` toggle.
- Risks: `get_config` effectively no-op; unsupported enum/bytes controls return `-EINVAL`; same limited validation scope as IPC3 path.
- Study notes: Behavior parity with IPC3 is intentional for set path, but not for get path.

## `sources/multimedia/sof/src/audio/template/template.c`
- Purpose: Main module lifecycle and runtime flow (`init/prepare/process/reset/free`) plus registration for module vs built-in modes.
- Important symbols/configuration: `SOF_DEFINE_REG_UUID(template)`, `template_interface`, `CONFIG_COMP_TEMPLATE_MODULE`, `SOF_LLEXT_MODULE_MANIFEST`, `DECLARE_MODULE_ADAPTER`.
- Dependencies: Generic module adapter framework, source/sink utility APIs, config handlers declared in `template.h`.
- Integration role: Orchestrates component instance state, selects format-specific processor in prepare, dispatches processing or passthrough based on `cd->enable`.
- Risks: `process` assumes `sources[0]/sinks[0]` valid and format already prepared; `reset` zeroes full state requiring re-prepare before processing.
- Study notes: Fast-path decision is simple: enabled => remap via function pointer; disabled => direct copy.

## `sources/multimedia/sof/src/audio/template/template.h`
- Purpose: Shared interface/contracts for template component internals.
- Important symbols/configuration: `template_func` typedef, `template_comp_data`, `template_proc_fnmap`, declarations of `template_find_proc_func`, `template_set_config`, `template_get_config`.
- Dependencies: `generic.h` for module/framework types, SOF frame enum, platform channel limit (`PLATFORM_MAX_CHANNELS`).
- Integration role: Defines cross-file ABI between lifecycle code, format processors, and IPC handlers.
- Risks: `channel_map` fixed to platform max; correctness depends on runtime channel count not exceeding limits enforced elsewhere.
- Study notes: `template_comp_data` is central state object; map it when reading call flow.

## `sources/multimedia/sof/src/audio/template/template.toml`
- Purpose: Module manifest/config template entry for topology/module generation tooling.
- Important symbols/configuration: `module.entry` with `name="TEMPLATE"`, `uuid=UUIDREG_STR_TEMPLATE`, `instance_count="40"`, `module_type="9"`, pins, and `mod_cfg`; `LOAD_TYPE` macro fallback to `"0"`.
- Dependencies: UUID registry macro resolution, preprocessor-like expansion in topology build pipeline, consumer of TOML schema.
- Integration role: Advertises module capabilities/limits for firmware/module loading and pipeline construction.
- Risks: Hard-coded capacities (`instance_count`, buffer/processing params) may not match deployment needs; opaque numeric fields require schema validation.
- Study notes: Cross-check these values against manifest usage in `template.c` and topology component definitions to ensure consistency.

