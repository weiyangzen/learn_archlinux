# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.xml

Source group: `group-029751-d4223792d751`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.0.0_x86_64+amdsev.xml`

- **Purpose**
  - Golden test fixture for libvirt’s QEMU capability parsing/normalization on `x86_64` with QEMU `v10.0.0`, KVM, and AMD SEV support.
  - Encodes expected capability graph so tests can verify feature gating, CPU model usability, machine-type handling, and security feature exposure.

- **Important symbols/configuration**
  - Root: `<qemuCaps>` with version markers: `<version>10000000</version>`, `<package>v10.0.0</package>`, `<arch>x86_64</arch>`.
  - Feature switches: large `<flag name='...'>` set (device, accel, migration, memory backend, crypto, IOMMU, confidential guest, etc.).
  - CPU capability matrices:
    - `<hostCPU type='kvm' ...>` and `<hostCPU type='tcg' ...>` with per-feature `<property ... value='...'>`.
    - Extensive `<cpu type='kvm|tcg' name='...'>` entries with `usable='yes|no'` plus `<blocker>` reasons.
  - Machine type inventory:
    - Many `pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, `x-remote`.
    - Includes defaults, deprecation markers, max CPU limits, ACPI flags.
  - Confidential computing:
    - `<sev>` block includes `cbitpos`, `reducedPhysBits`, and attestation material (`pdh`, `certChain`, `cpu0Id`).
    - Flags include `sev-guest`, `sev-snp-guest`, `confidential-guest-support`, SEV launch-secret/kernel-hash features.
  - Hyper-V emulation:
    - `<hypervCapabilities supported='yes'>` with caps (`synic`, `stimer`, `tlbflush`, etc.) and tunables (`spinlocks`, `vendor_id`).

- **Dependencies**
  - Depends on QEMU capability probing output format for 10.0.0.
  - Host profile baked into fixture (AMD EPYC model/microcode and KVM/TCG feature deltas).
  - Consumed by libvirt test harness for qemu capability data regression checks.

- **Integration role**
  - Serves as expected input/output fixture for tests that map raw QEMU probe data into libvirt internal capability decisions.
  - Validates that libvirt correctly interprets:
    - device/feature flags,
    - CPU model availability and blocker logic,
    - machine compatibility/deprecation behavior,
    - SEV/SNP and Hyper-V capability exposure.

- **Risks**
  - High brittleness to upstream QEMU feature churn: new/renamed flags or CPU blockers can break tests.
  - Host-specific details (microcode/model, SEV cert blobs) make fixture large and hard to diff/review.
  - Duplicate large KVM/TCG matrices increase maintenance cost and risk of inconsistent updates.

- **Study notes**
  - Read this as a structured snapshot, not hand-authored config.
  - Focus review on semantic clusters:
    - global flags,
    - KVM vs TCG hostCPU property differences,
    - CPU `usable`/`blocker` transitions,
    - machine default/deprecated/maxCpus fields,
    - SEV + Hyper-V sections.
  - For debugging regressions, compare blocker deltas first; they usually explain model usability failures quickly.

