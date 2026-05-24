# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.xml

Source group: `group-029752-cc22a4aa1381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64.xml`

**Purpose**
- Static libvirt test fixture representing QEMU capability probing output for `v10.0.0` on `x86_64`.
- Used to validate capability parsing and feature-gating logic without requiring live QEMU probing in tests.

**Important symbols / configuration**
- Root metadata: `<emulator>`, `<version>10000000</version>`, `<package>v10.0.0</package>`, `<arch>x86_64</arch>`, `<microcodeVersion>`.
- Capability surface: large `<flag name='...'>` set covering devices, accelerators, migration/block APIs, memory backends, confidential guest support, IOMMU variants, graphics/display backends, etc.
- CPU capability matrices:
- `hostCPU type='kvm'` and `hostCPU type='tcg'` each enumerate many `<property>` entries (`value`, optional `migratable`).
- Extensive `<cpu type='kvm|tcg' name='...'>` model catalog with `usable='yes|no'` and `<blocker>` reasons.
- Machine types:
- Long list of `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `x-remote`, with defaults, deprecations, `maxCpus`, ACPI, NUMA flags.
- Hyper-V exposure:
- `<hypervCapabilities supported='yes'>` plus supported caps and settings (`spinlocks`, `vendor_id`, `stimer_direct`, `tlbflush_*`).

**Dependencies**
- Depends on libvirt’s QEMU capability XML schema/loader in test code.
- Semantics depend on QEMU’s reported feature names and CPU model naming conventions (KVM and TCG paths).

**Integration role**
- Acts as a regression anchor for libvirt logic that maps raw QEMU probe results to domain XML validation, CPU model usability decisions, machine-type availability, and feature negotiation.
- Especially important for compatibility checks where `blocker` lists drive “usable/no” CPU model decisions.

**Risks**
- Fixture is very host-influenced (e.g., AMD Ryzen host properties, microcode values), so accidental normalization assumptions can break cross-host expectations.
- High churn risk when QEMU renames/adds/removes flags or CPU blockers.
- Duplication between KVM and TCG sections increases maintenance burden and mismatch risk.
- Test brittleness if parser assumes ordering rather than semantic presence.

**Study notes**
- Treat this as a snapshot contract: parse by semantic keys (`flag`, `property name`, `cpu name/type`, `blocker`) not by position.
- Focus review on:
- new/removed flags,
- `usable` flips and blocker deltas,
- machine default/deprecation changes,
- KVM vs TCG divergence in the same model family.
- Useful for understanding libvirt’s CPU compatibility behavior: blocker lists are the critical decision data.

