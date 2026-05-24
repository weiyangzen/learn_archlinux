# Research: sources/multimedia/sof/src/drivers/amd/rembrandt/acp_sw_audio_dma.c

Source group: `group-025835-0564b5c24cf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/CMakeLists.txt`
- **Purpose**: Registers Rembrandt AMD ACP driver sources into the `sof` target.
- **Important symbols/config**: `add_local_sources(sof ...)` lists DMA/DAI/IRQ/IPC units (`acp_dma.c`, `acp_sp_dai.c`, `acp_hs_dai.c`, `acp_sw_audio_dai.c`, `interrupt.c`, `ipc.c`, and per-interface DMA files).
- **Dependencies**: Build system composition point; actual feature gating happens inside C files via `#if` (for example SW audio DMA).
- **Integration role**: Defines the compiled surface of the Rembrandt backend.
- **Risks**: Any missing/extra file here changes platform capability at link time.
- **Study notes**: Treat this file as the manifest for what to audit first in this platform slice.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_bt_dma.c`
- **Purpose**: DMA ops implementation for Bluetooth TDM path on ACP (ring buffer + FIFO programming, IRQ control, start/stop sequencing).
- **Important symbols/config**:
  - FIFO/layout constants: `BT_FIFO_SIZE`, `BT_TX_FIFO_ADDR`, `BT_RX_FIFO_ADDR`.
  - Runtime globals: `prev_tx_pos`, `prev_rx_pos`, `bt_buff_size`.
  - Ops table: `acp_dai_bt_dma_ops`.
  - Clock/power transitions through `ACP_CLKMUX_SEL` and `acp_change_clock_notify()`.
- **Dependencies**: SOF DMA core (`struct dma_ops`, notifier), ACP register map (`chip_registers.h`), platform helper APIs (`dma_reg_read/write`, `io_reg_*`).
- **Integration role**: One of the DAI DMA backends used by higher-level pipelines; reports copy events and handles ACP interrupt mask/clear/get semantics.
- **Risks**:
  - Uses file-scope globals for buffer/position state (shared across channels; concurrency/multi-instance sensitivity).
  - `status()` is stubbed (returns 0), so channel state introspection is weak.
  - `get_data_size()` may return fixed half-buffer depending on `CONFIG_DISABLE_DESCRIPTOR_SPLIT`.
- **Study notes**: Compare with HS/SP DMA files; logic is nearly isomorphic with register block differences.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_dma.c`
- **Purpose**: Generic ACP DMA descriptor setup/reconfiguration for host<->local memory streams (non-DAI engine path).
- **Important symbols/config**:
  - `amd_dma_reconfig()`: recomputes descriptors for wrap-around/head-tail cases.
  - `dma_setup()`: initial descriptor programming from SG elements + scratch memory metadata.
  - `acp_dma_get_attribute()`: alignment/period capability reporting.
  - Uses scratch memory descriptor region `acp_cfg_dma_descriptor`.
- **Dependencies**: ACP scratch memory layout (`fw_scratch_mem.h`), DMA channel private data (`struct acp_dma_chan_data`), descriptor helper `dma_config_descriptor()`.
- **Integration role**: Core transfer engine configuration used by ACP DMA channels (including trace special handling via `DMA_TRACE_CHANNEL`).
- **Risks**:
  - Complex wrap logic for both system and host buffer boundaries; off-by-one/size mismatch errors would be hard to debug.
  - Heavy reliance on shared scratch metadata correctness (`phy_offset`, `syst_buff_size`).
- **Study notes**: Follow pointer evolution (`rd_size`, `wr_size`, `base`, `phy_off`) step-by-step when validating data corruption issues.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_dmic_dma.c`
- **Purpose**: DMIC/WOV PDM DMA control (capture-focused) including PDM enable/disable and ring-buffer programming.
- **Important symbols/config**:
  - Globals: `dmic_rngbuff_size`, external `acp_initsilence`.
  - `acp_dmic_dma_start()/stop()`: polls PDM DMA status with timeout.
  - `acp_dmic_dma_set_config()`: programs RX ring buffer and watermark; computes silence/filter timing windows.
  - `acp_dmic_dma_get_attribute()`: 128-byte alignment and period count.
- **Dependencies**: PDM/WOV ACP registers, timer/cycle APIs for timeout handling, silence shaping state from external struct.
- **Integration role**: Bridges DMIC hardware capture into SOF DMA scheduling; also coordinates ACP clock scaling with other audio engines.
- **Risks**:
  - Timeout loops depend on register behavior and deadline math; failure paths return `-ETIME`.
  - `timeperiod_ms` division relies on configured sample params; bad params could create edge cases.
- **Study notes**: Cross-read `platform/acp_dmic_dma.h` for constants like settling/smoothing times.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_hs_dai.c`
- **Purpose**: Headset DAI driver (format/clock/slots programming, FIFO/handshake/HW params exposure).
- **Important symbols/config**:
  - `hsdai_set_config()` handles `SOF_DAI_FMT_DSP_A` and `SOF_DAI_FMT_I2S`.
  - Programs `ACP_I2STDM2_MSTRCLKGEN`, `ACP_HSTDM_{TX,RX}FRMT`, ITER/IRER protocol bits.
  - Driver object: `acp_hsdai_driver` (`SOF_DAI_AMD_HS`).
- **Dependencies**: SOF DAI framework, ACP register definitions, private `struct acp_pdata`.
- **Integration role**: Control-plane companion to HS DMA; sets bus format/slot shape consumed by runtime streams.
- **Risks**:
  - Slot support is restricted (2/4/6/8 in DSP_A); others return `-EINVAL`.
  - Fixed sample format assumptions in `get_hw_params()` (S16 LE, default rate).
- **Study notes**: Compare this with SP/SW DAI drivers to see where policy is centralized vs hardcoded.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_hs_dma.c`
- **Purpose**: HS (headset) DMA backend for playback/capture via HSTDM FIFOs and ring buffers.
- **Important symbols/config**:
  - FIFO constants: `HS_FIFO_SIZE`, `HS_TX_FIFO_ADDR`, `HS_RX_FIFO_ADDR`.
  - Globals for position/buffer sizing: `prev_*`, `hs_buff_size_playback/capture`.
  - Full ops table: `acp_dai_hs_dma_ops`.
  - Optional ACP 6.3 clock bit handling (`ACP_I2S_196MHZ_CLK_SEL`).
- **Dependencies**: SOF DMA/notifier/atomic/spinlock APIs; ACP register interface.
- **Integration role**: Runtime data mover for HS DAI; provides interrupt mask/clear/status and copy callbacks.
- **Risks**:
  - Shared static globals for size/position may not scale cleanly to concurrent channel usage.
  - `status()` is stubbed.
  - Behavior differs under `CONFIG_DISABLE_DESCRIPTOR_SPLIT`.
- **Study notes**: Structure is nearly parallel to BT/SP implementations; useful for regression diffing.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_sp_dai.c`
- **Purpose**: Speaker (SP) DAI driver shim for Rembrandt.
- **Important symbols/config**:
  - Most control hooks are no-ops (`set_config`, `trigger`, `probe`, `remove` marked TODO/no-op behavior).
  - `get_fifo()`, `get_handshake()`, `get_hw_params()` provide basic routing/caps.
  - Driver object: `acp_spdai_driver` (`SOF_DAI_AMD_SP`).
- **Dependencies**: SOF DAI core, platform DAI metadata.
- **Integration role**: Minimal DAI abstraction over SP DMA path.
- **Risks**:
  - TODO probe/remove implies limited per-instance state management.
  - Fixed HW params (default rate/channels, S16) reduce flexibility.
- **Study notes**: Validate whether platform policy intentionally keeps SP config in DMA/hardware defaults instead of DAI config.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_sp_dma.c`
- **Purpose**: SP I2S/TDM DMA routines for start/stop/config/data size/interrupt handling.
- **Important symbols/config**:
  - FIFO addresses based on `SP_FIFO_SIZE`.
  - Globals: `prev_tx_pos`, `prev_rx_pos`, `sp_buff_size`.
  - Functions exported (non-static) for reuse by broader driver layer.
  - Uses `SP_IER_DISABLE` and ACP clock mux/SMU notify transitions.
- **Dependencies**: ACP SP register definitions (`acp_sp_dma.h` + chip regs), notifier events, DMA interrupt registers.
- **Integration role**: Main data path backend for SP playback/capture pipelines.
- **Risks**:
  - Global `sp_buff_size` and position counters can be problematic with multiple active channels.
  - `get_data_size()` fallback to half-buffer when descriptor split disabled may hide true occupancy.
- **Study notes**: Check callers to see whether this file is wrapped by another `dma_ops` provider or directly wired.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_sw_audio_dai.c`
- **Purpose**: SoundWire audio DAI driver for Rembrandt/ACP 6.3+ lineage.
- **Important symbols/config**:
  - `swaudiodai_set_config()` stores `config->acpsdw` into private `acp_pdata`.
  - `get_hw_params()` uses runtime SDW params (rate/channels), format fixed to interleaved S16.
  - Driver object: `acp_swaudiodai_driver` (`SOF_DAI_AMD_SDW`, `DMA_DEV_SW`).
- **Dependencies**: DAI core + ACP DAI/DMA shared definitions; interrupt handshake helper.
- **Integration role**: Control-plane for SW audio DMA channels, carrying stream-specific SDW parameters.
- **Risks**:
  - Limited format negotiation (always S16 LE from this layer).
  - Relies on probe allocation of private data; failure handling is straightforward but essential.
- **Study notes**: Align with `acp_sw_audio_dma.c` channel map to understand which SDW endpoint each DAI instance drives.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/acp_sw_audio_dma.c`
- **Purpose**: SoundWire DMA backend (ACP 6.3/7.0) with multi-endpoint channel table covering Audio/BT/HS across SW0/SW1.
- **Important symbols/config**:
  - Compile gating: only built under `CONFIG_ACP_6_3` or `CONFIG_ACP_7_0`.
  - `DMA_CH_COUNT` differs (8 vs 12).
  - Central mapping table `sw_dev[]` defines per-channel enable/status/fifo/ringbuf/dma/IRQ registers and interrupt bit index.
  - Ops table: `acp_dai_sw_audio_dma_ops`.
- **Dependencies**: ACP register map, notifier, polling helper `poll_for_register_delay`, SOF DMA channel lifecycle.
- **Integration role**: Unified DMA engine for several SW-attached logical devices; abstracts per-channel register differences via table-driven approach.
- **Risks**:
  - Table correctness is critical; wrong entry causes cross-device misrouting.
  - Interrupt handling branches on channel index families (STAT vs STAT1), easy source of integration bugs.
  - Transfer size hardcoded to `64` (commented `ACP_DMA_TRANS_SIZE_128`) indicates potential tuning/compat tradeoff.
- **Study notes**: Start debugging with `sw_dev[channel->index]` mapping validation before deeper runtime tracing.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/interrupt.c`
- **Purpose**: ACP platform interrupt routing, cascade registration, mask/unmask, and low-level enable/disable/init flows.
- **Important symbols/config**:
  - Cascade template `dsp_irq[]` for timer/software/ext levels, including named `"irqsteer1"` on level 5.
  - Routing functions: `acp_intr_route`, `acp_intr_enable`, `acp_intr_disable`, `acp_dsp_sw_intr_enable/disable`.
  - Two handlers: generic `acp_handle_irq()` and special `acp_handle_irq_5()` (forces bit path for level 5 behavior).
- **Dependencies**: SOF interrupt framework (`interrupt_cascade_register`), xtensa arch interrupt APIs, ACP interrupt registers.
- **Integration role**: Root interrupt plumbing for DMA/IPC/WOV events; all driver IRQ paths depend on this setup.
- **Risks**:
  - `platform_interrupt_get_enabled()` is TODO returning `0`.
  - Special-case handling for level 5/STAT1 can mask latent misroutes if assumptions change.
  - Incorrect mask semantics can drop audio-buffer interrupts globally.
- **Study notes**: When diagnosing missing IRQs, inspect routing registers first, then CNTL/CNTL1 masks, then cascade child registration.

---

## FILE: `sources/multimedia/sof/src/drivers/amd/rembrandt/ipc.c`
- **Purpose**: Host<->DSP IPC interrupt handling and message send/complete flow on ACP.
- **Important symbols/config**:
  - Global scratch config pointer `pscratch_mem_cfg`.
  - ISR: `amd_irq_handler()` handles host message/ack flags with semaphore lock (`ACP_AXI2DAGB_SEM_0`).
  - TX path: `ipc_platform_send_msg()` writes mailbox, sets DSP msg flag, triggers host interrupt.
  - Completion path: `ipc_platform_complete_cmd()` sets DSP ack then triggers host; enters interrupt wait loop for `pm_prepare_D3`.
  - `ipc_platform_send_msg_direct()` remains TODO.
- **Dependencies**: SOF IPC core helpers (`sof_ipc_*` flags), mailbox API, ACP SW interrupt registers, wait/interrupt APIs.
- **Integration role**: Core control-plane transport between firmware and host driver; required for topology/control operations.
- **Risks**:
  - Busy-wait lock acquisition and status polling can stall if semaphore behavior is abnormal.
  - Message send returns `-EBUSY` when prior status not cleared; host/firmware sync bugs surface here first.
  - Direct-message path unimplemented.
- **Study notes**: Trace lifecycle in order: host interrupt -> flag decode -> ack/msg clear -> process schedule -> complete_cmd trigger.

