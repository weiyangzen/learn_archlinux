# Research: sources/multimedia/sof/src/drivers/imx/interrupt-irqsteer.c

Source group: `group-025841-e2caca1abb73`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/multimedia/sof/src/drivers/imx/CMakeLists.txt](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/CMakeLists.txt)
- **Purpose:** Build selection for i.MX driver units in SOF.
- **Important symbols/config:** Always compiles `sai.c`, `ipc.c`, `timer.c`; conditionally adds `edma.c`, `esai.c`, `sdma.c`, `micfil.c`, and one interrupt backend (`interrupt-irqsteer.c` or `interrupt-generic.c`) via `CONFIG_IMX_*`.
- **Dependencies:** Kconfig symbols must be set consistently with platform capabilities.
- **Integration role:** Top-level composition point for i.MX driver surface.
- **Risks:** `IMX_INTERRUPT_IRQSTEER`/`IMX_INTERRUPT_GENERIC` exclusivity is implied by `if/elseif`, but Kconfig itself does not enforce strict mutual exclusion.
- **Study notes:** This file is the quickest map of what runtime subsystems exist on a given i.MX firmware build.

## FILE: [sources/multimedia/sof/src/drivers/imx/Kconfig](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/Kconfig)
- **Purpose:** Declares i.MX driver feature toggles.
- **Important symbols/config:** `IMX_EDMA`, `IMX_SDMA`, `IMX_ESAI`, `IMX_MICFIL`, `IMX_INTERRUPT_IRQSTEER`, `IMX_INTERRUPT_GENERIC`, `HAVE_SDMA_FIRMWARE`; `IMX_MICFIL` selects `HAVE_SDMA_FIRMWARE`.
- **Dependencies:** Most features depend on `IMX`; MICFIL adds SDMA firmware requirement.
- **Integration role:** Governs compile-time inclusion and some behavior contracts (notably SDMA firmware loading support).
- **Risks:** Interrupt backend options are `bool` without explicit `depends on`/`choice`, so invalid combinations are possible unless constrained elsewhere.
- **Study notes:** Check board defconfig for real platform intent; this file alone does not encode all legality rules.

## FILE: [sources/multimedia/sof/src/drivers/imx/edma.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/edma.c)
- **Purpose:** eDMA controller implementation of SOF `dma_ops`.
- **Important symbols/config:** `edma_ops`; state machine (`INIT/READY/PREPARE/ACTIVE/PAUSED`); `edma_encode_tcd_attr()` width mapping; `edma_setup_tcd()` programs hardware TCD; `DMA_ATTR_*` support; `EDMA_BUFFER_PERIOD_COUNT`.
- **Dependencies:** SOF DMA core, notifier framework, EDMA register macros, platform address translation (`local_to_host`), optional DAI handshake/DMAMUX path on `CONFIG_IMX8ULP` or `CONFIG_IMX93_A55`.
- **Integration role:** Data mover for SAI/ESAI/etc. when EDMA backend is selected; emits `NOTIFIER_ID_DMA_COPY` events.
- **Risks:** Only cyclic non-scatter ping-pong (exactly 2 contiguous equal buffers) is supported; unsupported configs fail. `pause/release` note TODO semantics. `assert(size >= 4)` can hard-fail if assumptions break.
- **Study notes:** Key constraints are encoded in `edma_validate_nonsg_config()` and `edma_set_config()`; start there before debugging transfer setup failures.

## FILE: [sources/multimedia/sof/src/drivers/imx/esai.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/esai.c)
- **Purpose:** ESAI DAI driver (`dai_driver`) for i.MX.
- **Important symbols/config:** `esai_driver`; format/inversion/provider parsing in `esai_set_config()`; hardcoded 2-channel network mode; 24-bit-in-32-bit framing behavior; FIFO and slot programming; handshake remap through `irqstr_get_sof_int()`.
- **Dependencies:** DAI core, EDMA handshake macros, ESAI register defs, IPC DAI config structs.
- **Integration role:** Configures and runs ESAI peripheral side of audio links while DMA handles data transfer.
- **Risks:** Multiple hardcoded assumptions (`2 channels`, sample handling, clock divider path around fixed EXTAL narrative). Comments note hardware limitation workaround (tx/rx provider symmetry not allowed).
- **Study notes:** `esai_set_config()` is the critical control path; probe/start/stop are mostly register lifecycle routines.

## FILE: [sources/multimedia/sof/src/drivers/imx/interrupt-generic.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/interrupt-generic.c)
- **Purpose:** Minimal fallback interrupt glue for i.MX targets without IRQSTEER.
- **Important symbols/config:** `irqstr_get_sof_int()` passthrough; no-op `platform_interrupt_init`, `interrupt_mask`, `interrupt_unmask`; basic direct arch set/clear wrappers (non-Zephyr).
- **Dependencies:** Generic interrupt API and arch helpers only.
- **Integration role:** Satisfies platform interrupt hooks when no cascading/steering logic is needed.
- **Risks:** Many stubs return/do nothing; using this on hardware requiring IRQ steering would silently break interrupt routing/masking behavior.
- **Study notes:** Treat as compatibility shim, not a full controller driver.

## FILE: [sources/multimedia/sof/src/drivers/imx/interrupt-irqsteer.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/interrupt-irqsteer.c)
- **Purpose:** Full IRQSTEER cascade interrupt controller integration.
- **Important symbols/config:** IRQ mapping helpers (`IRQSTR_INT_*`), platform quirks (`CONFIG_IMX8M` vs others), cascade templates `dsp_irq[]`, dispatch pipeline (`get_irqsteer_interrupts` -> `handle_irq_batch`), storm guard `IRQ_MAX_TRIES`.
- **Dependencies:** IRQSTEER MMIO layout macros, SOF interrupt cascade framework, list/spinlock primitives, CPU affinity masks.
- **Integration role:** Bridges shared IRQSTEER inputs to SOF IRQ descriptors and child handlers; provides platform-level mask/unmask/init hooks.
- **Risks:** Complex platform-specific IRQ index fixups; mapping mistakes can misroute or mask wrong lines. “Nobody cared” path auto-masks sources, which can hide recurring functional issues until unmasked.
- **Study notes:** For interrupt bugs, verify `irqstr_get_sof_int()` output and line/bit translation first; that is the most failure-prone boundary.

## FILE: [sources/multimedia/sof/src/drivers/imx/ipc.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/ipc.c)
- **Purpose:** i.MX MU-based IPC transport implementation for host<->DSP messaging.
- **Important symbols/config:** `irq_handler()` handles MU GP0/GP1; `ipc_platform_complete_cmd()` signals host via GIR0; `ipc_platform_send_msg()` uses mailbox + GIR1 with pending checks; optional `CONFIG_HOST_PTABLE` buffer/DMA setup.
- **Dependencies:** MU driver/register macros, SOF mailbox + IPC scheduler/task APIs, interrupt framework, optional host page-table DMA path.
- **Integration role:** Core control-plane transport for topology/control commands and notifications.
- **Risks:** Busy conditions and polling timeouts (`poll_for_register_delay`) can stall signaling; `ipc_platform_send_msg_direct()` is TODO/unimplemented.
- **Study notes:** GP0 and GP1 semantics are central: GP0 host->DSP command notify, GP1 DSP->host completion/notify acknowledgment.

## FILE: [sources/multimedia/sof/src/drivers/imx/micfil.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/micfil.c)
- **Purpose:** MICFIL PDM capture DAI driver.
- **Important symbols/config:** `micfil_driver`; quality modes (`QUALITY_*` -> `QSEL`), clock derivation via `micfil_get_pdm_clk()`/`micfil_get_clk_div()`, default OSR/gain/DC bypass, capture-only FIFO/handshake accessors.
- **Dependencies:** MICFIL register defs, DAI core, IPC DAI config, SOF memory/runtime glue.
- **Integration role:** Configures PDM mic front-end and exposes capture stream params (`S32_LE`, interleaved).
- **Risks:** `micfil_trigger()` `STOP/PAUSE` falls through into pre-start/pre-release cases (benign now, but fragile if those cases gain logic). Clock model assumes fixed `MICFIL_CLK_ROOT` and current quality math.
- **Study notes:** Config quality and clock are tightly coupled; inspect `CTRL2` writes when sample rate issues appear.

## FILE: [sources/multimedia/sof/src/drivers/imx/sai.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/sai.c)
- **Purpose:** SAI DAI driver for playback/capture with I2S/TDM-style formats.
- **Important symbols/config:** `sai_driver`; major control in `sai_set_config()` (format, inversion, clock-provider, TDM frame sizing, slot masks); `sai_start()` FIFO priming and TRCE/TERE enable; platform-specific paths (`CONFIG_IMX8ULP`, `CONFIG_IMX8M`, `CONFIG_IMX93_A55`).
- **Dependencies:** SAI register macros, DAI core, EDMA handshake ecosystem, IPC DAI config format flags.
- **Integration role:** Peripheral-side audio serial interface setup and run control; DMA side is external.
- **Risks:** Many hardware-quirk branches and implicit assumptions (FIFO word width 32-bit, sync handling). Invalid trigger command logs error but still returns success path (`0`), reducing strictness.
- **Study notes:** For data alignment/slot issues, focus on `CR4/CR5` (`SYWD`, `FRSZ`, `FBT`) and startup priming logic.

## FILE: [sources/multimedia/sof/src/drivers/imx/sdma.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/sdma.c)
- **Purpose:** SDMA controller driver implementing SOF `dma_ops`, including channel-0 script/control operations.
- **Important symbols/config:** Descriptor/context/CCB structs (`sdma_bd`, `sdma_context`, `sdma_ccb`); boot/init (`sdma_register_init`, `sdma_boot`); config pipeline (`sdma_read_config` + `sdma_prep_desc` + `sdma_upload_context`); optional firmware load under `CONFIG_HAVE_SDMA_FIRMWARE`.
- **Dependencies:** SDMA register/macro layer, cache maintenance (`dcache_writeback/invalidate`), DAI metadata (`channel->dev_data`) for dma_dev-specific behavior (MICFIL path), notifier callbacks.
- **Integration role:** Main DMA backend for many i.MX audio flows where SDMA is selected; handles cyclic buffer descriptors and hardware event routing.
- **Risks:** `channel_get` ignores requested channel and allocates first free non-zero channel. Per-channel IRQ mask/unmask unsupported (silently ignored). Heavy reliance on correct cache ops and script selection; subtle coherency bugs are possible.
- **Study notes:** Distinguish channel 0 (control engine) from data channels early; many behaviors only make sense with that model.

## FILE: [sources/multimedia/sof/src/drivers/imx/timer.c](/home/sansha/Github/learn_archlinux/sources/multimedia/sof/src/drivers/imx/timer.c)
- **Purpose:** Platform timer and timestamp glue for i.MX.
- **Important symbols/config:** wrappers around `arch_timer_*`; timestamp helpers `platform_host_timestamp`, `platform_dai_timestamp`, `platform_dai_wallclock`; interrupt register/enable/disable via timer IRQ.
- **Dependencies:** SOF component position API, arch timer backend, interrupt framework.
- **Integration role:** Supplies wallclock and stream position timing for IPC position reporting and scheduling.
- **Risks:** `platform_timer_start()` intentionally no-op (CPU timer model dependent). Wallclock assumes single wallclock source.
- **Study notes:** Timestamp validity flags are set only on successful `comp_position()` calls; failures propagate as missing validity bits rather than hard errors.

