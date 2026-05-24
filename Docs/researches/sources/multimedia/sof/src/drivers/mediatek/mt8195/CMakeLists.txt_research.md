# Research: sources/multimedia/sof/src/drivers/mediatek/mt8195/CMakeLists.txt

Source group: `group-025850-6e644fd1b9af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/multimedia/sof/src/drivers/mediatek/mt8195/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/mediatek/mt8195/CMakeLists.txt)
- **Purpose:** Registers MT8195 driver-local sources into SOF build.
- **Important symbols/configuration:** `add_local_sources(sof ipc.c timer.c interrupt.c)` ties this platform slice to target `sof`.
- **Dependencies:** SOF CMake infrastructure providing `add_local_sources`.
- **Integration role:** Build-time glue; ensures IPC, timer, and interrupt platform implementations are compiled together.
- **Risks:** Missing file in this list would silently drop platform functionality at link/runtime.
- **Study notes:** Use this file as the entrypoint for “what code defines MT8195 platform behavior” in this directory.

### FILE: [sources/multimedia/sof/src/drivers/mediatek/mt8195/interrupt.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/mediatek/mt8195/interrupt.c)
- **Purpose:** Implements MT8195 interrupt controller integration, including cascade domains and mask/unmask operations.
- **Important symbols/configuration:** `irq_mask_all`, `mtk_irq_mask`, `mtk_irq_unmask`, `mtk_get_irq_interrupts`, `mtk_handle_irq`, `dsp_irq[]`, `mtk_get_irq_domain_id`, `platform_interrupt_init`, `interrupt_mask/unmask`.
- **Dependencies:** SOF/RTOS interrupt abstractions (`interrupt_cascade_register`, `interrupt_get_parent`), platform IRQ register macros (`RG_DSP_IRQ_EN`, `DSP_IRQ_EN`, status regs), list/spinlock utilities, CPU ID helpers.
- **Integration role:** Bridges generic SOF interrupt APIs to MT8195 hardware domains (direct DSP interrupts + cascaded external domains).
- **Risks:** `platform_interrupt_get_enabled()` is a stub (`0`); potential semantic mismatch if callers expect real state. Direct-path mask/unmask ignores `core`. Unhandled child IRQ disables that bit, which can hide recurring faults if not explicitly re-enabled.
- **Study notes:** Understand encoded IRQ format (`GET_INTLEVEL`, `GET_INTERRUPT_ID`) and domain-offset mapping first; most behavior depends on that translation.

### FILE: [sources/multimedia/sof/src/drivers/mediatek/mt8195/ipc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/mediatek/mt8195/ipc.c)
- **Purpose:** Implements host-DSP IPC transport for MT8195 mailboxes, request/response signaling, and IPC task scheduling hooks.
- **Important symbols/configuration:** `mbox0_handler`, `mbox1_handler`, `trigger_irq_to_host_rsp/req`, `ipc_platform_do_cmd`, `ipc_platform_complete_cmd`, `ipc_platform_send_msg`, `platform_ipc_init`, `local_ipc`, `is_notification_pending`.
- **Dependencies:** SOF IPC core (`ipc_cmd`, `ipc_schedule_process`), mailbox I/O APIs, interrupt APIs, scheduler/task APIs, optional host page-table path (`CONFIG_HOST_PTABLE`, DMA alloc/get).
- **Integration role:** Runtime control plane between host driver and firmware command handling.
- **Risks:** Single global `local_ipc` assumes one active IPC context. Notification backpressure depends on host ack (`mbox1_handler`) clearing `is_notification_pending`; missed ack can stall sends with `-EBUSY`. `ipc_platform_send_msg_direct()` is unimplemented TODO.
- **Study notes:** Trace IRQ flow end-to-end: host write -> `mbox0_handler` -> scheduled IPC processing -> response IRQ; and DSP async message flow via `is_notification_pending`.

### FILE: [sources/multimedia/sof/src/drivers/mediatek/mt8195/timer.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/mediatek/mt8195/timer.c)
- **Purpose:** Provides MT8195 timer control, timer IRQ registration/handling, and timestamp helpers for host/DAI streams.
- **Important symbols/configuration:** `platform_timer_start/stop/set/get/clear`, `platform_timer_register`, `timer_register`, `platform_timer_handler`, `platform_host_timestamp`, `platform_dai_timestamp`; 13MHz OS timer converted to 26MHz domain via `<< 1`.
- **Dependencies:** Platform timer register macros (`CNTCR`, `OSTIMER_CUR_*`, `TIMER_*`), SOF interrupt/timer abstractions, component position APIs (`comp_position`), stream timestamp structs.
- **Integration role:** Timebase and timeout scheduling substrate used by stream position reporting and timed work.
- **Risks:** `platform_timer_get()` returns `-EINVAL` in `uint64_t` context on bad ID (wrap risk). `timer_unregister/enable/disable` use `timer->irq` directly, while register path maps IRQ via `mtk_get_irq_domain_id()`; verify IRQ identity consistency. `ticks_set` is `uint32_t`, so large deltas are truncated to hardware width.
- **Study notes:** Key nuance is dual clock-domain handling (13M counter, 26M interrupt timer) and stable 64-bit read pattern (`high-low-high`) on non-atomic Xtensa reads.

