# Research: sources/multimedia/sof/src/platform/imx95/platform.c

Source group: `group-025998-029039b38cb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/sof/src/platform/imx95/platform.c`

### Purpose
Platform bring-up glue for SOF on i.MX95: publishes firmware-ready metadata, sets IPC mailbox window descriptors, initializes core runtime subsystems (clock/scheduler/DMA/IPC/DAI), and signals host boot completion through MU.

### Important symbols and configuration
- `static const struct sof_ipc_fw_ready ready`
  - Prebuilt FW-ready IPC payload written to DSP mailbox on boot complete.
  - Encodes SOF version/ABI/hash metadata (`SOF_*` macros), with `.build = -1` and placeholder `date/time` strings.
  - `flags = DEBUG_SET_FW_READY_FLAGS`.
- `const struct ext_man_windows windows` in `.fw_metadata`
  - Exported as external manifest element (`EXT_MAN_ELEM_WINDOW`) with alignment/section attributes.
  - Declares 3 IPC windows:
    - `SOF_IPC_REGION_DOWNBOX` (`MAILBOX_HOSTBOX_*`)
    - `SOF_IPC_REGION_UPBOX` (`MAILBOX_DSPBOX_*`)
    - `SOF_IPC_REGION_STREAM` (`MAILBOX_STREAM_*`)
- `platform_boot_complete(uint32_t boot_message)`
  - Writes `ready` into DSP mailbox (`mailbox_dspbox_write`).
  - Triggers MU interrupt/event via `imx_mu_xcr_rmw(... IMX_MU_xCR_GIRn(..., 1), 0)`.
  - Ignores `boot_message` in this implementation.
- `platform_init(struct sof *sof)`
  - Init sequence: `platform_clock_init` -> `scheduler_init_edf` -> timer domain (`zephyr_domain_init`) -> LL scheduler (`zephyr_ll_scheduler_init`) -> `dmac_init` -> `ipc_init` -> `dai_init`.
  - Propagates DMA init failure; others assumed non-failing/void.
- `platform_context_save(struct sof *sof)`
  - Stub: no context-save actions.

### Dependencies
- SOF/RTOS headers for platform + scheduler + IPC ABI + DMA/DAI.
- i.MX MU driver (`sof/drivers/mu.h`) for host notification.
- External manifest ABI (`kernel/ext_manifest.h`) for FW metadata window export.
- Mailbox layout macros (`MAILBOX_*`) and IPC region enums/macros.

### Integration role
- Acts as platform-specific hook implementation expected by SOF core lifecycle.
- Connects generic SOF startup to i.MX95 signaling path (MU + mailbox).
- Ensures host-facing metadata/windows are embedded for IPC contract compatibility.

### Risks / caveats
- `boot_message` unused: future callers may assume semantic handling that does not exist.
- Fixed `date/time` placeholders and `.build = -1` may reduce traceability in production debugging unless overridden elsewhere.
- Minimal error handling: failures in `ipc_init`/`dai_init` cannot be surfaced here if those APIs are void.
- `platform_context_save` no-op may be insufficient for low-power/resume scenarios if platform requirements evolve.

### Study notes
- Verify MU register semantics for `IMX_MU_xCR_GIRn(..., 1)` to confirm which host interrupt line is asserted.
- Trace mailbox base/offset definitions to confirm consistency with host driver expectations.
- Compare with other SOF platform `platform.c` files to identify expected power-management/context-save patterns.

