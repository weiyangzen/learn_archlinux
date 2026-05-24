# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.xml

Source group: `group-029773-8d0e4c5165a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_x86_64.xml`

- **Purpose**
  - Static capability snapshot fixture for libvirt tests, representing `qemu-system-x86_64` package `v9.2.0` on `x86_64`.
  - Encodes what QEMU reports (devices, CPU models, machine types, Hyper-V caps) so capability parsing/normalization logic can be regression-tested deterministically.

- **Important symbols / configuration**
  - Root metadata: `<version>9002000</version>`, `<package>v9.2.0</package>`, `<arch>x86_64</arch>`.
  - Global `<flag name='...'>` set: broad feature matrix (storage, net, graphics, IOMMU, memory backends, confidential guest, migration/stats, NVMe, virtio-* extensions, etc.).
  - Dual accelerator views:
    - `<hostCPU type='kvm' ...>` with host-specific feature booleans/migratability.
    - `<hostCPU type='tcg' ...>` with emulated CPU feature set (often reduced/different).
  - Massive `<cpu type='kvm|tcg' name='...'>` model list with `usable='yes|no'` and `<blocker>` reasons.
  - `<machine type='kvm|tcg' ...>` matrix for i440fx/q35 versioned machine types, aliases (`pc`, `q35`), defaults, deprecations, max CPU limits.
  - `<hypervCapabilities supported='yes'>` block with named caps and parameter values (`spinlocks`, `vendor_id`, direct tlbflush/stimer flags).

- **Dependencies**
  - Depends on QEMU capability XML schema/format as consumed by libvirt test code.
  - Tied to specific QEMU build + host CPU context (not generic hardware-neutral data).

- **Integration role**
  - Serves as an input fixture for tests around:
    - capability flag detection,
    - CPU model usability/blocker handling,
    - machine type discovery/default selection,
    - Hyper-V feature exposure,
    - KVM vs TCG behavior separation.
  - Helps prevent regressions when libvirt updates its QEMU capability parser and feature gating logic.

- **Risks / maintenance concerns**
  - High churn risk when QEMU adds/renames flags/models or changes defaults.
  - Host-derived values (e.g., AMD model string, specific feature booleans) can make fixture updates noisy.
  - Duplicate-looking KVM/TCG sections are easy to edit inconsistently.
  - Deprecated machine entries may be removed upstream, breaking strict expectation tests.

- **Study notes**
  - Focus first on structure: `flags` -> `hostCPU` -> `cpu models` -> `machine types` -> `hypervCapabilities`.
  - For debugging test diffs, prioritize:
    - changed `<flag>` names,
    - `usable` flips with new `<blocker>` entries,
    - machine `default`/alias changes,
    - KVM/TCG mismatches.
  - `migratable='no'` markers (e.g., selected CPU properties) are important for migration-related policy logic.

