# Research: sources/multimedia/sof/src/audio/dcblock/dcblock_generic.c

Source group: `group-025746-ca7bbb441b3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/audio/dcblock/CMakeLists.txt`
- Purpose: Builds the DC-block component sources and selects IPC-specific implementation.
- Important symbols/config: `CONFIG_COMP_DCBLOCK`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`.
- Dependencies: SOF build helpers like `add_local_sources`, optional `llext` subdir, app target dependency.
- Integration role: Switches between built-in vs loadable-extension path; always lists generic + HiFi variants, while compile-time macros inside C files choose active code.
- Risks/study notes: If IPC major config is unset/mismatched, neither `dcblock_ipc3.c` nor `dcblock_ipc4.c` is compiled.

### `sources/multimedia/sof/src/audio/dcblock/Kconfig`
- Purpose: Exposes DC-block component enablement and DSP optimization level selection.
- Important symbols/config: `COMP_DCBLOCK` (tristate), choice of `DCBLOCK_HIFI_MAX` / `DCBLOCK_HIFI_4` / `DCBLOCK_HIFI_3` / `DCBLOCK_HIFI_NONE`.
- Dependencies: `COMP_DCBLOCK` gates the HiFi choice menu.
- Integration role: Drives build-time inclusion and optimization macro paths used by `SOF_USE_HIFI(...)` / `SOF_USE_MIN_HIFI(...)`.
- Risks/study notes: “Max level available in toolchain” can vary by platform/toolchain, so behavior may differ across targets without code changes.

### `sources/multimedia/sof/src/audio/dcblock/README.md`
- Purpose: High-level architecture and configuration map for the DC blocker.
- Important symbols/config: Filter equation context, references to `Kconfig`, `CMakeLists.txt`, `dcblock.toml`, topology config, MATLAB tuning scripts.
- Dependencies: Ties runtime behavior to topology generation and coefficient blobs.
- Integration role: Documentation bridge from algorithm to IPC/topology packaging.
- Risks/study notes: Mentions files and generated artifacts not shown here; treat as orientation, not implementation authority.

### `sources/multimedia/sof/src/audio/dcblock/dcblock.c`
- Purpose: Core module lifecycle and runtime orchestration (init/prepare/process/config/reset/free).
- Important symbols/config: `dcblock_set_passthrough` (`R=ONE_Q2_30`), `dcblock_copy_coefficients`, `dcblock_find_func`, `dcblock_interface`, modular vs built-in registration blocks.
- Dependencies: module adapter APIs, blob handler (`comp_data_blob_handler_*`), IPC wrapper functions (`dcblock_get_ipc_config`, `dcblock_set_ipc_config`, `dcblock_params`).
- Integration role: Connects topology/module framework to format-specific processing functions and per-channel coefficient/state storage.
- Risks/study notes: `dcblock_copy_coefficients` copies fixed-size coefficient array without local `data_size >= sizeof(R_coeffs)` check; safety likely delegated to blob framework but worth verifying.

### `sources/multimedia/sof/src/audio/dcblock/dcblock.h`
- Purpose: Shared types, function contracts, and processing-function dispatch map.
- Important symbols/config: `struct dcblock_state`, `struct comp_data`, `dcblock_func`, `dcblock_fnmap`, `dcblock_find_func`.
- Dependencies: SOF IPC frame enums, module interface/base types, platform channel limit (`PLATFORM_MAX_CHANNELS`).
- Integration role: Common ABI between core module, IPC adapters, and generic/HiFi backends.
- Risks/study notes: Channel-state arrays are bounded by `PLATFORM_MAX_CHANNELS`; callers must ensure runtime channel count does not exceed this.

### `sources/multimedia/sof/src/audio/dcblock/dcblock.toml`
- Purpose: Module descriptor for topology/firmware packaging.
- Important symbols/config: `name="DCBLOCK"`, `uuid`, `instance_count="40"`, `module_type="9"`, `pin=[...]`, `mod_cfg=[...]`, `load_type`.
- Dependencies: Preprocessor-style macros (`LOAD_TYPE`, `UUIDREG_STR_DCBLOCK`, `__COUNTER__`) in generation pipeline.
- Integration role: Declares scheduling, pin formats, and memory/CPS defaults consumed by IPC/module loader path.
- Risks/study notes: Magic numeric fields (`0xfeef`, `0x45ff`, etc.) require external schema knowledge to validate.

### `sources/multimedia/sof/src/audio/dcblock/dcblock_generic.c`
- Purpose: Portable scalar fixed-point DC-block implementation for S16/S24/S32.
- Important symbols/config: `dcblock_generic()` implements `y[n]=x[n]-x[n-1]+R*y[n-1]` in Q formats; per-format wrappers; exported `dcblock_fnmap`.
- Dependencies: format helpers (`audio_stream_*`), saturation/shift macros (`Q_SHIFT_RND`, `sat_int*`), `SOF_USE_HIFI(NONE, DCBLOCK)`.
- Integration role: Fallback/non-HiFi backend chosen through dispatch map.
- Risks/study notes: Assumes channel count fits preallocated state arrays; performance is lower than HiFi paths but logic is straightforward reference behavior.

### `sources/multimedia/sof/src/audio/dcblock/dcblock_hifi3.c`
- Purpose: Xtensa HiFi3-optimized backend using vector/intrinsic operations.
- Important symbols/config: `dcblock_cal`, circular setup for source (`AE_SETCBEGIN0/END0`), per-format accelerated loops, exported `dcblock_fnmap`.
- Dependencies: `xt_hifi3.h`, SOF stream APIs, `SOF_USE_HIFI(3, DCBLOCK)`.
- Integration role: Architecture-tuned implementation selected at compile time and then via frame-format dispatch.
- Risks/study notes: Correctness depends on circular-buffer register setup semantics; source uses HW circular addressing while sink wrapping is managed in software chunks.

### `sources/multimedia/sof/src/audio/dcblock/dcblock_hifi4.c`
- Purpose: Xtensa HiFi4-optimized backend with circular addressing for both source and sink.
- Important symbols/config: `dcblock_set_circular(source, sink)`, `AE_S16_0_XC1` / `AE_S32_L_XC1` sink writes, `SOF_USE_MIN_HIFI(4, DCBLOCK)`.
- Dependencies: `xt_hifi4.h`, SOF stream APIs, frame-format feature flags.
- Integration role: Higher-capability DSP path; same algorithm/state model as generic/HiFi3.
- Risks/study notes: Heavy hardware-intrinsic dependence reduces portability; frame loop assumes stable circular buffer metadata for the full call.

### `sources/multimedia/sof/src/audio/dcblock/dcblock_ipc3.c`
- Purpose: IPC3-specific config/get/set glue for coefficient blob handling.
- Important symbols/config: Validates `cdata->cmd == SOF_CTRL_CMD_BINARY`, then `comp_data_blob_get_cmd` / `comp_data_blob_set`; `dcblock_params` is empty.
- Dependencies: IPC3 control struct, blob framework, module private data.
- Integration role: Enforces IPC3 command type and delegates storage/fragment assembly to common blob handler.
- Risks/study notes: No stream-format parameter adaptation here; relies on broader IPC3 pipeline setup conventions.

### `sources/multimedia/sof/src/audio/dcblock/dcblock_ipc4.c`
- Purpose: IPC4-specific config glue plus runtime stream/buffer parameter propagation.
- Important symbols/config: `ipc4_base_module_cfg_to_stream_params`, `component_set_nearest_period_frames`, `ipc4_update_buffer_format`.
- Dependencies: IPC4 base-config helpers, buffer discovery (`comp_dev_get_first_data_*`), blob framework.
- Integration role: Applies IPC4 base config to module stream params and both connected buffers during prepare path.
- Risks/study notes: `dcblock_params` assumes source/sink buffers are connected (commented contract); missing validation here means caller ordering is critical.

