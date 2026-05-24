# Research: sources/multimedia/sof/src/audio/nxp/CMakeLists.txt

Source group: `group-025786-9c91f2e14a1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/sof/src/audio/nxp/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/nxp/CMakeLists.txt)
- **Purpose**: Build-gates the NXP EAP module and selects either proprietary static library linkage or local stub linkage.
- **Important symbols/configuration**:
  - `CONFIG_COMP_NXP_EAP`: top-level enable switch.
  - `CONFIG_COMP_NXP_EAP_STUB`: toggles stub (`eap_stub.c`) vs real blob (`libEAP16_3_0_13_FP1_RT600.a`).
  - Adds include dirs: `${sof_top_dir}/eap_sdk`, `${sof_top_dir}/third_party`.
- **Dependencies**: Zephyr build macros (`zephyr_library_sources`, `zephyr_library_import`), external archive at fixed SDK path.
- **Integration role**: Connects SOF module wrapper `eap.c` to NXP SDK headers/libs for final firmware image.
- **Risks**:
  - Hardcoded archive filename/version/platform (`RT600`) is fragile across SDK updates/targets.
  - If SDK tree is missing, build breaks at link/import stage.
- **Study notes**: Check board/SoC-specific variants of EAP archive naming before enabling broadly.

### [sources/multimedia/sof/src/audio/nxp/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/nxp/Kconfig)
- **Purpose**: Exposes NXP EAP feature flags to firmware configuration.
- **Important symbols/configuration**:
  - `COMP_NXP_EAP` (`tristate`): enables NXP Essential Audio Processing component.
  - `COMP_NXP_EAP_STUB` (`tristate`, `depends on COMP_NXP_EAP`): enables stubbed library API.
- **Dependencies**: Kconfig dependency chain only; build behavior resolved in CMake.
- **Integration role**: User-facing config entrypoint controlling whether NXP EAP is compiled and how it links.
- **Risks**:
  - `tristate` can introduce module/built-in combinatorics; ensure expected SOF build mode is covered.
- **Study notes**: Verify default values/selection paths in higher-level Kconfig menus to avoid accidental enablement.

### [sources/multimedia/sof/src/audio/nxp/README.md](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/nxp/README.md)
- **Purpose**: Brief architecture note for NXP-specific audio components.
- **Important symbols/configuration**: Documents `COMP_NXP_EAP`, `COMP_NXP_EAP_STUB`, and wrapper-vs-blob link model.
- **Dependencies**: Descriptive only; reflects Kconfig/CMake behavior.
- **Integration role**: Onboarding context for maintainers working on proprietary NXP EAP integration.
- **Risks**:
  - Can drift from actual SDK version/path and runtime behavior if not maintained with code changes.
- **Study notes**: Keep synced with exact library filename and supported preset/control model in `eap.c`.

### [sources/multimedia/sof/src/audio/nxp/eap.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/nxp/eap.c)
- **Purpose**: SOF processing module adapter wrapping NXP LVM/EAP APIs (init, prepare, process, config, reset/free).
- **Important symbols/configuration**:
  - Data structs: `nxp_eap_data`, preset table `nxp_eap_effect_presets[]`.
  - Lifecycle hooks: `nxp_eap_init/prepare/process/set_config/get_config/reset/free`.
  - Constant: `NXP_EAP_DEFAULT_MAX_BLOCK_SIZE` (480 bytes).
  - Registration: `DECLARE_MODULE_ADAPTER(...)`, `SOF_MODULE_INIT(...)`.
- **Dependencies**:
  - SOF module framework (`processing_module`, module adapter APIs, buffer abstractions).
  - NXP EAP/LVM headers and preset definitions (`EAP16.h`, `EAP_Parameter_presets.h`).
  - LVM functions: `LVM_GetVersionInfo`, `LVM_GetMemoryTable`, `LVM_GetInstanceHandle`, `LVM_Process`, `LVM_SetControlParameters`.
- **Integration role**:
  - Bridges SOF stream buffers into LVM block processing.
  - Applies effect presets via IPC control (`chanv[0].value` index).
- **Risks**:
  - **Bounds bug**: `index` is signed; only upper-bound checked. Negative values can index `nxp_eap_effect_presets` out of bounds.
  - **Time calculation mismatch**: `audio_time_ms += avail / (sample_rate/1000)` uses byte count vs sample-rate units; likely missing frame-byte normalization.
  - **Format assumptions**: processes as `LVM_INT16`; no explicit validation that stream format is 16-bit PCM.
  - **Config surface incomplete**: binary config path unsupported; `get_config` returns success with no payload.
  - **Fixed block size**: constant 480 may not align with all pipeline frame sizes/latency goals.
- **Study notes**:
  - Trace expected units for `LVM_Process(...NumSamples, AudioTime)` against SDK docs.
  - Validate control IPC schema for safe preset selection and reject negative indices explicitly.

### [sources/multimedia/sof/src/audio/nxp/eap_stub.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/audio/nxp/eap_stub.c)
- **Purpose**: Stub implementation of EAP/LVM API symbols for builds without proprietary runtime library behavior.
- **Important symbols/configuration**:
  - Stubs for `LVM_GetVersionInfo`, `LVM_GetInstanceHandle`, `LVM_GetMemoryTable`, `LVM_Process`, `LVM_SetControlParameters`, all returning `LVM_SUCCESS`.
- **Dependencies**: Same public headers as real library (`eap_lib_defines.h`, `EAP16.h`).
- **Integration role**: Satisfies linker when `CONFIG_COMP_NXP_EAP_STUB` is enabled.
- **Risks**:
  - Output parameters are not populated; caller may read uninitialized fields (notably version info and memory table sizing).
  - Returning success unconditionally can hide integration failures in tests.
- **Study notes**:
  - For safe testability, stubs should minimally initialize required out-params (version strings, memory region sizes, handles).

