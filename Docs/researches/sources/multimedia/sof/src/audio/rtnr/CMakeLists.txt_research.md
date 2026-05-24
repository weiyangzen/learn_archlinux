# Research: sources/multimedia/sof/src/audio/rtnr/CMakeLists.txt

Source group: `group-025789-5c6ded905643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/rtnr/CMakeLists.txt`
- **Purpose**: Build wiring for RTNR component across Zephyr vs non-Zephyr builds, with optional loadable extension path.
- **Important symbols/config**:
  - `CONFIG_COMP_RTNR == "m"` and `CONFIG_LLEXT`: routes to `llext` subdir build and returns early.
  - `CONFIG_COMP_RTNR_STUB`: conditionally includes `rtnr_stub.c`.
  - `is_zephyr(zephyr)`: selects Zephyr-native source registration vs local SOF library source registration.
- **Dependencies**:
  - Build system helpers: `is_zephyr`, `zephyr_library_sources`, `add_local_sources`.
  - Optional target dependency: `add_dependencies(app rtnr)` in module/llext mode.
- **Integration role**: Controls whether RTNR is statically built into firmware image, built as llext module, or replaced with stub implementation for CI/testing.
- **Risks**:
  - Early `return()` in llext branch means later source registration is skipped by design; mis-set configs can silently produce different artifact type.
  - Stub toggling can mask real library/runtime behavior.
- **Study notes**: Confirm expected artifact mode (`built-in` vs `module`) when debugging missing symbols or behavior mismatches.

## `sources/multimedia/sof/src/audio/rtnr/Kconfig`
- **Purpose**: Declares RTNR feature flags and testing stub toggle.
- **Important symbols/config**:
  - `COMP_RTNR` (`tristate`): enables Realtek RTNR component and selects `COMP_BLOB`.
  - `COMP_RTNR_STUB` (`bool`): test/CI stub path; depends on `COMP_RTNR`; auto-selected if `COMP_STUBS`.
- **Dependencies**:
  - Requires blob infrastructure (`COMP_BLOB`).
  - Real implementation depends on proprietary Realtek static libs (documented in help text).
- **Integration role**: Entry point for enabling component in build configs and for substituting external binary dependency with stubbed API.
- **Risks**:
  - Proprietary lib dependency can block reproducible/open builds.
  - `tristate` (`m`) interacts with llext path; misconfiguration can produce unresolved runtime expectations.
- **Study notes**: Track which CI/build profiles set `COMP_RTNR_STUB`, since behavior becomes passthrough-like and may hide DSP issues.

## `sources/multimedia/sof/src/audio/rtnr/README.md`
- **Purpose**: High-level component overview and pointer doc for config/build files.
- **Important symbols/config**:
  - Mentions `COMP_RTNR`, `COMP_RTNR_STUB`, `rtnr.toml`, and llext handling.
- **Dependencies**:
  - References proprietary Realtek libraries.
- **Integration role**: Orientation doc connecting Kconfig, CMake, and topology/module metadata.
- **Risks**:
  - Some phrasing is broad (“gracefully falls back...”) and not normative; source files remain authoritative.
- **Study notes**: Use as map only; validate operational claims against `rtnr.c` and build logic.

## `sources/multimedia/sof/src/audio/rtnr/rtnr.c`
- **Purpose**: Full RTNR processing module implementation (lifecycle, config IPC, format dispatch, processing loop, module registration).
- **Important symbols/config**:
  - Data/config IDs: `SOF_RTNR_CONFIG`, `SOF_RTNR_DATA`, `RTNR_DATA_ID_PRESET`.
  - Format dispatch table: `rtnr_fnmap[]` mapping IPC frame format to `RTKMA_API_*_Default`.
  - Runtime gates:
    - Valid sample rates: `16000` or `48000`.
    - `cd->process_enable` switch for process vs passthrough.
    - `cd->reconfigure` controls lazy blob apply.
  - IPC split:
    - IPC3: command-based (`SOF_CTRL_CMD_BINARY`, `SOF_CTRL_CMD_SWITCH`).
    - IPC4: param-id-based (`SOF_IPC4_SWITCH_CONTROL_PARAM_ID`, `SOF_RTNR_CONFIG`, `SOF_RTNR_DATA`).
  - Module registration:
    - `CONFIG_COMP_RTNR_MODULE`: llext manifest path.
    - else static adapter registration.
- **Dependencies**:
  - SOF module adapter/audio stream/blob/control infrastructure.
  - Realtek API from `RTK_MA_API.h` (`Context_Create`, `Set`, `Prepare`, `Process`, format-default functions).
  - Optional IPC4 buffer format helpers.
- **Integration role**:
  - Bridges SOF buffer model to RTK stream model via `rtnr_copy_from_sof_stream` / `rtnr_copy_to_sof_stream`.
  - Applies control blobs and switch state from host controls.
  - Executes per-period DSP processing and updates buffer positions.
- **Risks**:
  - Heavy dependency on external binary semantics; internal validation is limited to size/rate/basic state checks.
  - Blob timing assumptions rely on non-concurrent command/prepare/copy path (explicitly documented).
  - `rtnr_get_config()` is unsupported for IPC4.
  - Mis-set frame format or unsupported format leads to prepare failure (`No suitable processing function found`).
- **Study notes**:
  - Key debugging path: `rtnr_prepare()` -> `rtnr_check_config_validity()` -> `rtnr_find_func()` -> `RTKMA_API_Prepare()` -> `rtnr_reconfigure()`.
  - For “effect not applied” issues, inspect `cd->reconfigure`, blob arrival, and `RTKMA_API_Set` invocation.

## `sources/multimedia/sof/src/audio/rtnr/rtnr.toml`
- **Purpose**: Topology/module manifest-style definition for RTNR module instance metadata and pin/mod cfg defaults.
- **Important symbols/config**:
  - Module identity: `name = "RTNR"`, `uuid = UUIDREG_STR_RTNR`, `module_type = "9"`.
  - Scheduling/resource fields: `affinity_mask`, `instance_count = "40"`, `sched_caps`.
  - I/O pin descriptor array and `mod_cfg` values (`IS_BYTES`, CPS/IBS/OBS-related slots per comment).
  - `LOAD_TYPE` macro default `"0"` allows external override.
- **Dependencies**:
  - Consumed by topology/build tooling that expands these entries into firmware/module descriptors.
- **Integration role**: Declares how RTNR should be instantiated and connected in topology-level configuration.
- **Risks**:
  - Encoded numeric fields (`0xfeef`, `0x45ff`, etc.) are opaque here; easy to mis-edit without format schema context.
  - `instance_count`/buffer sizing mismatches can create resource pressure or scheduling issues.
- **Study notes**: Cross-check these values with platform topology conventions before tuning performance or memory behavior.

## `sources/multimedia/sof/src/audio/rtnr/rtnr_stub.c`
- **Purpose**: Stub implementation of Realtek RTK API for builds/tests where proprietary library is unavailable.
- **Important symbols/config**:
  - Stubs `RTKMA_API_*` entrypoints expected by `rtnr.c`.
  - `RTNR_STUB_CONTEXT_SIZE` allocates dummy context to satisfy non-NULL create checks.
  - `RTKMA_API_S16/S24/S32_Default`: copy input to output (no NR/NS effect).
  - `First_Copy`, `Process`, `Prepare`, `Set`, `Parameter_Size`: no-op/zero-return behavior.
- **Dependencies**:
  - Uses SOF `audio_stream` copy helpers and `rtnr_copy_to/from_sof_stream` helpers (declared in RTK header path used by RTNR integration).
  - Memory allocation via `rzalloc`/`rfree`.
- **Integration role**: Preserves control flow and ABI surface so RTNR component can compile/run in CI while functionally acting as passthrough.
- **Risks**:
  - Functional tests may pass while real DSP behavior/regressions remain undetected.
  - No-op parameter handling can hide control-propagation problems until real library integration.
- **Study notes**: Treat stub-enabled results as plumbing validation only (lifecycle, buffer flow, control calls), not algorithm/performance validation.

