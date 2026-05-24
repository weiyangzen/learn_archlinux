# Research: sources/multimedia/sof/src/audio/volume/volume_generic_with_peakvol.c

Source group: `group-025824-dba0ad43f963`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/audio/volume/CMakeLists.txt`
- **Purpose**: Build-time routing for the volume module implementation set.
- **Key config/symbols**: `CONFIG_COMP_VOLUME`, `CONFIG_LLEXT`, `CONFIG_IPC_MAJOR_3`, `CONFIG_IPC_MAJOR_4`.
- **Behavior**:
  - If `COMP_VOLUME=m` with LLEXT enabled, builds `llext` subdir and adds `volume` dependency to `app`.
  - Else compiles static sources, including SIMD variants (`hifi3/4/5`), generic variants, and IPC-specific control layer (`volume_ipc3.c` or `volume_ipc4.c`).
- **Integration role**: Connects Kconfig feature matrix to concrete source set; determines modular vs built-in deployment.
- **Risks**: Mis-set configs can produce missing IPC backend or wrong linkage mode.

### FILE: `sources/multimedia/sof/src/audio/volume/Kconfig`
- **Purpose**: Feature gating for volume/gain behavior and peak-meter reporting.
- **Important symbols**:
  - `COMP_VOLUME` (tristate, default modular-or-built-in).
  - Ramp shapes: `COMP_VOLUME_WINDOWS_FADE`, `COMP_VOLUME_LINEAR_RAMP`.
  - IPC4-only telemetry: `COMP_PEAK_VOL`, `PEAK_METER_UPDATE_PERIOD*`.
  - IPC4 gain module: `COMP_GAIN`.
- **Dependencies**: `COMP_PEAK_VOL` and `COMP_GAIN` depend on `IPC_MAJOR_4`.
- **Integration role**: Controls code paths in `volume.c`, `volume_ipc4.c`, and peakvol SIMD source selection.
- **Risks**: Turning off linear/windows fade can constrain supported curve behavior; peak update period changes host telemetry cadence and cost.

### FILE: `sources/multimedia/sof/src/audio/volume/Kconfig.simd`
- **Purpose**: Select SIMD optimization level for volume processing.
- **Key choice**: `VOLUME_HIFI_MAX`, `VOLUME_HIFI_5`, `VOLUME_HIFI_4`, `VOLUME_HIFI_3`, `VOLUME_HIFI_NONE`.
- **Integration role**: Drives `SOF_USE_HIFI(..., VOLUME)` compile-time path selection used by `volume_*` source files.
- **Risk**: Forcing a specific HiFi level mismatched to target/toolchain can lead to build/runtime incompatibility.

### FILE: `sources/multimedia/sof/src/audio/volume/README.md`
- **Purpose**: High-level architecture and config map for volume component.
- **Core model**: input -> multiplier, with IPC-driven ramp generator influencing gain transitions.
- **Noted integration points**: Kconfig, CMake source routing, `volume.toml` module registration, topology `volume.conf`.
- **Risk**: Descriptive doc may lag implementation details (especially exact source list or behavior nuances).

### FILE: `sources/multimedia/sof/src/audio/volume/peak_volume.h`
- **Purpose**: IPC4 peak volume ABI definitions and curve-type conversion helper.
- **Important symbols**:
  - Modes: `IPC4_MODE_PEAKVOL`, `IPC4_MODE_GAIN`.
  - Params: `IPC4_VOLUME`, `IPC4_SET_ATTENUATION`, `IPC4_VOLUME_TRANSITION_DELAY`.
  - `ipc4_peak_volume_config`, `ipc4_peak_volume_module_cfg`.
  - `ipc4_curve_type_convert(...)` mapping IPC4 curve enum -> `sof_volume_ramp`.
- **Dependencies**: `ipc/topology.h`, `ipc4/base-config.h`; relies on `enum sof_volume_ramp`.
- **Integration role**: Shared ABI contract for IPC4 `set/get_config` in `volume_ipc4.c`.
- **Risks**: Explicitly non-portable bitfield ABI; alignment/packing and host-FW ABI drift are high-risk areas.

### FILE: `sources/multimedia/sof/src/audio/volume/volume.c`
- **Purpose**: Core runtime module lifecycle and ramping/process orchestration.
- **Important logic/symbols**:
  - ZC helpers: `vol_zc_get_s16/s24/s32`, `zc_func_map`.
  - Ramp functions: `volume_linear_ramp`, `volume_windows_fade_ramp`, `volume_ramp`.
  - State/setup: `volume_reset_state`, `volume_prepare_ramp`, `volume_set_chan(_mute/_unmute)`.
  - Streaming loop: `volume_process` (frame chunking, ramp update, scale function dispatch, peak report timing).
  - Init wiring via `module_interface`, optional `gain_interface`.
  - Modular manifest path (`CONFIG_COMP_VOLUME_MODULE`) vs static registration.
- **Dependencies**: processing backend through `cd->scale_vol`, IPC backend via `volume_*_config` funcs, peak helpers, stream alignment APIs.
- **Integration role**: Central glue between control plane (IPC3/4), DSP kernels (generic/HiFi), and module adapter framework.
- **Risks**:
  - Ramp math/rate assumptions (`sample_rate_inv`, Q formats) sensitive to boundary conditions.
  - ZC ramp frame alignment and wrap logic are correctness-critical.
  - Passthrough switching correctness depends on `set_volume_process` behavior in IPC-specific files.

### FILE: `sources/multimedia/sof/src/audio/volume/volume.h`
- **Purpose**: Shared definitions for volume module state, fixed-point formats, function interfaces.
- **Key symbols/config**:
  - Q-format selection via `CONFIG_IPC_MAJOR_3` and `COMP_VOLUME_Q*`.
  - Limits/macros: `VOL_MAX`, `VOL_ZERO_DB`, ramp timing thresholds, sample-byte conversions.
  - `struct vol_data` (all runtime state including peak regs/pointers, ramp state, function pointers).
  - `vol_get_processing_function(...)` has IPC3 and IPC4 variants.
- **Dependencies**: IPC headers, optional `peak_volume.h` + `ipc4/fw_reg.h`.
- **Integration role**: Contract between core logic (`volume.c`), control backends (`volume_ipc*.c`), and DSP kernels (`volume_*`).
- **Risks**: Q-format compile-time branch impacts arithmetic semantics globally; pointer members (`vol`, `peak_vol`) need strict allocation/alignment discipline.

### FILE: `sources/multimedia/sof/src/audio/volume/volume.toml`
- **Purpose**: Module manifest entries for IPC4 modules `PEAKVOL` and `GAIN`.
- **Important fields**:
  - Identity: `name`, `uuid`, `module_type`, `instance_count`.
  - Scheduling and pins: `sched_caps`, `pin`.
  - Platform-specific `mod_cfg` tables (`METEORLAKE`, `LUNARLAKE`, `ACE30/40`).
- **Integration role**: Declares runtime-loadable module capabilities/resource envelopes to firmware/module loader.
- **Risks**:
  - `mod_cfg` values are platform-tuned; wrong CPS/IBS/OBS can hurt performance/stability.
  - Conditional entries depend on `CONFIG_COMP_PEAK_VOL`/`CONFIG_COMP_GAIN`; missing flags remove module availability.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_generic.c`
- **Purpose**: Non-SIMD generic scalar volume kernels without peak metering.
- **Important symbols**: format-specific kernels (`vol_s16/s24/s32_*`), passthrough variants, `volume_func_map`.
- **Dependencies**: compiled only with `SOF_USE_HIFI(NONE, VOLUME)` and `!CONFIG_COMP_PEAK_VOL`.
- **Integration role**: Baseline processing backend used by `cd->scale_vol`.
- **Risks**: Per-channel loop ordering assumes interleaved channel layout; heavy on wrap/alignment correctness and fixed-point multiply saturation behavior.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_generic_with_peakvol.c`
- **Purpose**: Generic kernels plus per-channel peak accumulation.
- **Important behavior**: tracks max abs input sample per channel, writes to `cd->peak_regs.peak_meter[]` with depth-dependent shifts/attenuation.
- **Dependencies**: `SOF_USE_HIFI(NONE, VOLUME)` and `CONFIG_COMP_PEAK_VOL`.
- **Integration role**: IPC4 telemetry-capable backend when SIMD path is not selected.
- **Risks**: Peak measurement is from input-domain values (before/alongside scaling path), and shift/attenuation correctness is format-sensitive.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi3.c`
- **Purpose**: HiFi3-optimized kernels without peak metering.
- **Key symbols**: `vol_store_gain`, format kernels using `xt_hifi3` intrinsics, `volume_func_map`.
- **Dependencies**: `SOF_USE_HIFI(3, VOLUME)`, `!CONFIG_COMP_PEAK_VOL`, Xtensa HiFi3 intrinsics.
- **Integration role**: Performance backend selected by SIMD config/toolchain macros.
- **Risks**: Circular-buffer register setup (`AE_SETCBEGIN/END`) and sample-block assumptions are fragile if alignment/channel constraints are violated.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi3_with_peakvol.c`
- **Purpose**: HiFi3 kernels with integrated peak-meter tracking.
- **Important behavior**: channel-wise max-abs accumulation via HiFi3 ops and update of `peak_meter`.
- **Dependencies**: `SOF_USE_HIFI(3, VOLUME)`, `CONFIG_COMP_PEAK_VOL`.
- **Integration role**: Fast path for IPC4 peak telemetry on HiFi3 targets.
- **Risks**: Mixed scalar/vector loops and per-channel stepping depend on exact channel stride correctness.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi4.c`
- **Purpose**: HiFi4-optimized kernels without peak metering.
- **Important symbols**: `vol_store_gain`, vectorized format kernels, block+tail handling for S16.
- **Dependencies**: `SOF_USE_HIFI(4, VOLUME)`, `!CONFIG_COMP_PEAK_VOL`, `xt_hifi4`.
- **Integration role**: Higher-throughput backend than generic/HiFi3 on supported cores.
- **Risks**: Tail-path correctness for non-multiple vector widths and circular gain-buffer management.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi4_with_peakvol.c`
- **Purpose**: HiFi4 kernels plus peak tracking, using temporary `cd->peak_vol` buffers.
- **Important behavior**: accumulates peak vectors in circular buffers then reduces to `peak_regs.peak_meter`.
- **Dependencies**: `SOF_USE_HIFI(4, VOLUME)`, `CONFIG_COMP_PEAK_VOL`.
- **Integration role**: Optimized telemetry path with reduced scalar overhead.
- **Risks**: Complex dual-circular-buffer use (`vol` and `peak_vol`) is error-prone; some wrap-size calls mix `s16`/`s32` helpers and deserve careful verification during testing.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi5.c`
- **Purpose**: HiFi5-optimized kernels without peak metering (4-sample vector width focus).
- **Important symbols**: 128-bit align/load/store intrinsic paths, `vol_store_gain`, `volume_func_map`.
- **Dependencies**: `SOF_USE_HIFI(5, VOLUME)`, `!CONFIG_COMP_PEAK_VOL`, `xt_hifi5`.
- **Integration role**: Highest SIMD throughput path among listed implementations.
- **Risks**: Stronger alignment/block-size assumptions; relies on `volume_set_alignment()` decisions in `volume.c`.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_hifi5_with_peakvol.c`
- **Purpose**: HiFi5 kernels with peak metering and reduction across replicated peak buffers.
- **Important behavior**: vectorized max-abs peak accumulation in `cd->peak_vol`, final per-channel reduction into mailbox-ready registers.
- **Dependencies**: `SOF_USE_HIFI(5, VOLUME)`, `CONFIG_COMP_PEAK_VOL`.
- **Integration role**: Performance + telemetry path for modern Xtensa targets.
- **Risks**: Multiple replicated peak lanes and final reduction logic must stay consistent with channel count and vector packing.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_ipc3.c`
- **Purpose**: IPC3 control backend for volume component.
- **Important symbols/flows**:
  - `set_volume_process(...)` chooses source/sink fmt-based kernel via IPC3 helper.
  - `volume_init(...)` parses `ipc_config_volume`, allocates aligned `cd->vol`, sets limits/ramp defaults.
  - `volume_set_config/get_config(...)` handles `SOF_CTRL_CMD_VOLUME` and `SOF_CTRL_CMD_SWITCH`.
  - `volume_ramp_check(...)` fast-forwards ramp in READY state.
- **Dependencies**: IPC3 control structs (`sof_ipc_ctrl_data`, channel values), core ramp/channel setters from `volume.c`.
- **Integration role**: Implements host control plane for legacy IPC.
- **Risks**: Ramp-type validation block appears to switch on uninitialized `cd->ramp_type` before assignment; this is a potential bug pattern worth targeted review/testing.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_ipc4.c`
- **Purpose**: IPC4 control/config backend, including peak-volume mailbox integration.
- **Important symbols/flows**:
  - `set_volume_process(...)` uses IPC4 audio format metadata.
  - Volume conversions: IPC4 Q1.31 <-> internal Q format.
  - Config handlers: `volume_set_volume`, `volume_set_attenuation`, `volume_set_switch`.
  - Mailbox/telemetry: `mailbox_offset`, `volume_update_current_vol_ipc4`, `volume_peak_prepare`.
  - Init allocates aligned `cd->vol` and `cd->peak_vol`, binds instance slot in `ipc4_fw_registers`.
- **Dependencies**: IPC4 base config/payload types, module adapter configuration fragmentation, mailbox SW regs API.
- **Integration role**: Primary modern host interface for PEAKVOL/GAIN modules.
- **Risks**:
  - ABI/config fragment validation is critical.
  - Correct channel-count bounds and instance-id slot management required to avoid mailbox corruption.
  - Attenuation path only supports >=24-bit frame formats.

### FILE: `sources/multimedia/sof/src/audio/volume/volume_uuid.h`
- **Purpose**: UUID/tracing declarations for volume (and gain in IPC4 mode).
- **Important symbols**:
  - IPC3: `SOF_DEFINE_REG_UUID(volume)`.
  - IPC4: `SOF_DEFINE_REG_UUID(volume4)`, alias `volume_uuid`, plus `SOF_DEFINE_REG_UUID(gain)`.
  - Trace contexts: `volume_tr`, `gain_tr`.
- **Integration role**: Ensures module registration/trace IDs match IPC generation and host expectations.
- **Risks**: UUID mismatch across topology/driver/firmware would break module discovery or control routing.

### Study Notes (cross-file)
- Runtime architecture is split cleanly:
  - `volume.c` = generic lifecycle/ramping/process loop.
  - `volume_ipc3.c` / `volume_ipc4.c` = control-plane adapters.
  - `volume_{generic,hifi3,hifi4,hifi5}{_with_peakvol}.c` = data-plane kernels.
- Peak volume is effectively IPC4-centric (`CONFIG_COMP_PEAK_VOL` depends on IPC4), but generic/core code still carries conditional hooks.
- Critical verification points for deeper research:
  - IPC3 `volume_init` ramp-type switch ordering.
  - HiFi4/HiFi5 peakvol wrap helper consistency (`samples_without_wrap_s16/s32` mix in some 24/32 paths).
  - Pass-through toggling correctness when ramp completes and volume returns to `VOL_ZERO_DB`.

