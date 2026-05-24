# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.xml

Source group: `group-029772-517506a6a9f3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64+amdsev.xml`

**Purpose**
- Static libvirt test fixture capturing a full QEMU capability snapshot for `qemu-system-x86_64` (`package v9.2.0`, `version 9002000`) on an AMD host with SEV support.
- Used to regression-test libvirt capability parsing, feature gating, CPU model usability checks, and machine-type handling.

**Important symbols/configuration**
- Top-level metadata: `<emulator>`, `<version>9002000</version>`, `<package>v9.2.0</package>`, `<arch>x86_64</arch>`, `<microcodeVersion>43100247</microcodeVersion>`.
- Huge `<flag name='...'>` set covering devices/virt stack (KVM, SPICE/VNC, virtio variants, IOMMU/iommufd, TPM, migration stats, io_uring, RBD encryption, virtio-mem, SEV/SNP, etc.).
- Two host CPU baselines:
  - `<hostCPU type='kvm' ...>` reflects real host-exposed CPU features (AMD EPYC 9654 model-id, many modern extensions enabled).
  - `<hostCPU type='tcg' ...>` reflects emulated TCG feature set (many features absent or downgraded).
- Extensive `<cpu ... usable='yes|no'>` catalogs for both `kvm` and `tcg`, with `<blocker>` entries documenting why a model is not usable.
- Large machine matrix for both KVM/TCG (many `pc-i440fx-*` and `pc-q35-*` generations); defaults include `pc-i440fx-9.2` alias `pc`, and `pc-q35-9.2` alias `q35`.
- SEV block present: `<sev>` includes `cbitpos`, `reducedPhysBits`, `pdh`, `certChain`, `cpu0Id`.
- Hyper-V capability block present with supported caps and values (`spinlocks=4095`, `stimer_direct=on`, vendor `"Linux KVM Hv"`).

**Dependencies**
- Depends on libvirt’s qemu capability parser and test harness under `tests/qemucapabilitiesdata`.
- Semantics tightly coupled to QEMU’s capability reporting schema and CPU model naming/versioning.

**Integration role**
- Acts as a golden input for tests validating:
  - parsing correctness for large capability XMLs,
  - feature-to-flag mapping,
  - CPU model compatibility/blocker logic,
  - machine-type/deprecation/default selection behavior,
  - SEV/SNP and Hyper-V capability handling.

**Risks**
- High churn sensitivity: QEMU flag/model changes can break fixtures and produce noisy diffs.
- Very large fixture increases maintenance burden and review complexity.
- Security-related fields (SEV cert blobs) are embedded; typically test data, but still worth tracking provenance and update policy.
- Easy to miss regressions if tests assert only presence/absence and not semantic relationships (e.g., blocker reasons).

**Study notes**
- Read this file as a capability “truth table”: `flag` availability + CPU `usable/blocker` + machine defaults.
- Compare KVM vs TCG sections to understand how libvirt behavior diverges by accelerator.
- For AMD confidential-compute paths, focus on `sev-guest`, `sev-snp-guest`, `confidential-guest-support`, and `<sev>` payload handling.
- For compatibility behavior, prioritize machine aliases/defaults and deprecated machine entries.

