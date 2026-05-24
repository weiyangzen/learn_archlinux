# Research: sources/multimedia/sof/src/platform/intel/ace/platform.c

Source group: `group-026004-e91c64208eb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/intel/ace/platform.c`

### Purpose
Platform boot/bring-up code for Intel ACE SOF firmware. It defines the static firmware-ready IPC payload and orchestrates primary-core initialization of clocks, schedulers, DMA, IPC/IDC, watchdog, and optional PM/mic-privacy hooks.

### Important symbols and configuration
- `ready` (`struct sof_ipc_fw_ready`, in `.fw_ready` section):
  - Boot-time FW identity/capability blob sent to host.
  - Version fields from `SOF_MICRO/MINOR/MAJOR`, `SOF_TAG`, `SOF_ABI_VERSION`, `SOF_SRC_HASH`.
  - Build reproducibility toggle via `BLD_COUNTERS`:
    - enabled: embeds `SOF_BUILD`, `__DATE__`, `__TIME__`
    - disabled: deterministic placeholders (`build=-1`, fixed strings).
  - `flags = DEBUG_SET_FW_READY_FLAGS`.
- `platform_boot_complete(uint32_t boot_message)`:
  - Builds IPC header via `ipc_boot_complete_msg()`, ORs in `boot_message`, sends `ready` with `ipc_platform_send_msg()`.
- `platform_init(struct sof *sof)` (primary core only):
  - `platform_clock_init()`
  - Optional dynamic clock control: `kcps_budget_init()`, `core_kcps_adjust(..., PRIMARY_CORE_BASE_CPS_USAGE)` under `CONFIG_KCPS_DYNAMIC_CLOCK_CONTROL`
  - Schedulers:
    - EDF always (`scheduler_init_edf()`)
    - LL domain init (`zephyr_domain_init(0)`) + `scheduler_init_ll()`
    - Optional DP/TWB under `CONFIG_ZEPHYR_DP_SCHEDULER` / `CONFIG_ZEPHYR_TWB_SCHEDULER`
  - System agent: `sa_init(..., CONFIG_SYSTICK_PERIOD)`
  - DMA: `dmac_init()`
  - PM notifiers under `CONFIG_PM`: registers `cpu_notify_state_entry/exit`
  - IPC/IDC: `ipc_init()`, `idc_init()`
  - `watchdog_init()`
  - Optional mic privacy manager under `CONFIG_INTEL_ADSP_MIC_PRIVACY`
  - Heap dump: `heap_trace_all(1)`
- `platform_context_save()` currently stubbed (`return 0`).

### Dependencies
- IPC stack: `sof/ipc/*`, `ipc/header.h`, `ipc/info.h`.
- Scheduling framework: EDF/LL/DP/TWB headers.
- Power/clock/runtime: `rtos/clk.h`, `cpu-clk-manager`, PM notifier path.
- Platform services: DMA, watchdog, system agent, heap tracing, trace points.
- Compile-time feature gating via multiple `CONFIG_*` macros.

### Integration role
- Early platform lifecycle anchor: called during firmware boot on primary core.
- Produces host-visible FW-ready contract (`SOF_IPC_FW_READY`) and initializes subsystems needed before runtime pipeline execution.
- Connects Zephyr timer domain to SOF LL scheduler and wires PM callbacks for power-state transitions.

### Risks and edge cases
- Any init failure in LL scheduler, DP/TWB scheduler, DMA, KCPS adjust, or mic privacy init is fatal (early return), so boot robustness depends on strict dependency health.
- `BLD_COUNTERS` changes binary reproducibility and metadata semantics; mixed build policies can complicate release traceability.
- PM notifier registration is unconditional under `CONFIG_PM` (no visible error handling path).
- `platform_context_save()` no-op may be intentional, but if suspend/resume requires state capture on this target, this is a potential gap.

### Study notes
- Read alongside call sites of `platform_init()` and host-side handling of `SOF_IPC_FW_READY` to map boot handshake timing.
- Check `zephyr_domain_init()` and `scheduler_init_ll()` contracts to understand fatal conditions and clock assumptions (`clk=0` comment).
- Verify whether `platform_context_save()` is overridden elsewhere per-SoC or intentionally unused on ACE.


