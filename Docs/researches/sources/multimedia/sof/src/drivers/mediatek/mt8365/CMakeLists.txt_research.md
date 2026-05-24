# Research: sources/multimedia/sof/src/drivers/mediatek/mt8365/CMakeLists.txt

Source group: `group-025852-a4c01a1a2466`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8365/CMakeLists.txt`
- **Purpose**: Registers MT8365 platform driver sources into SOF build for this directory.
- **Important symbols/config**: `add_local_sources(sof ipc.c timer.c interrupt.c)`; target/module is `sof`.
- **Dependencies**: Relies on SOF build macros/CMake plumbing elsewhere; no local conditions/flags in this file.
- **Integration role**: Ensures IPC, timer, and interrupt platform implementations are compiled together for MT8365.
- **Risks**: No per-feature gating here; feature toggles must be handled in source via `#if` config guards.
- **Study notes**: Cross-check parent CMake for when this directory is selected (SoC/board Kconfig path).

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8365/interrupt.c`
- **Purpose**: MT8365 interrupt controller glue for SOF, including cascade-group IRQ dispatch.
- **Important symbols/config**:
  - `PENDING_IRQ_INDEX_MAX` (`10`) bounds pending-bit scan loop.
  - `mtk_irq_mask/unmask()` handle direct IRQ vs cascade (`IRQ_EXT_GROUP1_BASE`) using `RG_DSP_IRQ_EN`.
  - `mtk_irq_group_pending_status()` reads `RG_DSP_IRQ_STATUS` and masks with `IRQ_EXT_MASK`.
  - `mtk_handle_group_pending_irq()` iterates set bits (`ffs`) and dispatches child handlers under `cascade->lock`.
  - `dsp_irq[]`: single cascade template (`mtk_ext_irq`, group1).
  - Public platform hooks: `platform_interrupt_init/set/clear`, `interrupt_mask/unmask`, `mtk_irq_group_id`.
- **Dependencies**: SOF interrupt framework (`irq_desc`, `irq_cascade_desc`, `interrupt_cascade_register`, `interrupt_get_parent`), register macros from platform headers, spinlocks/list APIs.
- **Integration role**: Bridges hardware IRQ status/enable registers to SOF’s generic interrupt/cascade model.
- **Risks**:
  - Hardcoded single group path; other groups/IRQs will log “Invalid interrupt”.
  - `platform_interrupt_get_enabled()` is stubbed (`0`).
  - Assumes pending-bit index mapping aligns with `IRQ_EXT_GROUP1_BIT_OFFSET`; bad offsets can misindex child lists.
  - No explicit status clear in group handler; correctness depends on child/device-specific ACK behavior.
- **Study notes**: Verify numeric relationships among `IRQ_EXT_*` macros and `PENDING_IRQ_INDEX_MAX`; confirm whether hardware status is level/edge and where ACK happens.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8365/ipc.c`
- **Purpose**: Host-DSP IPC transport for MT8365 using mailbox registers + IRQ signaling.
- **Important symbols/config**:
  - `local_ipc` global used by ISR path.
  - `irq_handler()` reads `SRAM_REG_OP_CPU2DSP`, handles `ADSP_IPI_OP_RSP` and `ADSP_IPI_OP_REQ`, clears `CPU2DSP_IRQ`, schedules IPC processing.
  - `trigger_irq_to_host_rsp/req()` write `SRAM_REG_OP_DSP2CPU` then raise host IRQ via `DSP_RG_INT2CIRQ`.
  - `ipc_platform_send_msg()` enforces single outstanding notification (`is_notification_pending`, `-EBUSY`).
  - `ipc_platform_complete_cmd()` enters low-power wait loop while `pm_prepare_D3` is true.
  - `CONFIG_HOST_PTABLE` path allocates host page table buffer + DMA channel.
  - `platform_ipc_init()` initializes IPC task and registers IRQ from `mtk_irq_group_id(LX_MCU_IRQ_B)`.
- **Dependencies**: SOF IPC core/scheduler, mailbox/dma alloc APIs, RTOS interrupt/task/spinlock/panic, platform register definitions.
- **Integration role**: Implements platform-specific wire protocol for command/reply and notifications between host and DSP.
- **Risks**:
  - `ipc_platform_send_msg_direct()` is TODO (feature gap).
  - `local_ipc` shared ISR state has no explicit synchronization (likely acceptable if single-core ISR model, but implicit).
  - `platform_ipc_init()` does not check return values from `interrupt_register/interrupt_enable`.
  - `pm_prepare_D3` loop can stall indefinitely if flag is not cleared by PM flow.
- **Study notes**: Confirm IRQ clear semantics of `io_reg_update_bits(..., CPU2DSP_IRQ, 0)` and expected ordering with mailbox register writes.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8365/timer.c`
- **Purpose**: MT8365 timer control and stream timestamp helpers for SOF components.
- **Important symbols/config**:
  - Timer lifecycle: `platform_timer_start/stop/clear`, `platform_timer_set/get/get_atomic`.
  - Uses `NR_TMRS` bounds check, timer regs (`TIMER_CON`, `TIMER_CNT_VAL`), control bits (`TIMER_IRQ_*`, `TIMER_ENABLE_BIT`).
  - `platform_timer_get()` reads `CNTCV_L` then `CNTCV_H` (required ordering documented in comment).
  - Stream timing helpers: `platform_host_timestamp`, `platform_dai_timestamp`, `platform_dai_wallclock`.
  - Registration path: `timer_register()` currently supports only `OSTIMER0`; IRQ callbacks via `interrupt_register`.
- **Dependencies**: SOF timer abstraction, component position API (`comp_position`), interrupt framework, platform timer register macros.
- **Integration role**: Provides hardware timer backend and propagates DMA/DAI timing info into SOF IPC stream position reporting.
- **Risks**:
  - `platform_timer_get()` returns `-EINVAL` in `uint64_t` context on bad ID (wraps to large value).
  - `platform_timer_set()` wrap calculation (`UINT64_MAX - time + ticks`) may have edge/off-by-one sensitivity.
  - `core` arg in `timer_enable/disable` ignored; uses `cpu_get_id()` directly.
  - Only one timer ID supported in `timer_register`, limiting extensibility.
- **Study notes**: Validate wraparound math against SOF timer expectations and audit consumers for invalid-ID behavior with unsigned return values.

