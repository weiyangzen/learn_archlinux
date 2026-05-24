# Research: sources/multimedia/sof/src/platform/imx8m_cm7/platform.c

Source group: `group-025979-3eb3b4363b87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/sof/src/platform/imx8m_cm7/platform.c`

**Purpose**
- Provides i.MX8M CM7 platform bring-up hooks for SOF: firmware-ready signaling, scheduler/timer setup, core subsystem init (clock, DMA, IPC, DAI), and a no-op context-save stub.

**Important symbols / configuration**
- `ready` (`struct sof_ipc_fw_ready`, static const):
  - IPC FW-ready payload with version metadata (`SOF_MAJOR/MINOR/MICRO`, `SOF_ABI_VERSION`, `SOF_SRC_HASH`, `SOF_TAG`).
  - Includes build/date/time only under `DEBUG_BUILD`.
  - `flags = DEBUG_SET_FW_READY_FLAGS`.
- `windows` (`struct ext_man_windows`, placed in `.fw_metadata`):
  - Exported mailbox window map for host/DSP IPC.
  - Declares 3 regions: `DOWNBOX`, `UPBOX`, `STREAM` using `MAILBOX_*_{SIZE,OFFSET}`.
  - Uses alignment/section attributes: `EXT_MAN_ALIGN`, `__section(".fw_metadata")`.
- `platform_boot_complete()`:
  - Writes `ready` into DSP mailbox (`mailbox_dspbox_write`).
  - Triggers MU interrupt/register update via `imx_mu_xcr_rmw(... IMX_MU_xCR_GIRn(..., 1), 0)`.
- `platform_init()`:
  - Ordered init: `platform_clock_init` → `scheduler_init_edf` → timer domain (`zephyr_domain_init`) + LL scheduler (`zephyr_ll_scheduler_init`) → `dmac_init` (error-checked) → `ipc_init` → `dai_init`.
- `platform_context_save()`:
  - Stub, returns success with no state handling.

**Dependencies**
- SOF core/runtime headers: platform, schedulers, DMA, DAI, debug/versioning, ABI/ext manifest.
- MU driver: `<sof/drivers/mu.h>`.
- Zephyr-linked scheduling domain helpers (`zephyr_domain_init`, `zephyr_ll_scheduler_init`).

**Integration role**
- Acts as platform glue between generic SOF boot flow and i.MX8M CM7 hardware signaling and scheduling.
- Supplies firmware metadata (`.fw_metadata` windows) consumed by host/loader for mailbox region discovery.
- Completes startup path by initializing critical runtime subsystems and notifying host side that FW is ready.

**Risks / caveats**
- `platform_context_save()` is intentionally empty; suspend/resume/state-retention paths may be incomplete unless handled elsewhere.
- Initialization order is implicit and critical; future reordering may break timer/scheduler or IPC readiness.
- `dmac_init()` failure aborts platform init, but later init calls (`ipc_init`, `dai_init`) assume success path only and do not return errors here.
- Hardcoded `num_windows = 3`; mailbox layout changes must stay synchronized with host expectations and `MAILBOX_*` macros.

**Study notes**
- Trace where `platform_boot_complete()` is called in boot sequence to confirm host interrupt semantics.
- Verify MU register semantics for `IMX_MU_GCR` + `GIRn` bit usage on this SoC revision.
- Cross-check `.fw_metadata` parsing path in loader/host driver to validate window alignment and ABI compatibility.
- Review other platform `platform_context_save()` implementations for expected low-power behavior parity.

