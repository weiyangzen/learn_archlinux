# Research: sources/virtualization-containers/qemu/include/hw/cxl/cxl_component.h

Source group: `group-036379-f749177713ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl.h`
- **Purpose:** Top-level CXL host/fabric declarations tying together host bridges, fixed memory windows (CFMW/FMW), and upstream/downstream port type plumbing.
- **Important symbols/config:** `CXLFixedWindow`, `CXLState`, `CXLHost`; constants like `CXL_WINDOW_MAX`, `CXL_NUM_EXTENTS_SUPPORTED`, BAR indices (`CXL_COMPONENT_REG_BAR_IDX`, `CXL_DEVICE_REG_BAR_IDX`), and cache-line size.
- **Dependencies:** QAPI machine option types (`CXLFixedMemoryWindowOptionsList`), PCI host core, and CXL submodules (`cxl_pci.h`, `cxl_component.h`, `cxl_device.h`).
- **Integration role:** Defines the shared state that machine/board init code uses to configure CXL windows and connect host bridges to downstream CXL topology.
- **Risks:** Hard-coded array sizes (`target_hbs[16]`, window limits) can become topology bottlenecks; TODO indicates interleaving model is incomplete (no XOR interleave).
- **Study notes:** Follow `TYPE_CXL_FMW`, `TYPE_PXB_CXL_HOST`, `TYPE_CXL_USP`, `TYPE_CXL_DSP` into implementation files to see lifecycle, property parsing, and memory map installation order.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_cdat.h`
- **Purpose:** Wire format/types for CDAT over PCIe DOE Table Access, including request/response structures and CDAT entry schemas.
- **Important symbols/config:** `CXL_DOE_PROTOCOL_CDAT`, `CDATReq`, `CDATRsp`, `CDATType`, and `CDATObject` callback model (`build_cdat_table`, `free_cdat_table`); many `QEMU_BUILD_BUG_ON` size guards.
- **Dependencies:** CXL vendor ID from `cxl_pci.h`; DOE header/protocol framing from `pcie_doe.h`.
- **Integration role:** Lets CXL components/devices publish topology and performance attributes to software/firmware via DOE.
- **Risks:** Spec-version sensitivity (comments cite CDAT 1.03 / CXL 3.1); packed layout mismatches would break interoperability; dynamic table lifecycle (`to_update`, `buf`, `built_buf`) can leak/stale if update paths are incomplete.
- **Study notes:** Trace `CDATObject` users and `cxl_doe_cdat_*` calls to understand when tables are rebuilt vs served from cached buffer.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_component.h`
- **Purpose:** Defines CXL component register block model (CXL.io + CXL.cache/mem), capability register layouts, decoder control fields, and helper APIs.
- **Important symbols/config:** Large register macro set (`REG32/REG64`, `FIELD`), capability offsets/versions, `HDM_DECODER_INIT`, `CXLComponentState`, `ComponentRegisters`, BI explicit-commit state (`BIState`).
- **Dependencies:** QEMU register framework, ranges, CDAT definitions, QAPI `Error`, and PCI/CXL glue from other headers.
- **Integration role:** Canonical register schema used by host bridges, ports, and devices to expose consistent CXL component behavior and DVSECs/CDAT hooks.
- **Risks:** Offset arithmetic is dense and spec-coupled; dual constants (`HDM_DECODE_MAX` vs `CXL_HDM_DECODER_COUNT`) can diverge semantically; explicit commit timeout/state handling is easy to mis-sequence.
- **Study notes:** Start from `cxl_component_register_init_common()` and `cxl_component_create_dvsec()` to see per-device-type capability nulling and DVSEC composition logic.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_device.h`
- **Purpose:** Main device-side CXL memory-device/mailbox/event/dynamic-capacity model, including type-3 device state and command-processing interfaces.
- **Important symbols/config:** `CXLDeviceState`, `CXLCCI`, mailbox constants (`CXL_MAILBOX_*` sizes), return codes (`CXLRetCode`), event log structs, poison/maintenance/extents data structures, and `CXLType3Dev`.
- **Dependencies:** Component layer, PCI device core, register framework, and event type definitions (`cxl_events.h`); timer/thread/mutex/list primitives from QEMU core.
- **Integration role:** Core contract for emulating CXL.mem device registers and mailbox command sets; ties host memory backends, DOE CDAT, events, and dynamic-capacity management into one device object.
- **Risks:** High concurrency surface (bg ops timer + abort lock + event locks + bitmap lock); many packed payload structs are spec-fragile; multiple CCI instances in one device increase routing/ownership complexity.
- **Study notes:** Follow `cxl_process_cci_message()`, `cxl_event_*`, and extent helpers to understand mailbox dispatch, asynchronous command completion, and dynamic-capacity state transitions.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_events.h`
- **Purpose:** Defines CXL event log taxonomy and binary payload formats for Get/Clear Event Records and specific event record classes.
- **Important symbols/config:** `CXLEventLogType`, `CXLEventRecordHdr`, `CXLGetEventPayload`, `CXLClearEventPayload`, interrupt policy (`CXLEventInterruptPolicy`), record-specific structs (media/DRAM/module/dynamic-capacity/sparing), and UUID constants.
- **Dependencies:** `qemu/uuid.h` and `BIT()` conventions; consumed heavily by device mailbox/event handlers.
- **Integration role:** Shared ABI for event creation, serialization, and guest retrieval over CXL mailbox commands.
- **Risks:** Packing/endianness correctness is critical; fixed-size reserved regions may hide version deltas between CXL 3.1 and 3.2; mis-set validity flags can create semantically invalid records.
- **Study notes:** Cross-check each struct with command handlers that populate it, especially dynamic-capacity and sparing events where flags/UUID coherence matters.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_host.h`
- **Purpose:** Host/machine-level initialization API for wiring CXL state, fixed memory windows, and PXB registration into a board.
- **Important symbols/config:** `cxl_machine_init`, `cxl_fmws_link_targets`, `cxl_hook_up_pxb_registers`, `cxl_fmws_set_memmap`, `cxl_fmws_update_mmio`, `cxl_fmws_get_all_sorted`, `cfmws_ops`.
- **Dependencies:** Top-level CXL state (`cxl.h`) and board framework (`boards.h`).
- **Integration role:** Bridge between machine creation flow and runtime CXL memory-map/window setup.
- **Risks:** Ordering-sensitive API surface (link targets, then map, then MMIO update) can produce invalid decode windows if called incorrectly.
- **Study notes:** Read board init call sites to confirm exact sequencing and error propagation strategy.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_mailbox.h`
- **Purpose:** Bit definitions for mailbox command-effect flags.
- **Important symbols/config:** `CXL_MBOX_*` flags covering reset requirements, immediate-change classes, background op semantics, and CEL validity bits.
- **Dependencies:** None beyond base C macros.
- **Integration role:** Used by command metadata/effect reporting (e.g., Command Effects Log exposure and policy behavior).
- **Risks:** Flag semantics are easy to misuse if command tables and runtime behavior diverge.
- **Study notes:** Map these bits to each registered command’s `effect` field in command tables.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_pci.h`
- **Purpose:** CXL-over-PCIe DVSEC type/layout definitions and constants (IDs, lengths, revisions, BAR/locator identifiers).
- **Important symbols/config:** `CXL_VENDOR_ID`, DVSEC ID enum (`PCIE_CXL_DEVICE_DVSEC`, `REG_LOC_DVSEC`, etc.), packed structs for each DVSEC flavor, `RBI_*`/`BEI_*` indicators.
- **Dependencies:** QEMU packed-struct/build-bug macros; consumed by component/device DVSEC construction paths.
- **Integration role:** Encodes PCIe config-space capability data that advertises CXL functionality and register block locations to software.
- **Risks:** Strict length/revision coupling to spec; any mismatch in struct packing or advertised length can break guest driver parsing.
- **Study notes:** Trace `cxl_component_create_dvsec()` and PCI config writers to verify which DVSECs are emitted per device role.

### `sources/virtualization-containers/qemu/include/hw/cxl/cxl_port.h`
- **Purpose:** Physical-port control/status constants and PERST timing helper for port-management flows.
- **Important symbols/config:** Port config/link/device-mode constants, `CXLPhyPortPerst`, `ASSERT_WAIT_TIME_MS`, `cxl_init_physical_port_control()`, `cxl_perst_asserted()`.
- **Dependencies:** QEMU threading (`QemuMutex`, `QemuThread`).
- **Integration role:** Supports physical-port state machines (bind/unbind/reset timing) likely used by port-control mailbox commands.
- **Risks:** `cxl_perst_asserted()` relies on timing field semantics; if `asrt_time` lifecycle is inconsistent, reset-state reporting can be wrong.
- **Study notes:** Inspect where `asrt_time` is updated and how assert/deassert thread synchronization is enforced.

