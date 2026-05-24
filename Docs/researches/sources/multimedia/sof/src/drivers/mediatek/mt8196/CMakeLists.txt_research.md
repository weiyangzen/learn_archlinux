# Research: sources/multimedia/sof/src/drivers/mediatek/mt8196/CMakeLists.txt

Source group: `group-025851-fb1424392773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/CMakeLists.txt`
- **Purpose:** Registers MT8196 driver sources into the SOF build target via `add_local_sources(sof ...)`.
- **Important symbols/configuration:** Source list is explicit: `interrupt.c`, `intc.c`, `intc_map.c`, `ipc.c`, `timer.c`.
- **Dependencies:** Relies on SOF CMake macro `add_local_sources`; no conditional guards here.
- **Integration role:** Build-time aggregation point for the MT8196 platform interrupt/IPC/timer stack.
- **Risks:** Missing file in this list silently excludes platform behavior; no per-feature toggles in this file.
- **Study notes:** Use this file first to identify the platform driver surface and trace runtime paths.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/intc.c`
- **Purpose:** Implements MT8196 interrupt-controller state initialization and per-IRQ enable/disable/mask/unmask operations.
- **Important symbols/configuration:** `intc_desc` (software mirror of IRQ/group/polarity state), `intc_init()`, `intc_irq_enable()`, `intc_irq_disable()`, `intc_irq_mask()`, `intc_irq_unmask()`.
- **Dependencies:** Uses platform register macros/functions (`INTC_IRQ_*`, `io_reg_write`, `io_reg_update_bits`), mapping array `irq2grp_map` (from `intc_map.c`), constants like `IRQ_MAX_CHANNEL`, `INTC_GRP_NUM`, `INTC_POL_*`.
- **Integration role:** Hardware-facing backend called by higher-level interrupt code (`interrupt.c`) to program INTC routing and polarity.
- **Risks:** Group validation depends on map correctness; `NO_GRP` entries rely on bounds checks to reject invalid routing; no locking around `intc_desc` updates suggests single-core/serialized assumption.
- **Study notes:** Read with `platform/drivers/intc.h` to resolve register layout/macros and validate bit/word addressing math.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/intc_map.c`
- **Purpose:** Defines static interrupt topology/mapping tables for MT8196.
- **Important symbols/configuration:** `grp_pri[]` (group priorities), `irq2grp_map[]` (IRQ channel to INTC group), `grp2hifi_irq_map[]` (INTC group to HiFi IRQ line mapping).
- **Dependencies:** IRQ enum values (`*_IRQn`) and group constants (`INTC_GRP*`, `NO_GRP`, priority level macros).
- **Integration role:** Data-only configuration consumed by INTC and interrupt-cascade setup logic.
- **Risks:** Sparse designated initialization means unmapped IRQs default to 0 unless explicitly set; `NO_GRP` entries must be handled everywhere to avoid accidental enable.
- **Study notes:** Cross-check with SoC interrupt spec and DSP mailbox/timer IRQ assignments to catch routing mismatches early.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/interrupt.c`
- **Purpose:** Connects SOF generic interrupt framework to MT8196 cascade/group interrupt behavior.
- **Important symbols/configuration:** `mtk_irq_mask/unmask`, `mtk_irq_group_pending_status`, `mtk_handle_group_pending_irq`, `dsp_irq[]` (currently one cascade entry for mailbox), `platform_interrupt_init`, `interrupt_mask/unmask`.
- **Dependencies:** SOF interrupt core (`interrupt_cascade_register`, `interrupt_get_parent`, `interrupt_get_irq`), INTC APIs (`intc_init`, `intc_irq_enable/disable`), register access for mailbox pending/status.
- **Integration role:** Runtime dispatcher from parent IRQ line to child handlers; bridges platform IRQ numbering to SOF interrupt registration.
- **Risks:** Hardcoded mappings (`MTK_DSP_IRQ_MBOX_C0 -> intc irq 6`, handler only defined for line `2`) are brittle; pending-bit scan capped to 32 (`PENDING_IRQ_INDEX_MAX`) assumes status width; error path logs “No pending irq” on spurious parent IRQ.
- **Study notes:** Verify mailbox group/index constants across `intc_map.c` and platform headers; audit whether additional groups/parents are expected but not yet implemented.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/ipc.c`
- **Purpose:** Implements MT8196 mailbox-based host<->DSP IPC transport, task scheduling hook, and notification flow control.
- **Important symbols/configuration:** `mbox0_handler`, `mbox1_handler`, `trigger_irq_to_host_rsp/req`, `ipc_platform_do_cmd`, `ipc_platform_send_msg`, `platform_ipc_init`; `local_ipc` singleton pointer.
- **Dependencies:** SOF IPC core (`ipc_cmd`, `ipc_schedule_process`, task init), mailbox/reg APIs (`MTK_ADSP_MBOX_*`), interrupt framework (`interrupt_register/enable`), optional host page table path under `CONFIG_HOST_PTABLE`.
- **Integration role:** Primary control-plane link to host; receives AP commands on mailbox0 and sends DSP notifications/responses via mailbox out registers.
- **Risks:** `local_ipc` global implies single-instance assumption; notification pending flag can stall sends (`-EBUSY`) if mailbox1 ack path fails; panic-heavy init paths reduce graceful degradation.
- **Study notes:** Trace mailbox protocol comments against host driver behavior; confirm mbox IRQ IDs from `mtk_irq_group_id()` resolve consistently.

## FILE: `sources/multimedia/sof/src/drivers/mediatek/mt8196/timer.c`
- **Purpose:** Implements MT8196 platform timer operations, timestamp helpers, and timer IRQ registration/control.
- **Important symbols/configuration:** `platform_timer_set/get/start/stop/clear`, `platform_timer_handler`, `timer_register/enable/disable`; uses OSTIMER 13 MHz source converted to 26 MHz domain (`<< 1`).
- **Dependencies:** Timer register macros (`MTK_TIMER_*`, `MTK_OSTIMER_*`), interrupt APIs, component position APIs for host/DAI timestamps.
- **Integration role:** Scheduling/timebase backend for SOF runtime and stream position wallclock reporting.
- **Risks:** Hardcoded unmask/mask of IRQ `8` in `timer_enable/disable` bypasses per-timer mapping; `timer->id > NR_TMRS` boundary check may permit `== NR_TMRS` depending on enum design; mixed-width arithmetic (`ticks_set` is `uint32_t`) can truncate large deltas.
- **Study notes:** Validate timer IRQ routing against INTC map and check whether OSTIMER conversion assumptions hold on all MT8196 clock configurations.

