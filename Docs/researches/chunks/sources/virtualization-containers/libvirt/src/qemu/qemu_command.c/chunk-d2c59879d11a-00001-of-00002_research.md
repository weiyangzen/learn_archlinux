## `sources/virtualization-containers/libvirt/src/qemu/qemu_command.c` (chunk 1/2)

### Purpose
This file is the core QEMU CLI builder in libvirt’s QEMU driver.  
It translates `virDomainDef` + `virQEMUCaps` into ordered `virCommand` arguments, mostly via JSON-backed `-object`, `-blockdev`, `-netdev`, and `-device` options.

### Important Symbols / Configuration
- Enum mappings used for stringification and legacy compatibility:
  - `qemuDiskCacheV2`, `qemuVideo`, `qemuSoundCodec`, `qemuControllerModelUSB`, `qemuNumaPolicy`, `qemuACPITableSIG`.
- Generic builders:
  - `qemuBuildObjectCommandlineFromJSON`, `qemuBuildDeviceCommandlineFromJSON`, `qemuBuildNetdevCommandlineFromJSON`.
- Address and bus resolution:
  - `qemuBuildDeviceAddressPCIGetBus`, `qemuBuildDeviceAddressProps`, `qemuBuildDeviceAddresDriveProps`.
- Virtio model synthesis:
  - `qemuBuildVirtioDevGetConfig*`, `qemuBuildVirtioDevProps`.
- Major device families handled in this chunk:
  - disks/storage, controllers, filesystems (9p/virtiofs/MTP), netdev/nics, hostdev (PCI/USB/SCSI/mdev), RNG, sound/video/input, watchdog, memballoon, IOMMU, SMBIOS/sysinfo, CPU, clock, machine/memory/smp/iothreads.
- Memory backend logic:
  - `qemuBuildMemoryBackendProps` selects `memory-backend-ram/file/memfd/epc`, hugepage policy, NUMA placement, prealloc/thread-context behavior.

### Dependencies
- Heavy use of libvirt internals:
  - domain model: `domain_conf.h`, `domain_addr.h`, `domain_interface.h`.
  - QEMU integration: `qemu_capabilities.h`, `qemu_monitor` helpers, `qemu_block.h`, `qemu_chardev.h`, `qemu_fd.h`.
  - utilities: `virJSONValue*`, `virBuffer`, `virCommand`, bitmap/NUMA helpers, alias helpers.
- Depends on capability probing (`virQEMUCapsGet*`) for almost every feature gate.

### Integration Role
- This is launch-time command composition glue between validated XML and QEMU runtime.
- It preserves ABI/compat behavior across QEMU versions by:
  - switching JSON vs legacy key-value syntax,
  - using implicit device defaults when controllers are built-in,
  - adding compatibility flags based on machine type/arch/capabilities.
- It also prepares objects that later runtime logic references (secret objects, iommufd, iothreads, memory backends, chardev aliases).

### Risks / Fragility
- High complexity and branching by arch/machine/capability; regressions are easy when adding new models.
- Ordering sensitivity: many objects must be emitted before dependent devices.
- Alias dependence is strict; missing aliases fail command generation.
- Some functions mutate domain state during build (`qemuBuildClockArgStr` adjusts variable clock fields), so reentrancy assumptions matter.
- `qemuBuildAcpiNodesetProps` uses static `giIndex`, which may reduce determinism across repeated builds in one daemon lifetime.
- Capability fallback paths mix old/new syntax; subtle behavior drift can occur across QEMU upgrades.

### Study Notes
- Read this file by pipeline stage:
  1. machine/accel/cpu/clock/memory/smp
  2. controllers/iommu/iothreads
  3. storage/blockdev
  4. net/chardev/input/sound/video
  5. platform metadata (SMBIOS/sysinfo/watchdog/VMGenID)
- For debugging a bad launch arg, start from the specific `qemuBuild*CommandLine` family function, then trace:
  - alias creation,
  - capability checks,
  - JSON property assembly,
  - final `virCommandAddArg*` call.
- This chunk ends mid-function (`qemuBuildNumaCellCache`), so NUMA/HMAT details continue in chunk 2.
