# Research: sources/multimedia/sof/src/drivers/amd/renoir/CMakeLists.txt

Source group: `group-025836-fb887039bedd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/CMakeLists.txt`
- **Purpose**: Registers Renoir ACP driver sources into the `sof` build target.
- **Important symbols/config**: `add_local_sources(sof ...)` with `acp_dma.c`, `acp_sp_dai.c`, `interrupt.c`, `ipc.c`, `acp_bt_dma.c`, `acp_sp_dma.c`, `acp_dmic_dma.c`.
- **Dependencies**: CMake build system; source list must stay aligned with actual platform driver split.
- **Integration role**: Entry point that determines which Renoir ACP modules are compiled and linked.
- **Risks**: Omitted/new source files silently change runtime capability; ordering itself is usually low risk.
- **Study notes**: Use this file as the module inventory for Renoir ACP audio path coverage.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/acp_bt_dma.c`
- **Purpose**: Bluetooth TDM DMA engine ops for Renoir (`dma_ops` implementation).
- **Important symbols/config**:
  - `acp_dai_bt_dma_ops` binds lifecycle (`channel_get/put`, `start/stop`, `set_config`, IRQ, sizing, attributes).
  - Constants: `BT_FIFO_SIZE=768`, `ACP_BT_DMA_TRANS_SIZE=64`, `BT_IER_DISABLE=0`.
  - Globals: `prev_tx_pos`, `prev_rx_pos`, `bt_buff_size`.
  - Register programming for `ACP_BTTDM_*`, ring/FIFO addresses, watermark = half buffer.
- **Dependencies**:
  - SOF DMA core (`struct dma`, `struct dma_chan_data`, notifier API, atomics/spinlocks).
  - ACP register definitions (`chip_registers.h`, scratch memory map).
  - Clock/PM interaction via `acp_change_clock_notify()` and `ACP_CLKMUX_SEL`.
- **Integration role**: Connects BT DAI data movement to ACP hardware and SOF scheduling/interrupt flow.
- **Risks**:
  - `bt_buff_size` and previous-position counters are file-global, not per-channel.
  - `status()` is stubbed (`return 0`), which may limit diagnostics.
  - `get_data_size()` may report fixed half-buffer values depending on `CONFIG_DISABLE_DESCRIPTOR_SPLIT`.
- **Study notes**: Validate assumptions on single BT channel usage and whether global position tracking is safe under multi-stream scenarios.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/acp_dma.c`
- **Purpose**: Shared ACP DMA descriptor setup/reconfiguration helpers for host-memory/local-memory streams.
- **Important symbols/config**:
  - `amd_dma_reconfig()` rebuilds descriptors per period and handles wrap-around (head/tail split).
  - `dma_setup()` initializes descriptor table from SG elems and channel runtime config.
  - `acp_dma_get_attribute()` returns alignment and period-count attributes.
  - Uses scratch memory descriptor area `acp_cfg_dma_descriptor`.
- **Dependencies**:
  - ACP DMA register accessors (`dma_chan_reg_read/write`), descriptor helper `dma_config_descriptor()`.
  - Platform scratch memory fields (`phy_offset`, `syst_buff_size`).
  - Per-channel private data via `dma_chan_get_data()`.
- **Integration role**: Base transfer mechanics used by ACP DMA-backed pipelines (not DAI ringbuffer DMA paths only).
- **Risks**:
  - Minimal input validation (e.g., SG count/size assumptions).
  - Runtime behavior depends on scratch-memory metadata correctness.
  - Wrap logic is non-trivial; off-by-one or pointer drift would be hard to debug.
- **Study notes**: Cross-check where `dma_cfg->probe_channel` and descriptor helper are initialized to understand capture special-casing.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/acp_dmic_dma.c`
- **Purpose**: DMIC (WoV PDM) DMA control for start/stop/config and DMA attributes.
- **Important symbols/config**:
  - `acp_dmic_dma_start()/stop()` toggle `ACP_WOV_PDM_*` and poll DMA enable status.
  - `acp_dmic_dma_set_config()` programs RX ring buffer addr/size/watermark; computes silence/filter timing via `acp_initsilence`.
  - Global `dmic_rngbuff_size`; external `acp_initsilence`.
- **Dependencies**:
  - ACP WoV/DMIC register definitions and bitfield types.
  - Timer API for timeout loops.
  - Shared clock gating policy with SP/BT paths (`acp_change_clock_notify`, `ACP_CLKMUX_SEL`).
- **Integration role**: Capture-front-end for digital microphones, with startup smoothing hooks (`acp_initsilence`).
- **Risks**:
  - Direction handling allows both directions in config, but start logic is capture-oriented.
  - Timing math for `timeperiod_ms` can fault if channel/rate/sample params are zero.
  - Poll loops rely on tight deadlines and busy-waiting.
- **Study notes**: Inspect producer/consumer of `acp_initsilence` to verify settling/smoothing behavior and parameter initialization order.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/acp_sp_dai.c`
- **Purpose**: SP (I2S/TDM) DAI driver: config/probe/remove/FIFO/handshake/HW params.
- **Important symbols/config**:
  - `spdai_set_config()` handles `SOF_DAI_FMT_DSP_A` vs `SOF_DAI_FMT_I2S`.
  - Programs `ACP_I2STDM_*` format/protocol bits; stores IPC config into `acp_pdata`.
  - `spdai_get_hw_params()` enforces fixed defaults (sample rate, S16, interleaved; capture channels fixed to 2).
  - Driver export: `acp_spdai_driver` with `DMA_DEV_SP`, `DMA_CAP_SP`.
- **Dependencies**:
  - SOF DAI framework and IPC DAI config structures.
  - ACP I2S/TDM registers and platform private data structs.
- **Integration role**: Control-plane counterpart for SP DMA data path (`acp_sp_dma.c`).
- **Risks**:
  - Hardcoded slot length/channel defaults may mismatch flexible topologies.
  - Trigger is a no-op; relies on DMA/control elsewhere.
- **Study notes**: Compare constraints here with topology definitions to ensure params negotiation cannot request unsupported formats.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/acp_sp_dma.c`
- **Purpose**: SP (I2S/TDM) ringbuffer DMA runtime for playback/capture.
- **Important symbols/config**:
  - `acp_dai_sp_dma_start/stop()` enable/disable I2S TX/RX and shared ACP clock scaling.
  - `acp_dai_sp_dma_set_config()` sets FIFO/ring addresses, sizes, transfer size, watermark.
  - `acp_dai_sp_dma_get_data_size()` computes avail/free from linear position counters (or fixed half-buffer fallback).
  - `acp_dai_sp_dma_interrupt()` masks/unmasks/clears per-channel audio buffer interrupts.
  - Globals: `prev_tx_pos`, `prev_rx_pos`, `sp_buff_size_playback`, `sp_buff_size_capture`.
- **Dependencies**:
  - ACP SP register block, scratch memory FIFO buffers, SOF DMA/IRQ abstractions.
  - Compile-time `CONFIG_DISABLE_DESCRIPTOR_SPLIT`.
- **Integration role**: Primary SP stream data mover used with `acp_spdai_driver`.
- **Risks**:
  - File-global state may be unsafe with concurrent channel instances.
  - `memset()` on FIFO scratch buffer assumes correct mapped region/size.
  - No local probe/remove/channel allocation code here, so lifecycle is partly external.
- **Study notes**: Trace where SP DMA `dma_ops` wrapper is defined/registered to understand full channel lifecycle.

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/interrupt.c`
- **Purpose**: Renoir ACP interrupt routing, cascade handling, and DSP<->host interrupt control.
- **Important symbols/config**:
  - Cascade template `dsp_irq[]` for IRQ lines 0/1/3/4/5.
  - Core handlers: `platform_interrupt_init`, `acp_intr_route`, `acp_intr_enable/disable`,
    `acp_dsp_sw_intr_enable/disable`, `acp_dsp_to_host_intr_trig`, `acp_ack_intr_from_host`.
  - Mask/unmask via `ACP_DSP0_INTR_CNTL`; status via `ACP_DSP0_INTR_STAT`.
- **Dependencies**:
  - SOF interrupt cascade framework (`irq_cascade_desc`, `interrupt_cascade_register`).
  - Xtensa arch interrupt primitives (`arch_interrupt_set/clear`).
  - ACP interrupt register bitfields.
- **Integration role**: Platform interrupt backbone used by DMA and IPC signaling.
- **Risks**:
  - `platform_interrupt_get_enabled()` is TODO (`return 0`).
  - Status read path ignores index granularity (`acp_irq_get_status` always full register).
  - Unhandled bits are masked, which can hide persistent configuration bugs.
- **Study notes**: Verify mapping between routed ACP interrupt levels and registered Xtensa lines for each event class (DMA, WoV, host->DSP).

### FILE: `sources/multimedia/sof/src/drivers/amd/renoir/ipc.c`
- **Purpose**: ACP platform IPC transport over shared mailbox + software interrupts + ACP hardware semaphore.
- **Important symbols/config**:
  - `amd_irq_handler()` handles host->DSP interrupt, ACK/message flags, and schedules IPC processing.
  - `ipc_platform_complete_cmd()` sets DSP ACK and notifies host; enters wait loop for D3 prepare.
  - `ipc_platform_send_msg()` writes mailbox, sets DSP msg flag, triggers host IRQ.
  - Uses global scratch pointer `pscratch_mem_cfg` (declared, not used in shown functions).
- **Dependencies**:
  - SOF IPC core (`sof_ipc_*` flags, `ipc_schedule_process`, mailbox APIs).
  - ACP SW interrupt registers and semaphore register `ACP_AXI2DAGB_SEM_0`.
  - Platform interrupt helpers from `interrupt.c`.
- **Integration role**: Host firmware command/response path; critical for control-plane liveness.
- **Risks**:
  - Busy-wait lock acquisition with fixed retry count (`delay_cnt=10000`) and no backoff.
  - Concurrent flag/trigger ordering is delicate; mis-order can cause lost notifications.
  - `ipc_platform_send_msg_direct()` is unimplemented.
- **Study notes**: Review host-side driver expectations for semaphore and SW interrupt clearing to confirm no race in ACK/message handling.

