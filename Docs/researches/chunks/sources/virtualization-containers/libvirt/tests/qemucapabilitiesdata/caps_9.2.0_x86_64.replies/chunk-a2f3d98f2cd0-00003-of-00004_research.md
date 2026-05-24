## CHUNK Notes — `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.replies` (00003/00004)

### Purpose
This chunk is a **QMP/QOM capability snapshot fixture** used by libvirt tests. It records QEMU 9.2.0 x86_64 introspection replies (device properties, machine types, CPU models/features, CLI options, and expected errors) so libvirt capability parsing can be regression-tested without live QEMU probing.

### Important symbols / configuration surfaced
- **Device property probes** via `device-list-properties` for storage, chipset, USB, graphics, virtio, IOMMU, memory hotplug, and PCIe infrastructure:
  - Examples: `ide-hd`, `PIIX4_PM`, `ICH9-LPC`, `pcie-root-port`, `virtio-gpu-pci`, `virtio-balloon-pci`, `virtio-mem-pci`, `virtio-iommu-pci`, `intel-iommu`, `amd-iommu`, `nvdimm`, `vhost-user-fs-device`.
- **Expected negative probes**:
  - `virtio-balloon-ccw` returns `DeviceNotFound` (expected on x86_64).
  - `scsi-block` / `scsi-generic` return explicit “dump not collected” errors (fixture-level absence, not necessarily runtime absence).
- **QOM class property probes**:
  - `memory-backend-file`, `memory-backend-memfd`, `none-machine`, `generic-pc-machine`, and very large `max-x86_64-cpu` feature/property surface.
- **Machine catalog** from `query-machines`:
  - Wide compatibility set (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `none`, etc.).
  - Notable defaults/aliases: `pc-i440fx-9.2` marked default (`alias: "pc"`), `pc-q35-9.2` (`alias: "q35"`).
- **CPU model metadata** from `query-cpu-definitions`:
  - Large set of versioned models and aliases with per-model `unavailable-features`.
- **Host CPU expansion** from `query-cpu-model-expansion`:
  - `host` expansion reveals concrete AMD host traits and Hyper-V/KVM toggles (`hv-*`, `migratable`, `invtsc`, etc.), including a `full` expansion with `hv-passthrough=true`.
- **Platform capability failures captured as expected data**:
  - `query-sev-capabilities` and `query-sgx-capabilities` fail due missing `/dev/sev` and `/dev/sgx_vepc`.

### Dependencies
- Depends on QEMU QMP/QOM schema and runtime introspection behavior for 9.2.0 x86_64.
- Depends on host-specific state for host CPU expansion and privileged device nodes (`/dev/sev`, `/dev/sgx_vepc`), which is why fixture encodes errors too.
- Consumed by libvirt test parsers that normalize/interpret properties, defaults, enums (`OnOffAuto`, `BlockdevOnError`, etc.), and missing-device outcomes.

### Integration role in libvirt tests
- Acts as a **golden reply corpus** for qemu capability detection logic.
- Validates that libvirt:
  - maps device/property availability correctly,
  - handles optional/missing devices robustly,
  - interprets machine defaults/aliases,
  - parses massive CPU feature sets and command-line option schemas,
  - tolerates environment-dependent negative replies.

### Risks / fragility points
- **High churn surface**: CPU feature lists and machine/version matrices change frequently across QEMU releases.
- **Host-coupled data**: host CPU expansions and `/dev/*` errors are environment-sensitive; fixture updates can cause noisy diffs.
- **Parser stress**: very large boolean-feature maps and mixed naming forms (`sse4.1`, `sse4-1`, `sse4_1`) are easy places for normalization bugs.
- **Session-boundary ambiguity**: ID sequence resets (`libvirt-51` then `libvirt-1/2`) suggest multiple concatenated probe sessions in the same source, which parsers must treat carefully.

### Study notes
- Track this file as **data-contract input**, not behavior code.
- When debugging capability regressions, compare by category (machines, CPU definitions, device properties, errors) rather than raw diff size.
- Pay extra attention to enum-like property types and alias/default machine entries, since those commonly impact domain XML translation and migration compatibility logic.
