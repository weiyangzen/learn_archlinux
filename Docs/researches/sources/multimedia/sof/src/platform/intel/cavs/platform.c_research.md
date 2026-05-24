# Research: sources/multimedia/sof/src/platform/intel/cavs/platform.c

Source group: `group-026009-67e0ee15ba2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/src/platform/intel/cavs/platform.c`

### Purpose
Platform bring-up and boot signaling for Intel cAVS SOF firmware. It defines the static FW-ready IPC payload, initializes core platform subsystems during boot, handles boot-complete host notification, and prepares powerdown context (including optional IMR D3 persistence metadata).

### Important symbols and configuration
- `ready` (`struct sof_ipc_fw_ready`, section `.fw_ready`): canonical firmware-ready structure exposed to host.
- Version/build fields in `ready.version`:
  - `BLD_COUNTERS` enabled: embeds `SOF_BUILD`, `__DATE__`, `__TIME__`.
  - default reproducible mode: `build = -1`, fixed placeholder strings.
- `CONFIG_CAVS_IMR_D3_PERSISTENT`: adds `SOF_IPC_INFO_D3_PERSISTENT` flag and enables IMR layout update logic.
- `SRAM_WINDOW_HOST_OFFSET(x)`: computes host SRAM window base offset.
- IPC host register offsets/constants:
  - `IPC_DIPCIDR`, `IPC_DIPCIDD`
  - `ipc_write()` writes MMIO at `IPC_HOST_BASE + reg`.
- `platform_boot_complete()`:
  - writes `ready` into DSP mailbox (`mailbox_dspbox_write`)
  - gets platform IPC boot message via `ipc_boot_complete_msg`
  - notifies host via DIPC registers.
- `platform_init(struct sof *sof)`:
  - scheduler init (`scheduler_init_edf`, `scheduler_init_ll`, `timer_domain_init`)
  - system agent init (`sa_init`)
  - DMA, IPC, IDC, DAI init (`dmac_init`, `ipc_init`, `idc_init`, `dai_init`)
  - PM notifier registration (`cpu_notify_state_exit`)
  - heap diagnostic (`heap_trace_all`).
- `platform_context_save()`:
  - sets `IPC_TASK_POWERDOWN` in IPC task mask
  - optionally writes ROM-consumed IMR restore metadata.

### Dependencies
- SOF core/platform libs: mailbox, IPC, DMA, DAI, scheduler, timer domain, notifier, cache ops.
- cAVS-specific headers: versioning and sideband IPC.
- ABI/version metadata headers: `kernel/abi.h`, `sof_versions.h`, fw manifest/version structs.
- Power-management linkage: `pm_notifier_register`, `cpu_notify_state_exit`.

### Integration role
This file is a platform entrypoint layer connecting generic SOF boot/runtime services to cAVS-specific host communication and low-power resume flow. It is on the critical early-boot path and exposes host-visible readiness/version data.

### Risks and sharp edges
- Hard-coded MMIO writes in `ipc_write()` assume correct `IPC_HOST_BASE` mapping and ordering.
- `platform_init()` has partial init ordering; failures return early without visible rollback of prior init steps.
- IMR structs are documented as ROM-ABI immutable; any layout drift would break ROM interoperability.
- IMR address (`0xB0000000`) and restore vector use are platform/ROM-contract sensitive.
- Reproducible-build mode intentionally suppresses build/date/time; tooling expecting real timestamps may misinterpret metadata.

### Study notes
- Trace points (`TRACE_BOOT_PLATFORM_*`) mark boot milestones useful for startup profiling.
- `ready` uses compile-time section placement; check linker script and host parser expectations together.
- For D3 persistent behavior, read alongside ROM header definitions and host `FW_PURGE` handling to understand full policy path.

