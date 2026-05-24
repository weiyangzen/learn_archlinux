# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.xml

Source group: `group-029754-199f4b8ffd22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.1.0_x86_64+inteltdx.xml`

**Purpose**
- Static libvirt test fixture capturing a full `qemuCaps` probe result for QEMU `v10.1.0` on `x86_64`, with Intel TDX-related capability present.
- Used to regression-test libvirt’s capability parsing, feature gating, CPU model usability checks, and machine-type handling.

**Important symbols/configuration**
- Global metadata: `emulator=/usr/bin/qemu-system-x86_64`, `version=10001000`, `package=v10.1.0`, `arch=x86_64`.
- Feature flags (`<flag .../>`) are the main capability surface. Notable ones include:
  - Confidential/secure virtualization: `confidential-guest-support`, `tdx-guest`, `sev-*`.
  - IOMMU/memory/storage/network breadth: `intel-iommu.*`, `amd-iommu.*`, `virtio-*`, `vhost-*`, `nvme`, `sgx-epc`.
- CPU capability blocks:
  - Separate `hostCPU` sections for `type='kvm'` and `type='tcg'`.
  - Large `<cpu ... usable='yes|no'>` inventory with explicit `<blocker>` reasons.
- Machine inventory:
  - Many `pc-i440fx-*` and `pc-q35-*` versions; aliases `pc` and `q35`; deprecated markers preserved for compatibility tests.
- Additional structured capability sections:
  - `<sgx supported='yes'>...` with NUMA section sizing.
  - `<hypervCapabilities supported='yes'>...` with detailed Hyper-V feature flags and tunables.

**Dependencies**
- Depends on QEMU’s QMP/query output schema as consumed by libvirt.
- Consumed by libvirt test code under `tests/qemucapabilities*` that validates parser behavior against known snapshots.
- Implicitly tied to host/accelerator mode semantics (`kvm` vs `tcg`).

**Integration role**
- Acts as a golden snapshot for versioned capability behavior.
- Verifies that libvirt maps raw capabilities to internal feature bits, CPU model availability, and machine-selection policy correctly.
- Provides coverage for both hardware-accelerated and emulated execution paths in one fixture.

**Risks**
- High drift risk: upstream QEMU may rename/add/remove flags or blockers, causing brittle tests.
- Very large fixture size increases review difficulty; subtle regressions can hide in noisy diffs.
- Potentially confusing mixed signals (example: SGX section present while many SGX-related CPU properties are `false`) can lead to misinterpretation if tests assume strict consistency between sections.

**Study notes**
- Read in layers: metadata → flags → `hostCPU` (kvm/tcg) → CPU model usability/blockers → machines → SGX/Hyper-V.
- Pay attention to blocker lists; they encode why named CPU models fail on this capability set.
- Treat this as a parser contract artifact, not a normative “best config” for runtime deployment.

