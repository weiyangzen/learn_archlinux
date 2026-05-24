# Research: sources/multimedia/sof/src/audio/module_adapter/module_adapter_ipc3.c

Source group: `group-025772-5e73c5c7642d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/module_adapter/CMakeLists.txt`
- **Purpose**: Build wiring for module-adapter core + optional third-party codecs/effects across IPC3/IPC4 and Zephyr/non-Zephyr builds.
- **Important symbols/config**:
  - IPC split: `CONFIG_IPC_MAJOR_3` vs `CONFIG_IPC_MAJOR_4` selects `module_adapter_ipc3.c` or `module_adapter_ipc4.c`.
  - Feature gates: `CONFIG_CADENCE_CODEC*`, `CONFIG_COMP_DOLBY_DAX_AUDIO_PROCESSING*`, `CONFIG_WAVES_CODEC*`, `CONFIG_INTEL_MODULES`, `CONFIG_LIBRARY_MANAGER`, `CONFIG_SOF_USERSPACE_PROXY`.
  - Shared-lib path switch: `CONFIG_COMP_MODULE_SHARED_LIBRARY_BUILD`.
- **Dependencies**:
  - Prebuilt libs via `zephyr_library_import` / `sof_add_static_library` (e.g., Cadence codec libs, `libdax.a`, `libMaxxChrome.a`).
  - Zephyr extension flow with `CONFIG_LLEXT` for module-style builds (`add_subdirectory(.../llext)`).
- **Integration role**: Central composition point that maps Kconfig feature selections to concrete source/link inputs for SOF module adapter and vendor modules.
- **Risks**:
  - Heavy reliance on externally provided binary paths (`*_LIB` strings); misconfiguration fails link late.
  - Divergent Zephyr vs non-Zephyr paths increase behavior drift risk.
  - Tristate + LLEXT conditions (`STREQUAL "m"`) are easy to misread/mis-set.
- **Study notes**: Keep a matrix of `{IPC major} x {Zephyr/non-Zephyr} x {static vs llext}`; most build issues here are conditional-path mismatches.

## `sources/multimedia/sof/src/audio/module_adapter/Kconfig`
- **Purpose**: Declares module-adapter feature surface under `menu "Processing modules"` (visible when `COMP_MODULE_ADAPTER`).
- **Important symbols/config**:
  - Memory API tuning: `MODULE_MEMORY_API_CONTAINER_CHUNK_SIZE`, `MODULE_MEMORY_API_DEBUG`.
  - Codec toggles + library name strings for Cadence variants (`*_LIB`).
  - Third-party modules: `COMP_DOLBY_DAX_AUDIO_PROCESSING` (+ mock), `WAVES_CODEC` (+ stub), `PASSTHROUGH_CODEC`.
  - Intel path: `INTEL_MODULES` depends on `LIBRARY_MANAGER`.
- **Dependencies**:
  - Multiple options require external binary artifacts specified by string config.
  - `WAVES_CODEC_STUB` and Dolby mock provide CI/test fallback when proprietary libs unavailable.
- **Integration role**: Policy/control plane consumed by CMake and adapter code to include code paths, link libraries, and safety/debug checks.
- **Risks**:
  - Library-name strings are unchecked until build/link stage.
  - Tristate modules (`"m"`) interact with Zephyr LLEXT; incorrect expectations can break deployment model.
- **Study notes**: Read with CMake side-by-side; many symbols are purely build-time selectors, not runtime toggles.

## `sources/multimedia/sof/src/audio/module_adapter/README.md`
- **Purpose**: Architectural guide for Module Adapter lifecycle, bind/prepare flow, LL vs DP execution model, and memory sandboxing rationale.
- **Important content**:
  - Maps SOF component ops (`comp_new/free/trigger/copy`) to external module ops (`init/free/reset/process`).
  - Documents DP thread path vs synchronous LL path.
  - Explains dedicated module heap/vregion and teardown leak-pruning intent.
- **Dependencies**: Conceptually references IPC4 pipeline behavior, Zephyr DP threading, and external DSP module APIs.
- **Integration role**: Orientation doc connecting code organization (`module_adapter*.c`, Kconfig, CMake) to runtime behavior.
- **Risks**:
  - Mermaid diagrams and prose can drift from implementation details over time.
- **Study notes**: Treat as high-level mental model; confirm edge-case behavior in `module_adapter.c` and IPC-specific files.

## `sources/multimedia/sof/src/audio/module_adapter/module_adapter.c`
- **Purpose**: Core module-adapter runtime implementation: allocation/lifecycle, prepare/reset/free, processing dispatch, copy paths, trigger handling, endpoint passthrough ops.
- **Important symbols/configuration**:
  - Creation: `module_adapter_new[_ext]`, `module_adapter_mem_alloc/free`, DP heap via `module_adapter_dp_heap_new`.
  - Processing mode dispatch: `IS_PROCESSING_MODE_*` to audio-stream/raw-data/sink-source paths.
  - DP scheduling hooks under `CONFIG_ZEPHYR_DP_SCHEDULER` and optional pipeline 2.0 bridge under `CONFIG_PIPELINE_2_0`.
  - IPC4-specific setup guarded by `CONFIG_IPC_MAJOR_4` (ext init decode usage, base params, period frames).
- **Dependencies**:
  - SOF component/buffer/pipeline APIs, source/sink APIs, vregion allocator, scheduler APIs, IPC4 helpers.
  - Adapter interface callbacks from driver (`module_interface` + endpoint ops).
- **Integration role**: The central adapter engine shared by IPC3/IPC4, with IPC-specific helpers delegated to `module_adapter_ipc3.c` / `module_adapter_ipc4.c`.
- **Risks**:
  - Complex memory ownership across heap/vregion + DP thread lifecycle; error paths are non-trivial.
  - Accounting/order issues to verify: some counters are updated after fields may be reset.
  - `generate_zeroes()` advances write position without explicit zero-write, relying on buffer state assumptions.
  - Multi-path behavior (LL/DP, raw/audio/sink-source, HOST/DAI special case) raises regression surface.
- **Study notes**: Trace one mode end-to-end (prepare→copy→reset→free) before jumping across modes; this file is easiest understood by mode-based reading.

## `sources/multimedia/sof/src/audio/module_adapter/module_adapter_ipc3.c`
- **Purpose**: IPC3-specific adapter glue: init-data extraction by component type, state handling rules, control command/set-get plumbing, sink/source prepare.
- **Important symbols/configuration**:
  - `module_adapter_init_data()` parses IPC3 component configs and loads via `module_load_config`.
  - `module_adapter_set_state()` has multi-source special logic to avoid premature stop/start.
  - `module_adapter_cmd()` handles `COMP_CMD_{SET,GET}_{DATA,VALUE}` and binary fragment handling via `module_adapter_get_set_params()`.
- **Dependencies**:
  - IPC3 control struct semantics (`sof_ipc_ctrl_data`, ABI checks).
  - `module_interface` callbacks `set_configuration`/`get_configuration`.
- **Integration role**: Supplies IPC3 semantics expected by generic `module_adapter.c` lifecycle/processing code.
- **Risks**:
  - `module_adapter_get_set_params()` uses a function-static `size`; fragile if command handling ever becomes concurrent.
  - Comments acknowledge state-check race assumptions rely on serialized IPC behavior.
- **Study notes**: Focus on control-message fragmentation behavior and multi-source state gating; these differ most from IPC4.

## `sources/multimedia/sof/src/audio/module_adapter/module_adapter_ipc4.c`
- **Purpose**: IPC4-specific adapter glue: extended init payload decode, base config/pin format ingestion, large-config fragmentation, bind/unbind pin-param handling, attributes.
- **Important symbols/configuration**:
  - `module_ext_init_decode()` parses ext-init object stream (`DP_DATA`, `MODULE_DATA`) with bounds checks and consumes parsed bytes from `spec`.
  - `module_adapter_init_data()` validates mailbox-sized config, copies base cfg, optionally allocates pin format arrays.
  - `module_set_large_config()` / `module_get_large_config()` translate IPC block flags into fragment semantics.
  - `module_adapter_bind()` updates source buffer params per destination queue/pin format before binding.
- **Dependencies**:
  - IPC4 structs/constants (`ipc4_*`, mailbox size limits, queue limits).
  - Adapter interface config callbacks and SOF buffer parameter conversion helpers.
- **Integration role**: Implements IPC4 contract around configuration framing, pin formats, and runtime bind behavior, while reusing generic processing core.
- **Risks**:
  - Ext-init parsing correctness is critical; malformed payload handling must remain strict.
  - Pin-format allocation and queue-id mapping must stay consistent with topology IDs.
  - Fallback to legacy init data when ext module data missing can mask host/module mismatches.
- **Study notes**: Most valuable deep-dive areas are ext-init object walking and bind-time buffer format updates, since they drive interoperability and subtle runtime bugs.

