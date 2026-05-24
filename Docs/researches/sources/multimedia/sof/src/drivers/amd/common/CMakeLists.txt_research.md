# Research: sources/multimedia/sof/src/drivers/amd/common/CMakeLists.txt

Source group: `group-025834-1da1089ac6cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/CMakeLists.txt`
- **Purpose**: Build manifest for AMD common driver sources in SOF; registers DMA, DAI, IPC, and timer implementation units.
- **Important symbols/config**: `add_local_sources(sof ...)` includes `acp_dma.c`, `acp_bt_dai.c`, `acp_dmic_dai.c`, `ipc.c`, `timer.c`, `acp_sp_dma.c`, `acp_dmic_dma.c`.
- **Dependencies**: CMake build system + SOF target `sof`.
- **Integration role**: Defines which AMD-common driver objects are linked into firmware; omission/addition here directly changes platform capabilities.
- **Risks**: Build-time coupling only; wrong file list can silently disable subsystems.
- **Study notes**: Use as entry-point map for this directory’s runtime modules.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/acp_bt_dai.c`
- **Purpose**: Minimal Bluetooth DAI driver shim for AMD ACP path.
- **Important symbols/config**: `acp_btdai_driver`; ops include `btdai_set_config`, `btdai_trigger`, `btdai_probe/remove`, `btdai_get_fifo`, `btdai_get_handshake`, `btdai_get_hw_params`.
- **Behavior/configuration**: Hard-coded HW params in `btdai_get_hw_params`: `ACP_DEFAULT_SAMPLE_RATE`, `ACP_DEFAULT_NUM_CHANNELS`, `S16_LE`, interleaved.
- **Dependencies**: SOF DAI/DMA abstractions, platform ACP headers, IPC DAI config types.
- **Integration role**: Registers a DAI endpoint (`SOF_DAI_AMD_BT`) with DMA binding (`SOF_DMA_DEV_BT`/`SOF_DMA_CAP_BT`) for topology/runtime graph.
- **Risks**: `probe/remove/trigger/set_config` are effectively no-ops; feature completeness is limited and future platform quirks may be unhandled.
- **Study notes**: Compare with richer DAI drivers to identify missing lifecycle/hardware programming steps.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/acp_dma.c`
- **Purpose**: Core ACP DMA engine implementation (channel lifecycle, start/stop, copy, IRQ control, sizing).
- **Important symbols/config**: `acp_dma_ops`; `dma_config_descriptor`; probe globals `probe_pos_update/probe_pos`; constants `PROBE_UPDATE_POS_MASK`, `PROBE_BUFFER_WATERMARK`.
- **Behavior/configuration**:  
  - `acp_dma_channel_get/put` manage channel state and per-channel `acp_dma_chan_data`.  
  - `acp_dma_start/stop` program `ACP_DMA_CNTL_0` and poll `ACP_DMA_CH_STS`.  
  - `acp_dma_copy` may call `amd_dma_reconfig`, runs transfer, sends notifier, updates probe watermark and host interrupt.
- **Dependencies**: ACP register interfaces (`dma_reg_read/write`, `io_reg_write`), SOF notifier, timer abstraction (Zephyr/non-Zephyr paths), external helpers (`dma_setup`, `acp_dma_get_attribute`, `acp_dsp_to_host_intr_trig`).
- **Integration role**: Main DMA backend for multiple ACP clients; central to data movement and probe capture reporting.
- **Risks**:  
  - Busy-wait loops for start/stop/status can affect latency under fault conditions.  
  - Probe globals are file-static shared state; potential cross-channel concurrency sensitivity.  
  - `acp_dma_get_data_size` reports half-buffer heuristics (`/2`) rather than direct hardware occupancy semantics.
- **Study notes**: Trace call chain into `dma_setup/amd_dma_reconfig` and ACP register definitions to verify transfer descriptor semantics and timeout assumptions.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/acp_dmic_dai.c`
- **Purpose**: DMIC DAI control path for ACP wake-on-voice microphone interface.
- **Important symbols/config**: `acp_dmic_dai_driver`; global dependency `extern struct acp_dmic_silence acp_initsilence`.
- **Behavior/configuration**:  
  - `acp_dmic_dai_set_config` stores IPC config in private `acp_pdata`, programs clock/channel registers, supports only 16k/48k and 2/4 channels.  
  - `acp_dmic_dai_get_hw_params` mirrors configured rate/channels, sets `S32_LE` interleaved and updates silence bootstrap (`bytes_per_sample=4`).
- **Dependencies**: ACP WOV register fields (`ACP_WOV_*`), SOF DAI framework, `acp_dmic_dma` shared silence state.
- **Integration role**: Converts topology/IPC DMIC settings into ACP hardware programming and parameters consumed by pipeline setup.
- **Risks**: Tight coupling to `acp_initsilence` global state; unsupported rates/channels fail hard; trigger path is stubbed.
- **Study notes**: Review `acp_pdata` layout and `acp_dmic_dma.c` to understand how DAI config influences startup silence/ramp logic.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/acp_dmic_dma.c`
- **Purpose**: DMIC-specific DMA ops, including startup silence/filter-ramp handling for capture buffer.
- **Important symbols/config**: `acp_dmic_dma_ops`; globals `dmic_rngbuff_size` (extern) and `acp_initsilence` (defined here).
- **Behavior/configuration**:  
  - Channel get/put/probe/remove manage generic channel state.  
  - `acp_dmic_dma_copy` applies zero-fill then gradual coefficient-based ramp over ring-buffer halves before notifier event.  
  - IRQ ops use WOV-specific bits (`wov_dma_stat`, `wov_dma_intr_mask`).
- **Dependencies**: ACP WOV registers, SOF notifier/DMA framework, helper ops declared elsewhere (`acp_dmic_dma_start/stop/set_config/get_attribute`).
- **Integration role**: Runtime DMA backend for DMIC capture, coordinating with DAI-provided parameters via shared `acp_initsilence`.
- **Risks**:  
  - Signal-processing math in `copy` runs in DMA callback context; possible CPU overhead.  
  - Direct buffer writes assume valid `acp_initsilence` pointers/sizes configured earlier.  
  - `status()` returns raw enable bit rather than filling full `dma_chan_status`.
- **Study notes**: Validate lifecycle ordering (DAI config before copy path) and inspect external start/stop/set_config for full hardware behavior.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/acp_sp_dma.c`
- **Purpose**: SoundWire/serial-port style ACP DMA wrapper with lightweight software-side bookkeeping.
- **Important symbols/config**: `acp_dai_sp_dma_ops`; channel management and notifier-only `copy`.
- **Behavior/configuration**: `pause/release/status` are no-op/minimal; `probe/remove` allocate/free channel descriptors; start/stop/set_config/interrupt/data_size/attribute delegated to external functions.
- **Dependencies**: SOF DMA/notifier/runtime headers; ACP SP platform header for external function implementations.
- **Integration role**: Plugs SP DMA variant into common SOF DMA API while reusing shared lower-level ACP routines.
- **Risks**: Sparse local behavior means correctness depends heavily on out-of-file extern implementations; status no-op may limit diagnostics.
- **Study notes**: Next step is reading `platform/acp_sp_dma.*` or corresponding source implementing referenced extern symbols.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/ipc.c`
- **Purpose**: AMD platform IPC glue between host flags in ACP scratch memory and SOF IPC scheduler/IRQ flow.
- **Important symbols/config**: host/dsp flag accessors (`sof_ipc_host_status`, `sof_ipc_dsp_status`, clear/set helpers); `ipc_platform_do_cmd`; `platform_ipc_init`.
- **Behavior/configuration**:  
  - `ipc_platform_do_cmd` validates mailbox and dispatches `ipc_cmd`.  
  - `platform_ipc_init` sets EDF IPC task and binds/enables `IRQ_NUM_EXT_LEVEL3` with `amd_irq_handler`.
- **Dependencies**: external `pscratch_mem_cfg`, SOF IPC core, scheduler/task APIs, platform IRQ definitions.
- **Integration role**: Core control-plane bridge for host<->DSP command/ack synchronization on AMD ACP.
- **Risks**: Shared volatile scratch flags imply race/ordering sensitivity; this file does not show explicit barriers/locking beyond volatile semantics.
- **Study notes**: Cross-check `platform/ipc.h` and IRQ handler implementation for handshake ordering and interrupt-ack correctness.

### FILE: `sources/multimedia/sof/src/drivers/amd/common/timer.c`
- **Purpose**: Platform timer adapter layer mapping SOF timer API to architecture timer functions.
- **Important symbols/config**: `platform_timer_*`, `timer_register/unregister/enable/disable`, timestamp helpers (`platform_host_timestamp`, `platform_dai_timestamp`, `platform_dai_wallclock`).
- **Behavior/configuration**:  
  - Start is no-op; stop/set/clear/get delegate to `arch_timer_*`.  
  - Registration only permits `TIMER0`/`TIMER1`.  
  - DAI timestamp adds wallclock delta and marks validity flags.
- **Dependencies**: arch timer backend, interrupt APIs, component position API, SOF timestamp flag definitions.
- **Integration role**: Provides consistent timebase and timestamp stamping for pipelines and IPC position reporting.
- **Risks**: Limited timer ID support; correctness of wallclock computations depends on upstream `posn->wallclock` initialization contract.
- **Study notes**: Verify `comp_position` behavior and timer source resolution to assess timestamp monotonicity and precision.

