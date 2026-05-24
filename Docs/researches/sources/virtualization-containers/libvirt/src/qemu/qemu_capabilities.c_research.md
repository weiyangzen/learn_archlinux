# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_capabilities.c

Source group: `group-029627-65aa4a174fa0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/src/qemu/qemu_capabilities.c`

### Purpose
Core capability engine for libvirt’s QEMU driver. It:
- Probes a QEMU binary (via QMP + limited command-line/schema checks),
- Normalizes findings into `virQEMUCaps` flags and per-accelerator metadata,
- Caches/loads capabilities as XML with invalidation logic,
- Exposes helpers used to build host/guest/domain capability models.

### Important symbols and configuration
- **Capability enum/string ABI map**: `VIR_ENUM_IMPL(virQEMUCaps, ...)`  
  Large stable string table; comments note strings must not change (persisted in status/cache flows).
- **Primary data models**:
  - `virQEMUCapsMachineType` (machine name/alias/defaultCPU/maxCpus/hotplug/acpi/etc.)
  - `virQEMUCapsHostCPUData` (QEMU-reported + libvirt-expanded host CPU views)
  - `virQEMUCapsAccel` (per virt type: machine list, host CPU, CPU defs)
  - `virQEMUCaps` (global flags/version/binary + accel-specific subcaps + SEV/SGX/GIC/Hyper-V)
- **Feature detection maps**:
  - `virQEMUCapsCommands[]` (QMP command presence -> cap bits)
  - `virQEMUCapsObjectTypes[]` (QOM object/device names -> cap bits)
  - `virQEMUCapsDeviceProps[]`, `virQEMUCapsObjectProps[]`, `virQEMUCapsMachineProps[]`
  - `virQEMUCapsQMPSchemaQueries[]` (QAPI path checks -> cap bits)
- **Version gate**: `QEMU_MIN_MAJOR/MINOR/MICRO = 7.2.0`.
- **Preferred machine policy**: `preferredMachines[]` overrides volatile QEMU defaults for stable libvirt behavior.

### Dependencies
- **QEMU monitor/process layer**: `qemu_monitor.h`, `qemu_qapi.h`, `qemu_process.h` (all runtime probing).
- **Libvirt core infra**: `virfilecache`, `vircaps`, `vircpu`, `virxml`, `virbitmap`, error/logging utilities.
- **Host/platform checks**: `/dev/kvm`, kernel module params, sysfs/procfs, uname, optional KVM ioctls, Apple HVF sysctl.
- **Domain-side integration**: fills `virDomainCaps*` structures (CPU, devices, launch security, firmware/loader/varstore, etc.).

### Integration role
- Entry points:
  - Probe/build: `virQEMUCapsNewForBinaryInternal`, `virQEMUCapsInitQMP*`
  - Cache: `virQEMUCapsCacheNew`, `virQEMUCapsCacheLookup*`, `virQEMUCapsLoadCache`, `virQEMUCapsFormatCache`
  - Consumption: `virQEMUCapsFillDomainCaps`, many `virQEMUCapsFillDomainDevice*` helpers
- Acts as the **single translation layer** from low-level QEMU feature surface to stable libvirt domain capability semantics.

### Risks and maintenance hotspots
- **Manual mapping drift**: very large hardcoded tables (commands/object names/property names/QAPI paths) can desync with upstream QEMU naming changes.
- **Ordering/compat assumptions**: preferred machine insertion and alias/canonical handling affect defaults and user-visible behavior.
- **Cache correctness complexity**: invalidation depends on binary/module mtimes, libvirt version, host CPU signature, microcode, kernel, `/dev/kvm` usability, nesting/secure-guest toggles.
- **Architecture-specific edge cases**: x86/ARM/S390/PPC special handling (CPU model expansion, feature translations, deprecated properties, host passthrough restrictions).
- **Probe fragility**: some features still rely on `query-command-line-options` (commented as legacy/incomplete).

### Study notes
- Best way to understand flow:
  1. `virQEMUCapsInitQMPMonitor` probe sequence,
  2. `virQEMUCapsInitProcessCaps` post-processing,
  3. host CPU model init (`virQEMUCapsInitHostCPUModel`),
  4. cache serialize/load (`virQEMUCapsFormatCache` / `virQEMUCapsLoadCache`),
  5. domain caps synthesis (`virQEMUCapsFillDomainCaps`).
- For behavior changes, inspect both:
  - flag-setting source (schema/object/property table),
  - downstream consumer in `virQEMUCapsFillDomain*` / machine/CPU selection helpers.

