# Research: sources/virtualization-containers/qemu/hw/nvme/trace-events

Source group: `group-036295-6f87e83831d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/nvme/Kconfig`
- **Purpose:** Declares `NVME_PCI` build option for QEMU NVMe PCI device code.
- **Important symbols/configuration:** `config NVME_PCI`; `default y if PCI_DEVICES || PCIE_DEVICES`; `depends on PCI`.
- **Dependencies:** Kconfig symbols from QEMU PCI/PCIe config.
- **Integration role:** Gates compilation of NVMe hw sources via Meson `CONFIG_NVME_PCI`.
- **Risks:** Mis-set PCI config can silently exclude NVMe device files at build time.
- **Study notes:** Trace where `CONFIG_NVME_PCI` is consumed (`hw/nvme/meson.build`).

## `sources/virtualization-containers/qemu/hw/nvme/dif.c`
- **Purpose:** Implements NVMe end-to-end data protection (PI/DIF) generation, verification, and I/O path integration.
- **Important symbols/configuration:** `nvme_check_prinfo`, `nvme_dif_pract_generate_dif`, `nvme_dif_check`, `nvme_dif_mangle_mdata`, `nvme_dif_rw`; CRC helpers `crc16_t10dif` and `crc64_nvme`; behavior keyed by `ns->pif`, `id_ns.dps`, `NVME_PRINFO_*`.
- **Dependencies:** `nvme.h`/`dif.h` types and constants; block layer (`blk_aio_*`, `bdrv_block_status`); bounce helpers (`nvme_bounce_data`, `nvme_bounce_mdata`); tracepoints.
- **Integration role:** Central DIF hook in read/write/write-zeroes flow, including async callbacks and metadata path handling for separate vs extended metadata.
- **Risks:** Complex async cleanup paths are error-prone; PRINFO + DPS semantics are subtle; special-case first-LBA zero handling for CRC64 can mask edge behavior; trace `reftag` width differs between some call sites/events.
- **Study notes:** Validate PRACT + metadata-size combinations, type-3 ref-tag rules, and write-zeroes DIF synthesis against NVMe spec expectations.

## `sources/virtualization-containers/qemu/hw/nvme/dif.h`
- **Purpose:** DIF support header with CRC lookup tables, PI tuple sizing helper, and DIF API declarations.
- **Important symbols/configuration:** `crc16_t10dif_table`, `crc64_nvme_table`, `CRC64_NVME_POLY`, `nvme_pi_tuple_size` (`16` if `pif`, else `8`), exported DIF functions.
- **Dependencies:** `NvmeNamespace` and related enums/macros from `nvme.h`.
- **Integration role:** Shared constants/API used by `dif.c` and callers in NVMe I/O code.
- **Risks:** Large static tables are correctness-critical; tuple-size inference from `pif` must stay aligned with namespace format logic.
- **Study notes:** Confirm `pif` encoding and `nvme_pi_tuple_size()` assumptions match all `elbaf`/`ms` combinations.

## `sources/virtualization-containers/qemu/hw/nvme/meson.build`
- **Purpose:** Registers NVMe source files for system build when NVMe PCI is enabled.
- **Important symbols/configuration:** `system_ss.add(when: 'CONFIG_NVME_PCI', if_true: files(...))`.
- **Dependencies:** `CONFIG_NVME_PCI` from Kconfig and Meson feature wiring.
- **Integration role:** Build-time linkage for `ctrl.c`, `dif.c`, `ns.c`, `subsys.c`, `nguid.c`.
- **Risks:** Missing file entries here can compile out functionality even if code exists.
- **Study notes:** Keep this list synchronized with new NVMe modules.

## `sources/virtualization-containers/qemu/hw/nvme/nguid.c`
- **Purpose:** Handles NVMe namespace NGUID parsing, validation, generation, formatting, and QOM property binding.
- **Important symbols/configuration:** `NGUID_SEPARATOR`, `NGUID_VALUE_AUTO`, `nvme_nguid_is_valid`, `nvme_nguid_parse`, `nvme_nguid_stringify`, `qdev_prop_nguid`.
- **Dependencies:** `nvme.h` (`NvmeNGUID`, `NGUID_LEN`), QAPI visitor/property framework, GLib RNG.
- **Integration role:** Exposes user-facing `nguid` namespace property (`DEFINE_PROP_NGUID_NODEFAULT`) used during namespace realization.
- **Risks:** Random NGUID generation is non-deterministic; parser accepts flexible grouping which is user-friendly but broad; invalid input surfaces as property error.
- **Study notes:** Check management tooling expectations for output format (always unseparated lowercase hex).

## `sources/virtualization-containers/qemu/hw/nvme/ns.c`
- **Purpose:** Implements NVMe namespace lifecycle: validation, block-backed format setup, zoned namespace state, FDP placement-handle setup, and device realize/unrealize.
- **Important symbols/configuration:** `nvme_ns_setup`, `nvme_ns_init`, `nvme_ns_init_format`, `nvme_ns_check_constraints`; zoned helpers (`nvme_ns_zoned_*`); FDP helpers (`nvme_ns_init_fdp`); atomic config (`nvme_ns_set_nsabp`, `nvme_ns_set_nab`); property table `nvme_ns_props`.
- **Dependencies:** `nvme.h` structs/macros, block backend APIs, QOM device framework, subsystem/endurance-group state.
- **Integration role:** Converts QOM properties + backend characteristics into Identify Namespace data and runtime namespace behavior; attaches namespace into subsystem namespace table.
- **Risks:** High configuration complexity (PI/PIF/MS, zoned, FDP, atomic) creates many invalid-combination edges; static `ns_count` auto-EUI64 behavior is process-local and order-dependent.
- **Study notes:** Verify constraint paths for zoned+FDP exclusion, RUH parsing/range validation, and `flbas/lbaf/elbaf` selection for metadata+PI correctness.

## `sources/virtualization-containers/qemu/hw/nvme/nvme.h`
- **Purpose:** Core NVMe internal header defining controller/subsystem/namespace/request data structures, constants, and key inline helpers.
- **Important symbols/configuration:** `NvmeCtrl`, `NvmeNamespace`, `NvmeSubsystem`, `NvmeNamespaceParams`, `NvmeAtomic`, `NvmeBounceContext`; limits (`NVME_MAX_*`); helpers like `nvme_l2b`, `nvme_m2b`, `nvme_moff`, `nvme_ns_ext`; exported APIs for mapping/bounce/rw/atomic.
- **Dependencies:** QEMU PCI/device/block headers and `block/nvme.h` protocol structs.
- **Integration role:** Contract surface tying together `ctrl.c`, `ns.c`, `dif.c`, `subsys.c`, and tracing/IO paths.
- **Risks:** Large shared structs are ABI-like within module; field coupling (e.g., `lbaf`, `moff`, `pif`, zoned/FDP/atomic sub-structs) can cause cross-file regressions.
- **Study notes:** Use this as the map for ownership boundaries: controller vs subsystem vs namespace responsibilities.

## `sources/virtualization-containers/qemu/hw/nvme/subsys.c`
- **Purpose:** Implements NVMe subsystem device behavior, controller ID allocation, SR-IOV secondary controller reservation, and FDP subsystem setup.
- **Important symbols/configuration:** `nvme_subsys_register_ctrl`, `nvme_subsys_unregister_ctrl`, `nvme_subsys_setup_fdp`, `nvme_calc_rgif`; properties `nqn`, `fdp`, `fdp.runs`, `fdp.nrg`, `fdp.nruh`.
- **Dependencies:** `nvme.h`; PCI VF/PF helpers; QOM bus/device APIs.
- **Integration role:** Provides shared namespace/controller container and endurance-group FDP baseline consumed by namespace initialization.
- **Risks:** Controller-slot reservation logic must stay consistent across PF/VF lifecycles; FDP sizing/rgif derivation failures block subsystem realization.
- **Study notes:** Review error paths around partial reservation/unreservation and serial consistency checks across controllers.

## `sources/virtualization-containers/qemu/hw/nvme/trace-events`
- **Purpose:** Declares tracepoints for NVMe normal paths, DIF operations, zoned/FDP actions, error conditions, and undefined-behavior diagnostics.
- **Important symbols/configuration:** `pci_nvme_dif_*`, `pci_nvme_err_*`, `pci_nvme_ub_*`, queue/MMIO/zone events.
- **Dependencies:** QEMU trace generation tooling and call sites across NVMe C files.
- **Integration role:** Runtime observability backbone for debugging protocol flow, data integrity checks, and misconfiguration.
- **Risks:** Trace argument type drift from code can truncate or misreport fields; noisy traces can obscure signal if not filtered.
- **Study notes:** Cross-check DIF trace formats against `dif.c` argument widths when investigating ref-tag issues.

## `sources/virtualization-containers/qemu/hw/nvme/trace.h`
- **Purpose:** Thin include wrapper for generated NVMe trace header.
- **Important symbols/configuration:** `#include "trace/trace-hw_nvme.h"`.
- **Dependencies:** Auto-generated trace header from `trace-events`.
- **Integration role:** Single include point used by NVMe source files for trace macros.
- **Risks:** Build generation issues in trace pipeline break all NVMe trace macro resolution.
- **Study notes:** If trace compile errors appear, verify trace generation step and event signature consistency first.

