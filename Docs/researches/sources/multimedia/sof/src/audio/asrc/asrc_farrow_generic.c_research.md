# Research: sources/multimedia/sof/src/audio/asrc/asrc_farrow_generic.c

Source group: `group-025733-eec0da6cf47c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/audio/asrc/CMakeLists.txt`
- **Purpose:** Build wiring for ASRC sources and IPC-specific glue.
- **Important symbols/config:** `CONFIG_COMP_ASRC`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`.
- **Dependencies:** Adds core files (`asrc.c`, `asrc_farrow*.c`) and exactly one IPC adapter (`asrc_ipc3.c` or `asrc_ipc4.c`).
- **Integration role:** If built modular (`CONFIG_COMP_ASRC=="m"` + `CONFIG_LLEXT`), routes to `llext` subdir, adds `asrc` dependency to `app`, and returns early.
- **Risks/study notes:** IPC3/IPC4 selection is mutually exclusive here; mis-set IPC major means missing symbols at link time.

## `sources/multimedia/sof/src/audio/asrc/Kconfig`
- **Purpose:** Feature gate and footprint tuning for ASRC and its supported downsampling ratios.
- **Important symbols/config:** `COMP_ASRC` (tristate), `COMP_ASRC_DOWNSAMPLING_FULL` vs `COMP_ASRC_DOWNSAMPLING_CUSTOM`, per-ratio `ASRC_SUPPORT_CONVERSION_*`.
- **Dependencies:** Pulls `Kconfig.simd`; compile-time ratio flags drive coefficient inclusion in `asrc_farrow.c`.
- **Integration role:** Controls which conversion coefficient tables are compiled, with major RAM impact (default “full” ~18 kB; per-ratio ~1.5–2.1 kB).
- **Risks/study notes:** Unsupported runtime ratio returns errors in filter init; custom trimming must match real topology rates to avoid failures.

## `sources/multimedia/sof/src/audio/asrc/Kconfig.simd`
- **Purpose:** Choose ASRC SIMD optimization level.
- **Important symbols/config:** `ASRC_HIFI_MAX`, `ASRC_HIFI_5`, `ASRC_HIFI_4`, `ASRC_HIFI_3`, `ASRC_HIFI_NONE`.
- **Dependencies:** Consumed by `SOF_USE_HIFI(...)` / `SOF_USE_MIN_HIFI(...)` guards in implementation files.
- **Integration role:** Selects generic C vs Xtensa HiFi3/4/5 backends for FIR and impulse-response routines.
- **Risks/study notes:** Forcing an ISA level mismatched to toolchain/target can break build or produce wrong codegen; `ASRC_HIFI_MAX` is safest default.

## `sources/multimedia/sof/src/audio/asrc/README.md`
- **Purpose:** High-level architecture and config map for ASRC directory.
- **Important symbols/config:** Mentions `Kconfig`, `CMakeLists.txt`, `asrc.toml`, topology `asrc.conf`, UUID.
- **Dependencies:** Documentation references platform-specific `mod_cfg` arrays and topology parameters (`rate_out`, `operation_mode`).
- **Integration role:** Onboarding document linking build-time options to runtime topology/module behavior.
- **Risks/study notes:** Treat as guidance; implementation truth is in `asrc*.c/h` and IPC/topology ABI files.

## `sources/multimedia/sof/src/audio/asrc/asrc.c`
- **Purpose:** SOF module-adapter component lifecycle and stream processing wrapper around Farrow ASRC core.
- **Important symbols/config:** `comp_data`, `src_copy_s16/s32`, `asrc_prepare/process/reset`, `ASRC_OM_PUSH/PULL`, drift loop (`asrc_control_loop`), `TS_STABLE_DIFF_COUNT`.
- **Dependencies:** SOF module API, pipeline/buffer APIs, IPC cfg accessors from `asrc.h`, Farrow API from `asrc_farrow.h`, IPC3/4 timestamp ops.
- **Integration role:** Validates stream params, allocates internal IO and ASRC objects, selects sample-format path, tracks DAI clock drift, updates produced/consumed bytes for pipeline scheduling.
- **Risks/study notes:**  
  - `asrc_set_config()` is unimplemented (`-EINVAL`), so runtime config fragments are unsupported.  
  - Uses heuristic `+10` frame slack to avoid startup xruns; tuning sensitivity exists.  
  - Multiple allocation/error paths; correctness depends on matching `prepare/reset/free` cleanup order.  
  - Timestamp-based skew control can disable drift tracking if DAI timestamp capability is missing.

## `sources/multimedia/sof/src/audio/asrc/asrc.h`
- **Purpose:** Internal bridge header between component wrapper and IPC-version-specific config/ops.
- **Important symbols/config:** `ipc_asrc_cfg` typedef (IPC3 vs IPC4), inline getters (`asrc_get_source_rate`, `asrc_get_sink_rate`, mode/asynchronous getters), `struct comp_data`, `ASRC_UUID` alias.
- **Dependencies:** Includes `asrc_farrow.h`, IPC4 base config and `asrc_ipc4.h` under IPC4 build.
- **Integration role:** Unifies caller code (`asrc.c`) so same logic compiles against both IPC ABIs.
- **Risks/study notes:** IPC4 getter currently returns `false` for asynchronous mode; drift tracking path is effectively IPC3-oriented in this file.

## `sources/multimedia/sof/src/audio/asrc/asrc.toml`
- **Purpose:** Module manifest/topology generation metadata for ASRC IPC4 module instances.
- **Important symbols/config:** `module.entry` (`name="ASRC"`, `uuid=UUIDREG_STR_ASRC4`, `module_type="9"`), `pin`, platform-conditioned `mod_cfg` arrays, `index=__COUNTER__`.
- **Dependencies:** Preprocessor symbols `CONFIG_METEORLAKE`, `CONFIG_LUNARLAKE`, `CONFIG_SOC_ACE30/40`.
- **Integration role:** Supplies per-platform scheduling/resource/config tuples used by topology tooling/runtime module catalog.
- **Risks/study notes:** Large opaque numeric `mod_cfg` blocks are ABI-sensitive; accidental edits are high risk without matching firmware/driver expectations.

## `sources/multimedia/sof/src/audio/asrc/asrc_farrow.c`
- **Purpose:** Core Farrow ASRC algorithm control/state machine and filter-selection logic (format-agnostic orchestration).
- **Important symbols/config:** `enum asrc_conversion_ratios`, `c_filter_params`, `initialise_filter()`, `asrc_initialise()`, `asrc_update_drift()`, push/pull process functions for 16/32-bit.
- **Dependencies:** Compile-time inclusion of coefficient headers gated by `CONFIG_ASRC_SUPPORT_CONVERSION_*` and SIMD level (`SOF_USE_MIN_HIFI(5, ASRC)` changes coeff sets).
- **Integration role:** Chooses coefficient bank by `(fs_in, fs_out)`, computes impulse response via function pointers (`n4..n7`), runs push/pull timing state machines, applies drift to `fs_ratio`.
- **Risks/study notes:**  
  - Unsupported downsampling combinations fail at `initialise_filter` with `ASRC_EC_INVALID_SAMPLE_RATE`.  
  - `asrc_get_required_size()` allocates worst-case internals by design (not minimal footprint).  
  - Fixed-point math and saturation boundaries (`SKEW_MIN/MAX`) are correctness-critical and hard to fuzz casually.

## `sources/multimedia/sof/src/audio/asrc/asrc_farrow.h`
- **Purpose:** Public ASRC Farrow API contract, enums, error model, and state struct.
- **Important symbols/config:** `struct asrc_farrow`, `ASRC_MAX_FILTER_LENGTH`, IO/control/mode enums, `asrc_error_code`, all processing/update APIs.
- **Dependencies:** Used by wrapper (`asrc.c`) and backend-specific implementations (`generic/hifi3/hifi5`).
- **Integration role:** Defines stable function signatures and invariants for initialization, processing, drift updates, and format/rate changes.
- **Risks/study notes:** Header notes that `asrc_set_fs_ratio()` should not be called live without buffer reallocation sequence; violating this can corrupt runtime behavior.

## `sources/multimedia/sof/src/audio/asrc/asrc_farrow_generic.c`
- **Purpose:** Generic C fallback backend for FIR filtering and impulse-response calculation when no HiFi SIMD is used.
- **Important symbols/config:** Built under `SOF_USE_HIFI(NONE, ASRC)`; implements `asrc_fir_filter16/32` and `asrc_calc_impulse_response_n4..n7`.
- **Dependencies:** Uses fixed-point helpers (`q_multsr_sat_32x32`, `Q_SHIFT*`, saturation macros) and `asrc_farrow` state.
- **Integration role:** Functional reference path; same algorithmic behavior as SIMD files with scalar loops.
- **Risks/study notes:** Performance likely lowest; useful for correctness comparison and non-Xtensa targets.

## `sources/multimedia/sof/src/audio/asrc/asrc_farrow_hifi3.c`
- **Purpose:** HiFi3/HiFi4 intrinsic backend for FIR and impulse-response routines.
- **Important symbols/config:** Guarded by `SOF_USE_HIFI(3, ASRC) || SOF_USE_HIFI(4, ASRC)`; uses Xtensa intrinsics (`AE_*`).
- **Dependencies:** Xtensa HiFi3 ISA headers and vector types.
- **Integration role:** Drops in same symbol names as generic backend for optimized execution on compatible DSP cores.
- **Risks/study notes:** Intrinsic-heavy code is harder to audit; numerical behavior should remain equivalent but needs architecture-specific validation.

## `sources/multimedia/sof/src/audio/asrc/asrc_farrow_hifi5.c`
- **Purpose:** HiFi5 intrinsic backend with wider loads/accumulators than HiFi3/4 path.
- **Important symbols/config:** Guarded by `SOF_USE_MIN_HIFI(5, ASRC)`; uses `AE_LA128*`, `AE_MULAAAA*`, dual accumulators.
- **Dependencies:** Xtensa HiFi5 ISA and matching coefficient packing (4x headers used in core file).
- **Integration role:** Highest-performance backend for supported targets; same external API symbols as other backends.
- **Risks/study notes:** Coefficient layout assumptions differ from non-HiFi5 path; mismatched coeff headers/ISA selection can cause silent quality issues.

## `sources/multimedia/sof/src/audio/asrc/asrc_ipc3.c`
- **Purpose:** IPC3-specific UUID/trace registration and DAI timestamp shim calls.
- **Important symbols/config:** `SOF_DEFINE_REG_UUID(asrc)`, `DECLARE_TR_CTX(asrc_tr, ...)`, `asrc_dai_*` wrappers, no-op `asrc_update_buffer_format`/`asrc_set_stream_params`.
- **Dependencies:** IPC3 driver ops (`dai_ts_config/start/stop/get`) on `cd->dai_dev`.
- **Integration role:** Provides IPC3 link-time implementations required by common `asrc.c`.
- **Risks/study notes:** Returns `-EINVAL` if `dai_dev` missing; caller handles fallback by disabling drift tracking.

## `sources/multimedia/sof/src/audio/asrc/asrc_ipc4.c`
- **Purpose:** IPC4-specific UUID/trace registration and endpoint timestamp bridge via adapter ops.
- **Important symbols/config:** `SOF_DEFINE_REG_UUID(asrc4)`, endpoint-based `asrc_dai_*`, IPC4 buffer/stream format helpers.
- **Dependencies:** `comp_mod()`, module adapter `endpoint_ops`, IPC4 helpers `ipc4_update_buffer_format` and `ipc4_base_module_cfg_to_stream_params`.
- **Integration role:** Adapts common ASRC wrapper to IPC4 module framework and format propagation.
- **Risks/study notes:** Uses `-ENODEV` for missing DAI (different from IPC3 `-EINVAL`); mixed error semantics may matter for diagnostics.

## `sources/multimedia/sof/src/audio/asrc/asrc_ipc4.h`
- **Purpose:** IPC4 ASRC ABI definition (module config, feature bits, parameter IDs) including sizing/IBS-OBS rules in comments.
- **Important symbols/config:** `ipc4_asrc_module_cfg`, `IPC4_MOD_ASRC_PUSH_MODE`, `IPC4_MOD_ASRC_PULL_MODE`, `IPC4_MOD_ASRC_DISABLE_JITTER_BUFFER`, param IDs `0x3001/0x3002`.
- **Dependencies:** `ipc4/base-config.h`; ABI marked non-portable (bit fields/packed alignment constraints).
- **Integration role:** Contract between firmware and IPC4 middleware/driver for ASRC instantiation and behavior flags.
- **Risks/study notes:** ABI-locked structure (`__packed __aligned(4)`); any field/layout drift breaks interoperability.

