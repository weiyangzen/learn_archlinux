# Research: sources/virtualization-containers/qemu/hw/mem/memory-device-stubs.c

Source group: `group-036271-93da70537eaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/hw/mem/Kconfig`
- Purpose: defines build-time feature gates for memory-device-related code in `hw/mem`.
- Important symbols/config:
- `DIMM` and `NVDIMM` both `select MEM_DEVICE`.
- `CXL_MEM_DEVICE` defaults `y if CXL`, and also `select MEM_DEVICE`.
- `SPARSE_MEM` is independent (test/fuzz helper path).
- Integration role: these symbols drive Meson conditionals and whether real implementations vs stubs are linked.
- Risks: enabling `CXL` implicitly enables Type-3 code paths; disabling `MEM_DEVICE` removes core hotplug memory interface users depend on.

## `sources/virtualization-containers/qemu/hw/mem/cxl_type3.c`
- Purpose: full CXL Type-3 (memory expander) PCIe device implementation, including static memory, dynamic capacity (DCD), DOE/CDAT, RAS/AER, CCI/event injection, and QMP control surface.
- Important symbols/config:
- `CXL_T3_MSIX_*` vector layout; `CXL_CAPACITY_MULTIPLIER` (256 MiB alignment unit).
- Device properties (`memdev`, `persistent-memdev`, `volatile-memdev`, `volatile-dc-memdev`, `num-dc-regions`, `lsa`, link speed/width, `x-256b-flit`, `hdm-db`).
- Core lifecycle: `ct3_realize`, `ct3d_reset`, `ct3_exit`, plus class wiring in `ct3_class_init`.
- Memory translation path: `cxl_type3_dpa` + `cxl_type3_hpa_to_as_and_dpa` + `cxl_type3_read/write`.
- Dependencies: PCIe core, MSI-X, DOE, AER, CXL component/device register blocks, host memory backends/address spaces, QAPI QMP command types, GLib containers/bitmaps, QEMU range + locking helpers.
- Integration role: this is the concrete backend for `TYPE_CXL_TYPE3`; it plugs into QEMU object model, memory API, and QMP command plane for testing/error/event injection.
- Risks:
- Multiple TODO/partial features (dynamic capacity currently volatile-only; forced release unsupported; some values “made up”/placeholder-like).
- `qmp_cxl_inject_uncorrectable_errors()` header length guard appears weak (`header_count > 32` is unreachable with current loop condition), so oversize input handling may be incomplete.
- Early `cxl_setup_memory()` failure after marking backends mapped can leave partial state unless caller cleanup path covers every branch.
- CDAT performance numbers are synthetic; guest behavior tests should not treat them as authoritative hardware modeling.
- Study notes: follow flow in this order for comprehension: properties -> `cxl_setup_memory` -> DVSEC/register init -> DOE/CDAT -> HPA->DPA path -> QMP injection/event paths -> DCD extent bookkeeping.

## `sources/virtualization-containers/qemu/hw/mem/cxl_type3_stubs.c`
- Purpose: compile-time stubs when CXL Type-3 feature is not built in.
- Important symbols/config: exports same QMP entry points as real implementation.
- Dependencies: QAPI CXL command definitions and `Error`.
- Integration role: preserves linker/API surface so monitor/QMP code builds regardless of `CONFIG_CXL_MEM_DEVICE`.
- Risks: three event-injection stubs are empty (no error), while poison/error/DC functions explicitly fail with “not compiled in”; this inconsistency can cause silent no-op behavior.

## `sources/virtualization-containers/qemu/hw/mem/memory-device-stubs.c`
- Purpose: fallback stubs for generic memory-device query helpers.
- Important symbols/config: `qmp_memory_device_list()`, `get_plugged_memory_size()`, memslot helpers.
- Integration role: used when memory-device subsystem is not compiled.
- Risks: `get_plugged_memory_size()` returns `(uint64_t)-1` sentinel, so callers must treat this as “unsupported,” not a valid size.

## `sources/virtualization-containers/qemu/hw/mem/memory-device.c`
- Purpose: common memory-device interface and machine-level memory hotplug accounting/placement logic.
- Important symbols/config:
- Address placement/fragmentation handling via `memory_device_get_free_addr()`.
- Memslot policy functions (`memory_device_memslot_decision_limit`, `memory_device_check_addable`).
- Lifecycle hooks: `memory_device_pre_plug`, `memory_device_plug`, `memory_device_unplug`.
- QMP query path: `qmp_memory_device_list()`.
- Dependencies: machine state (`MachineState`/`DeviceMemoryState`), KVM/vhost memslot APIs, QOM traversal, memory region/range API, tracepoints.
- Integration role: shared substrate used by DIMM/NVDIMM and other `TYPE_MEMORY_DEVICE` implementations.
- Risks:
- Placement is first-fit over sorted regions; heavy alignment constraints can fragment `maxmem`.
- Memslot availability depends on both KVM and vhost; mismatched expectations surface late at hotplug.
- Listener-based “used memslots” assumes RAM-region-to-memslot mapping heuristics that can over-estimate in edge cases (as documented in comments).
- Study notes: read alongside `pc-dimm.c`; `memory_device.c` owns generic policy, while DIMM classes provide `get_addr/set_addr/get_memory_region/fill_device_info`.

## `sources/virtualization-containers/qemu/hw/mem/meson.build`
- Purpose: build graph for `hw/mem`.
- Important symbols/config:
- Always builds `memory-device.c` into `mem_ss`.
- Conditional sources: `pc-dimm.c`, `nvdimm.c`, `npcm7xx_mc.c`, `cxl_type3.c`, `sparse-mem.c`.
- Always adds stub objects (`cxl_type3_stubs.c`, `memory-device-stubs.c`) to `stub_ss`.
- Integration role: ties Kconfig symbols (`CONFIG_*`) to concrete compilation units.
- Risks: mis-set config can link stubs while features appear present at API level.

## `sources/virtualization-containers/qemu/hw/mem/npcm7xx_mc.c`
- Purpose: minimal NPCM7xx memory controller model stub (primarily to satisfy boot flow expectations).
- Important symbols/config:
- MMIO window size `4 KiB`.
- Read at offset `0` returns `0x100` to bypass bootloader DDR-training path.
- Integration role: sysbus device exporting one MMIO region, logs unimplemented accesses.
- Dependencies: QOM/sysbus/memory-region APIs, logging.
- Risks: intentionally incomplete behavior; safe for bring-up, not functional DDR controller emulation.

## `sources/virtualization-containers/qemu/hw/mem/nvdimm.c`
- Purpose: NVDIMM specialization on top of `pc-dimm` and `memory-device` interfaces, including label area management and PMEM semantics.
- Important symbols/config:
- Object properties: `label-size`, `uuid`, `unarmed`.
- Region prep in `nvdimm_prepare_memory_region()` splits backend into PMEM payload + label area.
- Label I/O hooks: `nvdimm_read_label_data`, `nvdimm_write_label_data`.
- Dependencies: host memory backend, PMEM persistence helper (`pmem_memcpy_persist`), QOM property/visitor API.
- Integration role: provides NVDIMM-specific behavior while reusing generic DIMM hotplug and memory-device accounting.
- Risks:
- Backend too small or misaligned relative to label/alignment is a hard error.
- Write path enforces read-only/unarmed constraints; wrong backend mode can fail realize.
- Label durability depends on guest shutdown behavior (explicitly noted in comments).

## `sources/virtualization-containers/qemu/hw/mem/pc-dimm.c`
- Purpose: DIMM hotplug device implementation and `TYPE_MEMORY_DEVICE` adapter for conventional RAM DIMMs.
- Important symbols/config:
- DIMM props: `addr`, `node`, `slot`, `memdev`; derived `size` property.
- Slot management via bitmap (`pc_dimm_get_free_slot`).
- Hotplug lifecycle: `pc_dimm_pre_plug`, `pc_dimm_plug`, `pc_dimm_unplug`.
- Dependencies: machine NUMA state, host memory backend mapping flags, migration RAM registration, generic memory-device API.
- Integration role: primary concrete hotpluggable memory module; NVDIMM subclasses this type.
- Risks:
- Strict NUMA/slot validation; wrong machine config (`slots`, NUMA nodes, `maxmem`) blocks realize/pre-plug.
- Backend reuse is prohibited (`host_memory_backend_is_mapped`), which is correct but a common operator misconfiguration.
- Study notes: follow `realize` (device-level checks) vs `pre_plug` (machine placement/memslot checks); both are required for full hotplug behavior.

## `sources/virtualization-containers/qemu/hw/mem/sparse-mem.c`
- Purpose: sparse, lazily-backed memory device for fuzzing/testing (`qtest` only).
- Important symbols/config:
- Block granularity `SPARSE_BLOCK_SIZE=4 KiB`.
- Properties: `baseaddr`, `length`, `maxsize`.
- Allocation-on-write semantics: backing blocks created only on non-zero writes and while below `maxsize`.
- Dependencies: sysbus + MMIO ops, GLib hash table, qtest gate.
- Integration role: lightweight test device to emulate large address ranges with small host memory footprint.
- Risks:
- Not usable outside QTest (`realize` rejects normal runtime).
- Backing-limit condition uses `< maxsize`; exact-boundary allocation is rejected (intentional or off-by-one depending on expectation).
- Unallocated reads return zero, which may hide bugs if tests assume strict fault semantics.

## `sources/virtualization-containers/qemu/hw/mem/trace-events`
- Purpose: tracepoint declarations for DIMM assignment and memory-device plug lifecycle.
- Important symbols/config: `mhp_pc_dimm_assigned_slot`, `memory_device_pre_plug`, `memory_device_plug`, `memory_device_unplug`.
- Integration role: observability hooks used by QEMU tracing backends.
- Risks: no functional risk; missing trace enablement reduces diagnosability of hotplug placement issues.

## `sources/virtualization-containers/qemu/hw/mem/trace.h`
- Purpose: local trace include shim for `hw/mem`.
- Important symbols/config: includes generated `trace/trace-hw_mem.h`.
- Integration role: binds module sources to generated trace prototypes/macros.
- Risks: tightly coupled to trace codegen; build-system trace generation failures surface as compile errors here.

