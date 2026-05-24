# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.xml

Source group: `group-029763-1021a7427d6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.0.0_x86_64.xml`

**Purpose**
- Test fixture capturing a full `qemuCaps` probe result for QEMU `v8.0.0` on `x86_64`.
- Used by libvirt tests to validate capability parsing, feature gating, CPU-model usability logic, and machine-type enumeration stability.

**Important symbols / configuration**
- Top-level identity: `emulator=/usr/bin/qemu-system-x86_64`, `version=8000000`, `package=v8.0.0`, `arch=x86_64`.
- Determinism fields: `qemuctime/selfctime/selfvers = 0` (avoids time/version noise in golden-data tests).
- Large `<flag name='...'>` set encodes device/subsystem/QMP capability switches (storage, display, IOMMU, virtio variants, migration, SEV, stats, dirty-rate, etc.).
- Two host CPU capability blocks:
  - `hostCPU type='kvm'`: hardware-accelerated feature surface (Ryzen 9 3900X-like host signature).
  - `hostCPU type='tcg'`: emulated feature surface (reduced/altered feature availability).
- Massive CPU model catalog (`<cpu type='kvm|tcg' ... usable='yes|no'>`) with explicit `<blocker>` reasons per model.
- Machine type catalog for both `kvm` and `tcg` (i440fx/q35 generations, `microvm`, `isapc`, aliases `pc`/`q35`).
- `hypervCapabilities` section (feature list + tunables like `spinlocks`, `stimer_direct`, vendor string).

**Dependencies**
- Consumed by libvirt test code that parses QEMU capabilities XML and compares expected outputs.
- Coupled to QEMU’s capability schema and naming conventions (flags, CPU properties, machine identifiers).
- Indirect dependency on x86 CPU feature taxonomy and libvirt’s CPU compatibility/blocker logic.

**Integration role**
- Golden reference for regression tests around:
  - Capability discovery normalization.
  - CPU model usability decisions (including security/feature blockers).
  - Machine-type defaults and alias handling.
  - KVM vs TCG behavior divergence.
  - Hyper-V enlightenment capability exposure.

**Risks / fragility**
- Highly version- and host-sensitive: small upstream QEMU changes can invalidate many expectations.
- Host fingerprint leakage in fixture (`AuthenticAMD`, Ryzen model string, microcode value) may cause confusion if interpreted as generic.
- Duplicate blocker entries appear in some models (e.g., repeated `avx512f`, `mpx`, `pku`), which can mask parser assumptions.
- Very large surface area increases maintenance cost and makes pinpointing regressions harder.

**Study notes**
- Treat this as a snapshot fixture, not normative capability documentation.
- For debugging failures, triage by section order: metadata → flags → hostCPU(kvm/tcg) → CPU models/blockers → machine types → Hyper-V caps.
- Pay special attention to `usable='no'` + blocker combinations; they encode most policy-sensitive expectations.

