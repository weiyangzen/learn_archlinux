# Research: sources/multimedia/sof/src/drivers/amd/vangogh/acp_dmic_dma.c

Source group: `group-025837-a387b581d0eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/drivers/amd/vangogh/CMakeLists.txt`
- **Purpose:** Registers Vangogh AMD ACP driver sources into `sof` build via `add_local_sources`.
- **Important config:** Includes core ACP DMA (`acp_dma.c`), DAI frontends (`acp_sp_dai.c`, `acp_hs_dai.c`), DAI DMA backends (`acp_sp_dma.c`, `acp_hs_dma.c`, `acp_bt_dma.c`, `acp_dmic_dma.c`), plus `interrupt.c` and `ipc.c`.
- **Dependencies:** CMake target `sof`; compile inclusion determines platform feature availability.
- **Integration role:** Defines the platform driver surface assembled for Vangogh.
- **Risks:** File list is the single source of truth for build inclusion; omission/misorder can silently drop platform functionality.
- **Study notes:** Use this as entry map when tracing symbol ownership across Vangogh ACP stack.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_bt_dma.c`
- **Purpose:** Bluetooth TDM DMA engine ops (`acp_dai_bt_dma_ops`) for cyclic playback/capture.
- **Important symbols/config:** `BT_FIFO_SIZE=768`, `ACP_BT_DMA_TRANS_SIZE=128` (uses `ACP_DMA_TRANS_SIZE_128` register value), `ACP_DRAM_PHY_TRNS`, static `prev_tx_pos/prev_rx_pos/bt_buff_size`.
- **Dependencies:** ACP register map (`ACP_BTTDM_*`, `ACP_BT_*`), scratch memory FIFO buffers, SOF DMA/notifier framework, clock scaling via `acp_change_clock_notify()`.
- **Integration role:** Handles channel lifecycle, configures BT FIFO/ringbuffer/DMA size/watermark, raises copy callbacks, and manages ACP DSP0 audio buffer interrupt bits.
- **Risks:** Global static position/buffer state is shared across channels; `status/pause/release` are effectively stubs; fallback `get_data_size` returns half-buffer (coarse scheduling) when descriptor split is enabled/disabled path differs.
- **Study notes:** Compare with SP/HS DMA implementations: structure is nearly parallel, so behavior differences are mostly register selection and FIFO sizing.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_dma.c`
- **Purpose:** Generic ACP DMA descriptor programming/reconfiguration for host-memory <-> local-memory paths.
- **Important symbols/config:** `amd_dma_reconfig()`, `dma_setup()`, `acp_dma_get_attribute()`, `DMA_TRACE_CHANNEL` handling, use of scratch-memory descriptor pool `acp_cfg_dma_descriptor`.
- **Dependencies:** Platform ACP DMA registers (`ACP_DMA_*`), scratch config (`phy_offset`, `syst_buff_size`, descriptor base), per-channel private config (`acp_dma_chan_data`).
- **Integration role:** Builds descriptor chains, handles wrap-around for system/host circular buffers, primes channel control and descriptor start/count/prio.
- **Risks:** Descriptor offset accumulation uses `buff_size = elem.size` (not cumulative), which can misaddress multi-descriptor layouts; repeated `trns_cnt` writes are redundant and can hide logic mistakes; wrap/head/tail math is fragile and central to underrun/overrun behavior.
- **Study notes:** This file is core for non-DAI ACP DMA correctness; unit-style validation of wrap cases is high value.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_dmic_dma.c`
- **Purpose:** DMIC/WoV DMA control helpers for start/stop/config/attributes.
- **Important symbols/config:** `acp_dmic_dma_start/stop/set_config/get_attribute`, global `dmic_rngbuff_size`, 500ms timeout loops around `ACP_WOV_PDM_DMA_ENABLE` status.
- **Dependencies:** WoV/DMIC registers (`ACP_WOV_*`), HS I/F state (`ACP_HSTDM_*`) for shared clock gating decisions, timer API for timeout.
- **Integration role:** Enables/disables PDM + DMA, configures ring buffer and watermark, coordinates ACP clock and clock mux transitions.
- **Risks:** `set_config` accepts both `DMA_DIR_DEV_TO_MEM` and `DMA_DIR_MEM_TO_DEV` but always programs receive ringbuffer path; direction semantics may be too permissive. Global buffer-size state is not per-channel.
- **Study notes:** Clock/mux interactions are coupled to HS activity and PDM enable state; verify power-state race behavior under concurrent streams.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_hs_dai.c`
- **Purpose:** HS DAI driver definition (`acp_hsdai_driver`) and minimal control hooks.
- **Important symbols/config:** `hsdai_set_config()` programs `ACP_I2STDM2_MSTRCLKGEN = 0x40081`; fixed hw params (`rate/channels/S16_LE/interleaved`).
- **Dependencies:** SOF DAI framework, ACP DAI platform data for FIFO/handshake, interrupt layer (`interrupt_get_irq` with `"irqsteer1"`).
- **Integration role:** Connects topology DAI endpoints to HS DMA device (`DMA_DEV_HS`, `DMA_CAP_HS`).
- **Risks:** `probe/remove/trigger` are no-op placeholders; hardcoded clock-gen value and fixed stream params limit flexibility.
- **Study notes:** Useful as control-plane shim; actual data movement/interrupt behavior lives in HS DMA + platform interrupt files.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_hs_dma.c`
- **Purpose:** HS TDM DMA ops (`acp_dai_hs_dma_ops`) for playback/capture.
- **Important symbols/config:** `HS_FIFO_SIZE=512`, `HS_IER_DISABLE`, `ACP_DRAM_PHY_TRNS`; static `prev_*`/`hs_buff_size`.
- **Dependencies:** HS/I2S/DMIC ACP registers (`ACP_HSTDM_*`, `ACP_I2STDM_*`, `ACP_WOV_*`, `ACP_HS_*`), scratch FIFO buffers, notifier/event path, ACP DSP0 interrupt registers.
- **Integration role:** Channel allocation, stream start/stop with shared-clock coordination, FIFO/ringbuffer setup, interrupt mask/clear/status, size reporting.
- **Risks:** Shared static runtime state across channels; `status/pause/release` stubs; stop path has cross-interface gating complexity (HS+SP+PDM) that can cause clock-state bugs.
- **Study notes:** Good reference implementation for Vangogh DAI DMA patterns; compare line-by-line with SP/BT for divergences.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_sp_dai.c`
- **Purpose:** Speaker/I2S DAI driver definition (`acp_spdai_driver`) with minimal hooks.
- **Important symbols/config:** `spdai_set_config()` sets `ACP_I2STDM0_MSTRCLKGEN = 0x40081`; fixed params same as HS DAI.
- **Dependencies:** SOF DAI framework and platform DAI metadata for FIFO/handshake.
- **Integration role:** Binds topology SP DAI endpoints to SP DMA engine (`DMA_DEV_SP`, `DMA_CAP_SP`).
- **Risks:** `probe/remove/trigger` no-op; hardcoded format/rate/channels.
- **Study notes:** Thin control wrapper; stream behavior is dominated by `acp_sp_dma.c`.

### `sources/multimedia/sof/src/drivers/amd/vangogh/acp_sp_dma.c`
- **Purpose:** SP(I2S) DMA helpers for start/stop/config/size/attrs/interrupt control.
- **Important symbols/config:** static `prev_tx_pos/prev_rx_pos/sp_buff_size`; `ACP_DRAM_PHY_TRNS`; uses `SP_FIFO_SIZE`, `SP_IER_DISABLE`, `ACP_DMA_TRANS_SIZE_128`.
- **Dependencies:** I2S + HS ACP registers for clock gating interaction, scratch FIFO buffers, SOF DMA IRQ + notifier conventions.
- **Integration role:** Programs SP FIFO/ringbuffer paths, controls I2S TX/RX enable and watermark interrupts, reports available/free data to scheduler.
- **Risks:** No channel lifecycle ops in this file (likely provided elsewhere), so integration assumes external wrapper; half-buffer fallback in `get_data_size` is coarse; shared static state is not channel-isolated.
- **Study notes:** Important for audio-buffer interrupt semantics (`ACP_DSP0_INTR_CNTL/STAT`) and power transitions via `acp_change_clock_notify`.

### `sources/multimedia/sof/src/drivers/amd/vangogh/interrupt.c`
- **Purpose:** Platform interrupt routing, cascade registration, mask/unmask, and ACP interrupt enable/disable/ack plumbing.
- **Important symbols/config:** `dsp_irq[]` cascade template (timer/software/ext levels), named cascade `"irqsteer1"` on `IRQ_NUM_EXT_LEVEL5`, routing in `acp_intr_route()`.
- **Dependencies:** Xtensa arch interrupt APIs, SOF irq cascade framework, ACP DSP interrupt control/status registers, CPU/core mask + spinlocks.
- **Integration role:** Central interrupt backbone used by DMA/IPC paths and DAI handshake lookup.
- **Risks:** `acp_handle_irq_5()` force-sets `bit = 5` (hardcoded), effectively ignoring decoded status bit; `acp_irq_get_status()` returns full register regardless of `index` (except `>7` guard); `platform_interrupt_get_enabled()` is TODO and always returns `0`.
- **Study notes:** This file has the highest correctness risk in the group; verify irq demux intent and whether hardcoding is temporary or silicon-specific workaround.

### `sources/multimedia/sof/src/drivers/amd/vangogh/ipc.c`
- **Purpose:** AMD platform IPC interrupt handling and host/DSP doorbell messaging.
- **Important symbols/config:** global scratch config pointer `pscratch_mem_cfg`; `amd_irq_handler()`, `ipc_platform_complete_cmd()`, `ipc_platform_send_msg()`.
- **Dependencies:** ACP SW interrupt/status/trigger registers, semaphore register `ACP_AXI2DAGB_SEM_0`, SOF IPC flags (`sof_ipc_*`), mailbox write path, scheduler (`ipc_schedule_process`).
- **Integration role:** Handles host->DSP msg/ack interrupts, performs mutual exclusion via ACP semaphore, triggers DSP->host interrupts after command completion or outbound msg.
- **Risks:** Busy-wait loops on semaphore/status without timeout can stall under abnormal hardware state; send path returns `0` even when host status blocks transmission (silent drop semantics); direct-send API is TODO.
- **Study notes:** Pair with `interrupt.c` to understand end-to-end IRQ path; correctness depends on strict flag ordering and ACK clearing discipline.

