# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.xml

Source group: `group-029767-9cf9351efd7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.xml`

- **Purpose**
  - Golden test fixture capturing libvirt’s parsed QEMU capability surface for `qemu-system-x86_64` (QEMU `v8.2.0`) with both `kvm` and `tcg` views.
  - Used to validate capability probing/parsing stability across flags, CPU models, and machine types.

- **Important symbols/config**
  - Core metadata: `<version>8002000</version>`, `<package>v8.2.0</package>`, `<arch>x86_64</arch>`.
  - Large `<flag name='...'>` set covering devices, migration/block features, IOMMU/virtio/vhost, display backends, encryption, dirty-rate/query APIs, etc.
  - Dual CPU capability trees:
    - `<hostCPU type='kvm' ...>`: host-like features (AMD Ryzen 9 3900X signature present), many KVM PV features enabled.
    - `<hostCPU type='tcg' ...>`: emulated feature matrix with many blockers.
  - Extensive `<cpu ... usable='yes|no'>` model catalog with explicit `<blocker>` reasons.
  - Broad machine matrix (`pc-i440fx-*`, `pc-q35-*`, `microvm`, `isapc`, aliases `pc`/`q35`) with max CPU limits and defaults.
  - `<hypervCapabilities supported='yes'>` block with detailed Hyper-V feature bits and tunables.

- **Dependencies**
  - Depends on libvirt qemu capability parser semantics and QEMU’s QMP/introspection output schema.
  - Encodes host-sensitive data (CPU feature set/microcode/vendor/model string), not purely architecture-generic.

- **Integration role**
  - Regression anchor for tests that map capability flags to domain XML validation, CPU compatibility checks, machine selection, and feature gating logic.
  - Especially important for KVM-vs-TCG divergence handling and CPU model usability/blocker reasoning.

- **Risks**
  - High churn surface: QEMU flags/CPU models evolve frequently; fixture can become stale and fail tests after upstream updates.
  - Host-specific capture (Ryzen/microcode) may obscure portability assumptions in tests if treated as universal x86_64 behavior.
  - Duplicate blocker entries in some models (e.g., repeated `mpx`, repeated `avx512f`) can hide parser edge-case bugs if tests don’t normalize.

- **Study notes**
  - Focus review on: `flag` deltas, `usable='no'` blocker semantics, KVM vs TCG feature mismatches, and machine default/alias behavior.
  - Hyper-V block is a compact area to verify feature-to-XML translation logic.

---

### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_sparc.xml`

- **Purpose**
  - Golden fixture for `qemu-system-sparc` capabilities on QEMU `9.0.0` (`qemu-9.0.0-1.fc40`), primarily TCG-only SPARC environment.

- **Important symbols/config**
  - Metadata: `<version>9000000</version>`, `<arch>sparc</arch>`, `<microcodeVersion>0</microcodeVersion>`.
  - Capability flags are much smaller/sparser than x86_64; mostly generic infrastructure (display, block/migration/query/stat APIs, memory backend controls, dirty-rate, encryption flags, async teardown, networking modes).
  - No `kvm` flag and no hostCPU/cpu model matrices; only SPARC machine definitions.
  - SPARC machine list (`SS-*`, `LX`, `SPARCClassic`, `SPARCbook`, `Voyager`, `leon3_generic`) with architecture-specific default CPUs and RAM IDs, all `type='tcg'`, `acpi='no'`.

- **Dependencies**
  - Depends on QEMU SPARC target exposing these capability bits and machine names.
  - Consumed by same libvirt qemu capability parsing tests but through a non-x86, non-KVM path.

- **Integration role**
  - Ensures libvirt handles minimal/legacy architecture capability sets without x86 assumptions (no KVM/ACPI/Hyper-V/CPU compatibility matrix blocks).
  - Validates machine enumeration and default CPU/RAM mapping for SPARC targets.

- **Risks**
  - Generic flags like `confidential-guest-support`/`sev-*` appearing on SPARC may be misinterpreted by higher layers if arch checks are weak.
  - Absence of CPU model usability tables reduces coverage for blocker logic on this arch path.
  - Machine-name expectations are brittle to upstream QEMU renames/removals.

- **Study notes**
  - Compare with x86 fixtures to identify parser paths that must be conditional on architecture/type (`tcg` only, no ACPI, no Hyper-V section).
  - Good fixture for negative testing of x86-only feature assumptions.

