# Research: sources/virtualization-containers/qemu/hw/tpm/tpm_tis_sysbus.c

Source group: `group-036333-ece0ff4cf2ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/hw/tpm/Kconfig`
- **Purpose:** Declares build-time feature flags for TPM frontends (`TIS` variants, `CRB`, `sPAPR`) and their dependency graph.
- **Important symbols/config:** `TPM_TIS_I2C`, `TPM_TIS_ISA`, `TPM_TIS_SYSBUS`, `TPM_TIS`, `TPM_CRB`, `TPM_SPAPR`; most `select TPM_BACKEND`; bus/platform gates via `I2C`, `ISA_BUS`, `PC`, `PSERIES`.
- **Dependencies:** Hard-coupled to global `TPM` option; platform-specific configs prevent invalid target combinations.
- **Integration role:** Drives which TPM device source files are compiled and exposed to machine types.
- **Risks:** `select` chains can force-enable backend pieces unexpectedly; cross-platform defconfig changes may silently add/remove device models.
- **Study notes:** Start here to understand why a given TPM model exists or is absent in a target build.

### `sources/virtualization-containers/qemu/hw/tpm/meson.build`
- **Purpose:** Maps Kconfig outputs (`CONFIG_*`) to concrete object files.
- **Important symbols/config:** `system_ss.add(...)` for TIS/CRB and shared `tpm_ppi.c`; `specific_ss.add(...)` for `tpm_spapr.c`.
- **Dependencies:** Relies on generated `CONFIG_*` symbols from Kconfig.
- **Integration role:** Enforces modular split: common TIS logic, bus adapters, CRB path, and platform-specific sPAPR backend.
- **Risks:** Mis-gated files can cause missing symbols (e.g., forgetting shared `tpm_ppi.c`) or dead code in wrong targets.
- **Study notes:** Use this file to confirm compilation reachability before debugging runtime behavior.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_crb.c`
- **Purpose:** Emulates TPM 2.0 CRB MMIO interface, including command buffer handling and ACPI PPI side region.
- **Important symbols/config:** `CRBState`; MMIO handlers `tpm_crb_mmio_read/write`; reset path `tpm_crb_reset`; async completion `tpm_crb_request_completed`; migration `vmstate_tpm_crb`.
- **Dependencies:** `system/tpm_backend.h` backend APIs; ACPI constants (`hw/acpi/tpm.h`); memory region APIs; `TPMIf` interface callbacks; optional Xen reset behavior.
- **Integration role:** Registers `TYPE_TPM_CRB`, wires backend via `tpmdev` property, installs MMIO + command RAM + PPI RAM into system memory.
- **Risks:** Uses `exit(1)` on TPM startup failure (process-fatal); locality checks are strict; only one TPM device allowed (`tpm_find()` guard).
- **Study notes:** Command lifecycle is `CTRL_START` write -> backend request -> `request_completed` clears start bit + marks dirty memory for migration.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_ppi.c`
- **Purpose:** Implements TPM Physical Presence Interface memory region and reset-time behavior.
- **Important symbols/config:** `tpm_ppi_init`; `tpm_ppi_reset`; memory-overwrite trigger at buffer offset `0x15a`.
- **Dependencies:** Guest physical memory mapping helpers, RAM memory region APIs, migration RAM registration.
- **Integration role:** Shared by CRB and TIS models to provide PPI ACPI-visible memory and optional memory clear semantics.
- **Risks:** Reset can iterate/zero volatile guest memory broadly, which is costly and security-sensitive if semantics are wrong.
- **Study notes:** PPI buffer is host-page aligned and persisted as RAM-backed device memory.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_ppi.h`
- **Purpose:** Public interface for PPI helper state and lifecycle calls.
- **Important symbols/config:** `TPMPPI` struct (`MemoryRegion ram`, `uint8_t *buf`); `tpm_ppi_init`, `tpm_ppi_reset`.
- **Dependencies:** QEMU memory core types.
- **Integration role:** Embedded into TPM frontend state structs (`TPMState`, `CRBState`) for optional PPI support.
- **Risks:** No ownership/destructor API here; users must manage allocation lifetime consistently.
- **Study notes:** Comments clarify intent: region registration + reset-triggered memory overwrite behavior.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_prop.h`
- **Purpose:** Defines reusable QOM property typing macro for TPM backend binding.
- **Important symbols/config:** `qdev_prop_tpm`; `DEFINE_PROP_TPMBE(...)`.
- **Dependencies:** TPM backend type declarations + generic qdev property framework.
- **Integration role:** Standardizes `"tpmdev"` property across TPM devices.
- **Risks:** If property backend type changes, many devices depend on this macro.
- **Study notes:** Small file but central for consistent device property declarations.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_spapr.c`
- **Purpose:** Implements IBM pSeries (sPAPR) virtual TPM device using VIO CRQ protocol and DMA buffers.
- **Important symbols/config:** `SpaprTpmState`; CRQ message constants (`GET_VERSION`, `TPM_COMMAND`, etc.); `tpm_spapr_do_crq`; async completion `tpm_spapr_request_completed`; migration hooks `pre_save/post_load`.
- **Dependencies:** `spapr_vio` APIs for CRQ + DMA, TPM backend APIs, runstate checks for migration window handling.
- **Integration role:** `TYPE_TPM_SPAPR` device bridging guest CRQ requests to backend TPM commands and returning results/events.
- **Risks:** Uses `exit(1)` on startup failure; DMA copy failures mapped to protocol errors; single in-flight command state (`s->crq`) limits concurrency.
- **Study notes:** Migration-specific logic defers response delivery when finishing migration to avoid DMA touching guest memory mid-transition.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_tis.h`
- **Purpose:** Core shared definitions for TPM TIS emulation used by ISA/SYSBUS/I2C wrappers.
- **Important symbols/config:** `TPMState`, `TPMLocality`, `TPMTISState`; constants for localities, buffer size, and exported helpers (`tpm_tis_reset`, `tpm_tis_read_data`, etc.).
- **Dependencies:** TPM backend types and PPI helper.
- **Integration role:** Defines persistent/runtime state model and API boundary for bus-specific frontends.
- **Risks:** Fixed buffer cap (`4096`) must match backend/transport expectations.
- **Study notes:** Good anchor file before reading `tpm_tis_common.c`.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_tis_common.c`
- **Purpose:** Bus-agnostic implementation of TIS register semantics, locality arbitration, command flow, IRQ behavior, and migration state.
- **Important symbols/config:** MMIO handlers `tpm_tis_mmio_read/write`; locality control helpers (`tpm_tis_new_active_locality`, `tpm_tis_prep_abort`); completion callback `tpm_tis_request_completed`; reset and pre-save logic.
- **Dependencies:** TPM backend APIs (startup/reset/cancel/version), IRQ APIs, ACPI TPM register definitions, tracing.
- **Integration role:** Shared engine used by ISA/SYSBUS/I2C frontends; exposes `MemoryRegionOps` and utility wrappers.
- **Risks:** Complex locality/seize/abort state machine is error-prone; startup failure path short-circuits behavior; multiple `exit(1)` fatal paths via reset startup.
- **Study notes:** Focus on STS transitions (`IDLE/READY/RECEPTION/EXECUTION/COMPLETION`) and locality ownership rules to understand guest-visible behavior.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_tis_i2c.c`
- **Purpose:** Adapts TIS core to TPM-over-I2C register protocol, including register remapping and I2C transaction semantics.
- **Important symbols/config:** `TPMStateI2C`; I2C↔TIS map `tpm_tis_reg_map`; event/send/recv handlers; checksum and locality-select handling; migration state `vmstate_tpm_tis_i2c`.
- **Dependencies:** I2C slave framework, TIS common helpers, TPM interface callbacks, ACPI TPM register constants.
- **Integration role:** `TYPE_TPM_TIS_I2C` device translating byte-stream I2C accesses into TIS read/write operations.
- **Risks:** Realize path ignores configured property and fetches backend by `"tpm0"` (`qemu_find_tpm_be("tpm0")`), which can desync from user-specified wiring; unsupported device-address-change returns NAK; interrupt capability partly synthetic.
- **Study notes:** FIFO is streamed bytewise directly, while non-FIFO writes are buffered until `I2C_FINISH`, matching multi-byte register behavior.

### `sources/virtualization-containers/qemu/hw/tpm/tpm_tis_isa.c`
- **Purpose:** ISA-bus wrapper around common TIS state machine with ACPI AML exposure.
- **Important symbols/config:** `TPMStateISA`; realize/reset callbacks; properties `irq` and `tpmdev`; AML builder `build_tpm_tis_isa_aml`.
- **Dependencies:** ISA bus APIs, ACPI AML interfaces, TIS common code, PPI initialization.
- **Integration role:** Registers `TYPE_TPM_TIS_ISA`, maps TIS MMIO into ISA address space, exposes TPM device description to firmware/OS via AML.
- **Risks:** IRQ range limited to 0..15; default IRQ conflict noted in comment (`TPM_TIS_IRQ=5` vs `PNP0C0F`) and AML IRQ emission currently disabled.
- **Study notes:** HID selection differs by TPM version (`MSFT0101` for TPM2, `PNP0C31` otherwise).

### `sources/virtualization-containers/qemu/hw/tpm/tpm_tis_sysbus.c`
- **Purpose:** SYSBUS wrapper for common TIS logic, with MMIO and IRQ exported as sysbus resources.
- **Important symbols/config:** `TPMStateSysBus`; init path sets up TIS MMIO + IRQ + PPI RAM MMIO; realize registers PPI RAM for migration.
- **Dependencies:** SysBus framework, memory alignment helpers, TIS common module, TPM backend.
- **Integration role:** Provides TPM TIS device variant for non-ISA machine integrations using dynamic sysbus devices.
- **Risks:** Manual PPI buffer allocation in init requires correct lifecycle assumptions; missing backend still hard-fails realize.
- **Study notes:** Unlike ISA variant, PPI RAM is created in init and later migration-registered in realize.

### `sources/virtualization-containers/qemu/hw/tpm/trace-events`
- **Purpose:** Declares tracepoints for CRB, TIS common, PPI, sPAPR, and TIS-I2C paths.
- **Important symbols/config:** Read/write traces, locality/IRQ transitions, migration timing (`tpm_spapr_post_load`, caught response), I2C event traces.
- **Dependencies:** QEMU tracing backend generation (`trace/trace-hw_tpm.h`).
- **Integration role:** Primary observability surface for TPM emulation debugging without invasive instrumentation.
- **Risks:** Trace coverage is good but not exhaustive (some error paths only `error_report`); high-frequency paths may produce noisy logs.
- **Study notes:** Enable these events when validating locality handoff, FIFO data flow, or migration-delayed completions.

### `sources/virtualization-containers/qemu/hw/tpm/trace.h`
- **Purpose:** Local include shim for generated TPM trace header.
- **Important symbols/config:** `#include "trace/trace-hw_tpm.h"`.
- **Dependencies:** Generated trace artifacts from `trace-events`.
- **Integration role:** Keeps TPM source files independent of generated header naming conventions.
- **Risks:** Build breaks if trace generation step is misconfigured.
- **Study notes:** Minimal file; useful only as inclusion point reference.

