# Research: sources/virtualization-containers/qemu/include/hw/mem/memory-device.h

Source group: `group-036397-8dfe5a6db578`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/include/hw/mem/memory-device.h`

- **Purpose**: Defines QEMU’s generic `TYPE_MEMORY_DEVICE` interface for devices that map memory into guest physical address space, including hotplug/unplug lifecycle and memslot accounting hooks.
- **Important symbols/config**:
  - `MemoryDeviceClass` callbacks: `get_addr`, `set_addr`, `get_plugged_size`, `get_memory_region`, optional `decide_memslots`, `get_memslots`, `get_min_alignment`, `fill_device_info`.
  - Memslot policy constants: `MEMORY_DEVICES_SOFT_MEMSLOT_LIMIT` (`256`), `MEMORY_DEVICES_SAFE_MAX_MEMSLOTS` (`509`).
  - Management APIs: `memory_device_pre_plug`, `memory_device_plug`, `memory_device_unplug`, `qmp_memory_device_list`, `get_plugged_memory_size`, etc.
- **Dependencies**: QOM/QDev (`qom/object.h`, `hw/core/qdev.h`), machine QAPI type (`MemoryDeviceInfo`), `MachineState`, `MemoryRegion`.
- **Integration role**: Central abstraction layer used by concrete DIMM/NVDIMM-like devices; enables machine-independent memory hotplug orchestration, address assignment, reporting, and memslot safety checks.
- **Risks**:
  - Returning inconsistent `get_memslots` vs actual RAM subregions can break KVM memslot accounting.
  - Container memory regions must only contain RAM or RAM aliases of one kind; violating this is unsupported.
  - `get_addr == 0` is overloaded as “unassigned,” so valid-zero assumptions would be incorrect.
- **Study notes**: Follow call order around pre-plug (`decide_memslots` then `get_memslots`) and how machine code combines region alignment with `get_min_alignment`.

## `sources/virtualization-containers/qemu/include/hw/mem/npcm7xx_mc.h`

- **Purpose**: Header for a stub Nuvoton NPCM7xx memory controller sysbus device.
- **Important symbols/config**:
  - `NPCM7xxMCState` with `SysBusDevice parent` and `MemoryRegion mmio`.
  - Type macros: `TYPE_NPCM7XX_MC`, `NPCM7XX_MC(obj)`.
- **Dependencies**: `system/memory.h`, `hw/core/sysbus.h`, QOM object typing.
- **Integration role**: Provides device state/type identity for board models that instantiate an NPCM7xx memory controller MMIO block; likely minimal behavior implemented in corresponding `.c`.
- **Risks**: Being a stub, missing register semantics can lead to guest driver incompatibility or silent no-op behavior if used beyond basic boot needs.
- **Study notes**: Check implementation file for realized MMIO ops and reset/default register map coverage.

## `sources/virtualization-containers/qemu/include/hw/mem/nvdimm.h`

- **Purpose**: Declares NVDIMM device/model interfaces, label storage behavior, and ACPI/NFIT plumbing for persistent memory virtualization and hotplug.
- **Important symbols/config**:
  - Device type: `TYPE_NVDIMM`, class/device structs `NVDIMMClass`/`NVDIMMDevice` (extends `PCDIMMDevice`).
  - Properties: `NVDIMM_LABEL_SIZE_PROP`, `NVDIMM_UUID_PROP`, `NVDIMM_UNARMED_PROP`.
  - Label minimum: `MIN_NAMESPACE_LABEL_SIZE` (`128 KiB`).
  - ACPI transport constants: `NVDIMM_DSM_MEM_FILE`, `NVDIMM_ACPI_IO_BASE` (`0x0a18`), `NVDIMM_ACPI_IO_LEN` (`4`).
  - Ops hooks: `read_label_data`, `write_label_data`, `realize`, `unrealize`.
  - Global state: `NVDIMMState` with DSM fw_cfg blob, FIT buffer, I/O region, persistence capability fields.
  - ACPI builders: `nvdimm_build_srat`, `nvdimm_build_acpi`, plus init/plug callbacks.
- **Dependencies**: `pc-dimm.h`, ACPI builder/linker headers, UUID utilities, QOM, `MemoryRegion`, `FWCfgState`, hotplug interfaces.
- **Integration role**: Bridges backend host memory + metadata into guest-visible NVDIMM via ACPI tables/DSM I/O; ties memory device lifecycle to firmware-exposed topology/state.
- **Risks**:
  - Label-data read/write paths must enforce bounds (`label_size`) and readonly/unarmed semantics.
  - ACPI/NFIT consistency during hotplug is sensitive (`fit_buf.dirty` indicates race/retry model).
  - UUID requirements differ by platform (notably ppc64/spapr).
- **Study notes**: Trace how `nvdimm_mr`, label area, and ACPI generation coordinate across plug/unplug to avoid stale NFIT/FIT exposure.

## `sources/virtualization-containers/qemu/include/hw/mem/pc-dimm.h`

- **Purpose**: Base abstraction for PC DIMM hotpluggable memory devices backed by host memory backends.
- **Important symbols/config**:
  - Type: `TYPE_PC_DIMM`; structs `PCDIMMDevice` and `PCDIMMDeviceClass`.
  - Core properties: `addr`, `node`, `slot`, `size`, `memdev`.
  - Sentinel: `PC_DIMM_UNASSIGNED_SLOT` (`-1`) for auto-allocation.
  - Lifecycle APIs: `pc_dimm_pre_plug`, `pc_dimm_plug`, `pc_dimm_unplug`; class hooks `realize`/`unrealize`.
- **Dependencies**: Memory subsystem (`HostMemoryBackend`, `MemoryRegion` indirectly), QDev/QOM, `MachineState`.
- **Integration role**: Common base used by specialized memory devices (including NVDIMM); machine hotplug logic relies on this shape for slot/address/node coordination.
- **Risks**:
  - Conflicts in slot/address auto-allocation if machine policy/state tracking is incomplete.
  - Backend mismatch (`hostmem` size/attributes) can surface late during realize/pre-plug.
- **Study notes**: Compare with `memory-device.h` to see where PC DIMM class behavior is adapted into the broader memory-device interface.

## `sources/virtualization-containers/qemu/include/hw/mem/sparse-mem.h`

- **Purpose**: Declares a sparse memory device helper, intended for fuzzing scenarios.
- **Important symbols/config**:
  - Type macro: `TYPE_SPARSE_MEM`.
  - Factory API: `sparse_mem_init(uint64_t addr, uint64_t length)` returning `MemoryRegion *`.
- **Dependencies**: Implied `MemoryRegion` infrastructure (header itself is minimal and relies on prior includes in users).
- **Integration role**: Utility to create memory regions with sparse behavior for testing/fuzz workloads, likely to exercise unusual access/mapping paths.
- **Risks**: Sparse mappings can hide assumptions in code expecting contiguous RAM; misuse in non-fuzz configs may produce non-representative performance/behavior.
- **Study notes**: Inspect implementation to understand backing strategy (holes, on-demand pages, fault behavior) and whether it participates in normal memslot accounting.

