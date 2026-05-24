# Research: sources/multimedia/sof/src/drivers/mediatek/mt818x/CMakeLists.txt

Source group: `group-025849-775abbfc8f30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/src/drivers/mediatek/mt818x/CMakeLists.txt`
- **Purpose**: Declares MediaTek MT818x platform driver sources to build into SOF local target.
- **Important symbols/config**:
  - `add_local_sources(sof interrupt.c ipc.c timer.c)` wires the three platform driver units.
- **Dependencies**: Relies on SOF CMake infrastructure (`add_local_sources`) and the `sof` target existing upstream.
- **Integration role**: Build-time glue; without this entry, MT818x interrupt/IPC/timer platform hooks are not linked.
- **Risks**:
  - Missing new source files here will silently omit platform functionality.
  - Ordering is minimal risk here, but accidental target name change (`sof`) would break inclusion.
- **Study notes**:
  - This file is purely declarative; behavioral analysis lives in the three C sources.

---

### `sources/multimedia/sof/src/drivers/mediatek/mt818x/interrupt.c`
- **Purpose**: Implements MT818x interrupt controller integration, including cascade/group IRQ handling for mailbox-driven DSP interrupts.
- **Important symbols/config**:
  - `mtk_irq_init()`: disables ADSP IRQs and masks outbound IRQ lines at boot.
  - `mtk_irq_mask()` / `mtk_irq_unmask()`: low-level enable-bit control in `MTK_ADSP_IRQ_EN`; currently special-cases `MTK_DSP_IRQ_MAILBOX`.
  - `mtk_irq_group_pending_status()`: reads group status from `MTK_ADSP_IRQ_STATUS` + mailbox pending bits (`MTK_MBOX_IRQ_IN`).
  - `mtk_get_pending_index()`: iterates pending bitfield using `ffs`.
  - `mtk_handle_group_pending_irq()`: dispatches child handlers under `cascade->lock`, filtered by `cpu_mask`.
  - `dsp_irq[]`: one cascade template (`mtk_irq_mailbox`, IRQ `MTK_DSP_IRQ_MAILBOX`, handler `irqhandler_2`).
  - Public hooks: `platform_interrupt_init/set/clear/get_enabled`, `interrupt_mask/unmask`, `mtk_irq_group_id`.
- **Dependencies**:
  - SOF RTOS interrupt framework (`interrupt_cascade_register`, `interrupt_get_parent`, `interrupt_get_irq`, etc.).
  - Platform register definitions/macros (`MTK_*`).
  - Spinlock/list primitives for child IRQ fanout.
- **Integration role**:
  - Bridges hardware IRQ status registers into SOF’s generic cascade IRQ model.
  - Provides lookup path used by IPC (`mtk_irq_group_id`) to obtain concrete IRQ IDs for mailbox sub-interrupts.
- **Risks**:
  - `platform_interrupt_get_enabled()` always returns `0`; callers expecting real state could misbehave.
  - Error logging on unhandled pending IRQs suggests potential silent functional gaps if child registration is incomplete.
  - Mask/unmask path handles only known mailbox parent IRQ explicitly; unsupported IRQ values are logged and ignored.
- **Study notes**:
  - The design is a parent mailbox IRQ + child bitfield demux model.
  - Check how `MTK_MAX_IRQ_NUM` mapping aligns with global IRQ namespace to avoid wrong `mtk_irq_group_id()` translation.

---

### `sources/multimedia/sof/src/drivers/mediatek/mt818x/ipc.c`
- **Purpose**: Implements MT818x IPC transport between host AP and DSP via mailbox registers and SOF IPC scheduler/tasking.
- **Important symbols/config**:
  - `local_ipc`: module-global IPC pointer used by IRQ handlers.
  - `mbox0_handler()`: clears incoming mailbox0 command and schedules IPC command processing.
  - `mbox1_handler()`: clears mailbox1 and drops notification-pending flag.
  - `trigger_irq_to_host_rsp()/req()`: writes `ADSP_IPI_OP_RSP/REQ` to outbound mailbox command regs.
  - `ipc_platform_do_cmd()`: validates mailbox payload then dispatches `ipc_cmd`.
  - `ipc_platform_complete_cmd()`: signals host response and waits while `pm_prepare_D3` is active.
  - `ipc_platform_send_msg()`: one-at-a-time notification send with `is_notification_pending` backpressure (`-EBUSY`).
  - `platform_ipc_init()`: optional host page-table buffer/DMA setup (`CONFIG_HOST_PTABLE`), task init, mailbox IRQ mapping/registration.
- **Dependencies**:
  - SOF IPC core (`ipc_cmd`, scheduler, message structs).
  - Mailbox + register I/O APIs (`mailbox_validate`, `mailbox_dspbox_write`, `io_reg_*`).
  - Interrupt layer and MT818x IRQ mapping (`mtk_irq_group_id`, `interrupt_register/enable`).
  - Optional DMA path for host page tables.
- **Integration role**:
  - Central platform transport binding for command/response and DSP-initiated notifications.
  - Couples mailbox interrupt flow to SOF task-based IPC command execution.
- **Risks**:
  - `ipc_platform_send_msg_direct()` is TODO; any flow expecting direct-send support is unimplemented.
  - Global `local_ipc` assumes single IPC instance; multi-instance scaling would need redesign.
  - Panic-on-init-failure strategy is robust for firmware integrity but hard-fails boot on resource/IRQ issues.
- **Study notes**:
  - Mailbox channel semantics are explicitly documented in comments; useful anchor for tracing AP<->DSP handshake.
  - Review host notification clearing path (`mbox1_handler`) when debugging stuck `-EBUSY` sends.

---

### `sources/multimedia/sof/src/drivers/mediatek/mt818x/timer.c`
- **Purpose**: Provides MT818x platform timer operations (start/stop/set/get/IRQ handling) and timestamp helpers for host/DAI position reporting.
- **Important symbols/config**:
  - `platform_timer_start()/stop()`: programs timer clock source, enable bits, IRQ enable/disable.
  - `platform_timer_set()`: computes relative timeout from OSTIMER current value and arms timer IRQ.
  - `platform_timer_get()`: stable 64-bit OSTIMER read via high-low-high retry, then converts 13M counter to 26M units (`<< 1`).
  - `platform_timer_handler()`: clears/disable IRQ+timer then invokes registered callback.
  - `timer_register()/unregister()/enable()/disable()`: glue into SOF interrupt subsystem.
  - Timestamp helpers:
    - `platform_host_timestamp()`: host DMA position validity flags.
    - `platform_dai_timestamp()`: DAI position + wallclock delta + flags.
    - `platform_dai_wallclock()`: raw wallclock fetch.
- **Dependencies**:
  - Platform timer register macros (`MTK_TIMER_*`, `MTK_OSTIMER_*`).
  - SOF timer/interrupt abstractions (`struct timer`, `interrupt_*`, `timer_get_system`).
  - Audio component position API (`comp_position`) and IPC stream position flags.
- **Integration role**:
  - Supplies the timing backbone for scheduling/timeouts and stream timestamp reporting on MT818x.
  - Connects hardware timer interrupts to SOF timer callback lifecycle.
- **Risks**:
  - ID bounds checks use `timer->id > NR_TMRS`; if valid IDs are `0..NR_TMRS-1`, `== NR_TMRS` may slip through.
  - `ticks_set` is `uint32_t` while derived from 64-bit arithmetic; long intervals may truncate by hardware design, but this should match expected timer width.
  - `timer_enable/disable` ignore the `core` argument and use `cpu_get_id()` directly.
- **Study notes**:
  - Counter-domain conversion (13M OSTIMER to 26M logic) is a key detail for interpreting timeout math.
  - Wallclock in `platform_dai_timestamp()` is transformed into elapsed time (`now - previous`), not absolute timestamp.

