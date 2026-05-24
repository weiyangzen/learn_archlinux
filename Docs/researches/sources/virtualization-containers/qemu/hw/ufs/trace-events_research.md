# Research: sources/virtualization-containers/qemu/hw/ufs/trace-events

Source group: `group-036336-284c52a21649`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/ufs/Kconfig`

- **Purpose**: Build-time gate for UFS PCI device support.
- **Important config**:
  - `config UFS_PCI`: boolean option.
  - `default y if PCI_DEVICES`: auto-enables when PCI devices are enabled globally.
  - `depends on PCI`: hard dependency on PCI subsystem.
- **Dependencies**: QEMU Kconfig PCI symbols (`PCI`, `PCI_DEVICES`).
- **Integration role**: Controls whether `hw/ufs` sources are compiled (via Meson `CONFIG_UFS_PCI`).
- **Risks**: Silent feature absence if PCI disabled; defaults can mask explicit intent in minimal builds.
- **Study notes**: Confirm final config with generated build config (`CONFIG_UFS_PCI`) when debugging missing device type `ufs`.

---

## `sources/virtualization-containers/qemu/hw/ufs/lu.c`

- **Purpose**: Implements UFS Logical Unit behavior, SCSI request routing/completion, WLUN emulation, and LU device realization.
- **Important symbols/configuration**:
  - Response/sense helpers: `ufs_build_upiu_sense_data`, `ufs_build_scsi_response_upiu`.
  - Write Booster accounting on successful writes: `ufs_wb_process_write_req` + pinned/non-pinned paths.
  - SCSI completion callback: `ufs_scsi_command_complete`.
  - WLUN emulation: `ufs_emulate_report_luns`, `ufs_emulate_wlun_inquiry`, `ufs_scsi_emulate_vpd_page`.
  - Dispatch: `ufs_process_scsi_cmd` (real SCSI path) vs `ufs_emulate_scsi_cmd` (special commands).
  - Device model lifecycle: `ufs_lu_realize`, `ufs_lu_unrealize`, `ufs_init_scsi_device`.
- **Dependencies**:
  - QEMU SCSI core (`scsi_req_new/enqueue/continue`, sense builders, bus info callbacks).
  - Block backend (`BlockBackend`, `blk_getlength`, block option helpers).
  - Shared UFS core API/state from `ufs.h`/`ufs.c` (request structures, completion, WB updater).
- **Integration role**:
  - Per-LU wrapper around `scsi-hd`, exposed on `ufs-bus`.
  - Updates controller descriptors/capacity when LU is added.
  - Handles completion contract back into controller (`ufs_complete_req`).
- **Risks / behavior edges**:
  - Report LUNs/Inquiry emulation is intentionally narrow (e.g., limited VPD pages, TODO comments).
  - WB accounting only on `GOOD` status; failures do not consume WB usage.
  - Multiple endianness transforms and residual counts must stay consistent with UPIU/SCSI semantics.
  - Constraint violations (missing drive, duplicate LUN, out-of-range LUN) fail realize.
- **Study notes**:
  - Track request lifecycle from `scsi_req_new` to `ufs_scsi_command_complete`.
  - Verify how `req->sg` is consumed by SCSI transfer callbacks.
  - Compare WLUN emulation choices with UFS 4.1-required behavior for feature coverage gaps.

---

## `sources/virtualization-containers/qemu/hw/ufs/meson.build`

- **Purpose**: Build wiring for UFS host controller sources.
- **Important config**:
  - `system_ss.add(when: 'CONFIG_UFS_PCI', if_true: files('ufs.c', 'lu.c'))`.
- **Dependencies**: Meson `system_ss`, Kconfig-generated `CONFIG_UFS_PCI`.
- **Integration role**: Couples Kconfig enablement to actual compilation units.
- **Risks**: Missing `CONFIG_UFS_PCI` means neither controller nor LU implementation is linked.
- **Study notes**: First stop when device type isn’t present in binary despite source existing.

---

## `sources/virtualization-containers/qemu/hw/ufs/trace-events`

- **Purpose**: Declares tracepoints for runtime observability of UFS controller/LU flows and error paths.
- **Important symbols**:
  - Normal path traces: MMIO read/write, DB processing, request execution/completion, query/SCSI opcodes.
  - MCQ traces: SQ/CQ create/delete/process/complete.
  - Error traces: DMA read/write failures, invalid register offsets, invalid query idn/opcode/index, MCQ validation failures.
- **Dependencies**: QEMU trace generation pipeline; consumed via generated `trace/trace-hw_ufs.h`.
- **Integration role**: Primary introspection surface for diagnosing command flow, DMA issues, and MCQ state bugs.
- **Risks**:
  - Some format strings appear to have spacing/format inconsistencies (e.g., `%` macros with extra spaces) that can hurt log clarity.
  - Trace coverage is broad but still relies on callers placing tracepoints at the right state transitions.
- **Study notes**:
  - Map key tracepoints to major state machine transitions (`READY -> RUNNING -> COMPLETE/ERROR`).
  - Use error trace family to separate guest protocol misuse vs emulation defects.

---

## `sources/virtualization-containers/qemu/hw/ufs/trace.h`

- **Purpose**: Local include shim for generated UFS trace header.
- **Important symbols**: `#include "trace/trace-hw_ufs.h"`.
- **Dependencies**: `trace-events` codegen output.
- **Integration role**: Enables `trace_ufs_*` calls in `ufs.c`/`lu.c`.
- **Risks**: Build breakage if trace generation disabled/misaligned.
- **Study notes**: Minimal file; importance is in generated artifacts and trace-event declarations.

---

## `sources/virtualization-containers/qemu/hw/ufs/ufs.c`

- **Purpose**: Core emulation of PCI UFS host controller: MMIO regs, DMA UTRD/UPIU/PRDT handling, request scheduling/completion, query command engine, MCQ support, and Write Booster/idle background behavior.
- **Important symbols/configuration**:
  - Request pipeline: `ufs_process_db` → `ufs_process_req`/`ufs_exec_req` → `ufs_complete_req` → `ufs_sendback_req`.
  - DMA helpers: `ufs_addr_read/write`, `ufs_dma_read_*`, `ufs_dma_write_*`.
  - MMIO handling: `ufs_mmio_read/write`, `ufs_write_reg`, MCQ register writers.
  - Query engine: permission tables (`flag_permission`, `attr_permission`), `ufs_exec_query_*`, descriptor readers.
  - SCSI dispatch entry: `ufs_exec_scsi_cmd` (LU/WLUN selection).
  - MCQ machinery: SQ/CQ creation, BH-driven dequeue/enqueue, CQE writeback.
  - WB/extended features: flush/resize/status accounting and idle timer processing.
  - Device lifecycle: `ufs_realize`, `ufs_exit`, PCI and descriptor initialization.
- **Dependencies**:
  - QEMU PCI/memory/IRQ/timer/BH infrastructure.
  - `block/ufs.h` protocol structs/constants and endian field macros.
  - LU module (`ufs_init_wlu`, LU `scsi_op` callbacks).
- **Integration role**:
  - Owns controller-global state (`UfsHc`) and exposes `ufs` PCI device plus `ufs-bus`.
  - Orchestrates guest-visible register protocol and backend command execution.
  - Bridges guest transport (UTRD/UPIU/PRDT) with SCSI/block backend and query metadata responses.
- **Risks / behavior edges**:
  - Many partial implementations marked TODO (power management, full descriptor/feature support, interrupt aggregation).
  - Endianness-sensitive paths (LE UTRD/CQE + BE UPIU/query fields) are bug-prone.
  - MCQ queue fullness/emptiness logic and BH scheduling can deadlock/starve if state invariants drift.
  - Query permission tables intentionally diverge from full spec for unsupported features; guest expectations may differ.
  - VM is marked unmigratable (`ufs_vmstate.unmigratable = 1`), limiting live migration scenarios.
- **Study notes**:
  - Start with non-MCQ path, then MCQ path; compare where completion differs.
  - Validate status/interrupt semantics around `UFS_OCS_*`, `IS/IE`, and doorbell clear-notify flow.
  - For WB, follow attribute writes → sync/update helpers → idle timer operations.

---

## `sources/virtualization-containers/qemu/hw/ufs/ufs.h`

- **Purpose**: Shared public/internal header defining UFS controller/LU data structures, inline helpers, constants, and cross-file function declarations.
- **Important symbols/configuration**:
  - Core structs: `UfsHc`, `UfsLu`, `UfsRequest`, `UfsSq`, `UfsCq`, `UfsWb`, `UfsParams`.
  - Limits/constants: `UFS_MAX_LUS`, `UFS_MAX_MCQ_QNUM`, block size shift.
  - Request/result enums: `UfsRequestState`, `UfsReqResult`.
  - MCQ helpers: head/tail/empty/full accessors and update helpers.
  - Unit conversion helpers: `ufs_unit_to_byte`, `ufs_byte_to_unit`.
  - Request classification: `ufs_is_write_req`, `is_wlun`.
  - Exported APIs from `ufs.c` used in `lu.c`.
- **Dependencies**:
  - QEMU PCI/SCSI headers and protocol definitions from `block/ufs.h`.
- **Integration role**:
  - Contract layer between controller implementation (`ufs.c`) and LU implementation (`lu.c`).
  - Encodes invariants that both files depend on (state model, queue semantics, descriptor layouts).
- **Risks**:
  - Inline math depends on geometry descriptor values being initialized and endian-correct.
  - `ufs_mcq_cq_full` assumes valid `cq` and consistent queue sizing with register pointers.
- **Study notes**:
  - Treat this file as the map for state ownership and cross-module boundaries.
  - When debugging, align any `ufs.c`/`lu.c` behavior with these struct-level invariants first.

