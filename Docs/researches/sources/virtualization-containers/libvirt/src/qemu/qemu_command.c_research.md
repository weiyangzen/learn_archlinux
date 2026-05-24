# Research: sources/virtualization-containers/libvirt/src/qemu/qemu_command.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/libvirt/src/qemu/qemu_command.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_command.c/chunk-d2c59879d11a-00001-of-00002_research.md` |
| 2 | 262144-385572 | `Docs/researches/chunks/sources/virtualization-containers/libvirt/src/qemu/qemu_command.c/chunk-d2c59879d11a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d2c59879d11a-00001-of-00002`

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

### Chunk 2: `chunk-d2c59879d11a-00002-of-00002`

### `sources/virtualization-containers/libvirt/src/qemu/qemu_command.c` (chunk `d2c59879d11a-00002-of-00002`)

**Purpose (in this chunk)**
- Implements major mid/late-stage QEMU CLI assembly for a VM: NUMA/HMAT, memory devices, audio, graphics, networking, character devices, TPM, launch security, shmem/vsock/crypto/pstore, seccomp/compat flags, and final orchestration in `qemuBuildCommandLine()`.
- Also includes reusable “props builder” helpers that convert libvirt domain structs into QEMU JSON/object/netdev/device arguments.

**Important symbols and configuration paths**
- NUMA/HMAT:
  - `qemuBuildNumaCommandLine`, `qemuBuildNumaHMATCommandLine`, `qemuBuildNumaCPUs`
  - Enforces HMAT initiator rules and distance matrix emission.
- Audio:
  - `qemuBuildAudioCommandLineArg` + backend-specific helpers (`ALSA`, `JACK`, `PulseAudio`, `PipeWire`, etc.)
  - PipeWire env handling in `qemuBuildAudioPipewireAudioEnv`.
- Graphics:
  - `qemuBuildGraphics*CommandLine` for `SDL`, `VNC`, `SPICE`, `EGL_HEADLESS`, `DBUS`.
  - Per-type auth/TLS/SASL/options wiring.
- Networking:
  - `qemuBuildInterfaceConnect`, `qemuBuildInterfaceCommandLine`, `qemuBuildNetCommandLine`
  - Handles tap/vhost/vDPA FD setup, bandwidth/MTU/QoS, `-netdev` + NIC device/legacy forms.
- Devices/security:
  - Smartcard/shmem/serial/parallel/channel/console/redirdev/TPM/SEV/SEV-SNP/PV/TDX/vsock/crypto/pstore/panic/vmcoreinfo.
- Top-level flow:
  - `qemuBuildCommandLineValidate` pre-checks.
  - `qemuBuildCommandLine` orders all subsystem builders into one command.

**Dependencies and coupling**
- Heavy dependency on libvirt core types and helpers: `virDomainDef`, `virCommand`, `virJSONValue`, `virBuffer`, `virQEMUCaps`, storage/network/security subsystems.
- Capability-gated behavior via `virQEMUCapsGet(...)` and machine/arch checks (`ARCH_IS_X86`, ARM/RISCV/LoongArch checks).
- Integrates with host services/env: Open vSwitch, PipeWire/SDL env vars, SASL paths, TPM device nodes, fd passing.

**Integration role**
- This file segment is the central translation layer from normalized domain config to concrete QEMU argv/env/fd passing.
- It enforces ordering constraints and compatibility fallbacks before launch (or rejects unsupported combinations early).
- It bridges static config (domain XML-derived structs) and runtime host resources (fds, sockets, kernel devices).

**Notable risks and sharp edges**
- Ordering-sensitive arguments:
  - HMAT cache must follow HMAT latency/bandwidth.
  - `-display none`/`-nographic` ordering relative to serial/monitor is critical.
- Feature gating complexity:
  - Many code paths depend on precise `qemuCaps`; drift can cause false rejects or bad CLI.
- Resource lifecycle:
  - FD transfer/cleanup and nwfilter teardown paths must stay correct on partial failures.
- Security surface:
  - Env passthrough (`PIPEWIRE_*`, `SASL_CONF_PATH`, etc.) and secret-object wiring require careful review to avoid leaks/misconfiguration.
- Backend-specific validation gaps can propagate runtime QEMU errors if not caught in pre-validation.

**Study notes**
- Read this chunk as repeated pattern: `build props -> capability/validation checks -> add object/device/netdev args -> cleanup on error`.
- For debugging launch failures, start at `qemuBuildCommandLine()` call order, then inspect subsystem builder output one stage at a time.
- Good test targets: HMAT initiator edge cases, graphics TLS/SASL combos, net FD cleanup on failure, TPM passthrough open errors, and deprecation behavior mapping (`-compat`).
