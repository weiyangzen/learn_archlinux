# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.xml

Source group: `group-029770-9d09b4571591`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.xml`

- **Purpose:** Static QEMU capability snapshot fixture for libvirt tests (x86_64, QEMU 9.1.0), used to validate capability probing/parsing and feature-to-XML behavior.
- **Core structure:** `<flag>` feature matrix, `version=9001000`, `package=v9.1.0`, `arch=x86_64`, CPU model inventories for both `kvm` and `tcg`, machine-type inventories, and `hypervCapabilities`.
- **Important symbols/configuration:**
  - `hostCPU type='kvm' model='base' migratability='yes'` with very large per-feature property map (security bits, AVX family, virtualization bits, mitigations).
  - Parallel `hostCPU type='tcg'` section exposes emulator-only feature differences.
  - Huge `<cpu ... usable='yes|no'>` catalog with `<blocker>` reasons; this encodes compatibility gating logic.
  - Many machine aliases and deprecations (`pc-i440fx-*`, `pc-q35-*`, `alias='pc'`, `alias='q35'`, `deprecated='yes'`), plus max CPU limits.
  - Hyper-V capability block includes negotiated settings (`spinlocks`, `vendor_id`, `stimer_direct`, `tlbflush_*`).
- **Dependencies:** Tied to libvirt’s QEMU capability parser, CPU model compatibility logic, machine-type handling, and test assertions that compare expected capability names/availability.
- **Integration role:** Acts as a golden input for regression tests when QEMU capability naming, blocker semantics, machine deprecation handling, or accelerator-specific behavior changes.
- **Risks/fragility:**
  - Very high churn surface: QEMU version bumps can invalidate many flags, model usability states, and machine metadata at once.
  - Duplicate blocker entries appear in places (e.g., repeated `mpx`/`avx512f` blockers), so tests must not assume deduplicated lists unless parser enforces it.
  - Mixed `kvm` vs `tcg` expectations can cause false failures if test logic accidentally treats them uniformly.
  - Security/mitigation flags (`spec-ctrl`, `ibrs*`, `ssbd`, etc.) are especially volatile across host/QEMU builds.
- **Study notes:** Focus on how libvirt maps `flag` presence, `cpu usable` + `blocker` semantics, machine alias/default selection, and accelerator-specific CPU exposure (`kvm` vs `tcg`).

## FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.2.0_aarch64+hvf.xml`

- **Purpose:** Capability snapshot fixture for aarch64 QEMU 9.2.0 with `hvf` accelerator support, used to test ARM capability parsing and accelerator-aware behavior.
- **Core structure:** `<flag>` list, `version=9002002`, `arch=aarch64`, large CPU/machine inventories for both `hvf` and `tcg`, and GIC capability entries.
- **Important symbols/configuration:**
  - Explicit accelerator flag: `<flag name='hvf'/>`.
  - ARM-specific capability markers: `arm-max-cpu`, `machine.virt.iommu`, `machine.virt.ras`, `virtio-iommu.*`, `acpi-generic-initiator`.
  - Broad ARM CPU catalog (`cortex-*`, `neoverse-*`, `a64fx`, `host`, `max`) under both `hvf` and `tcg`.
  - Massive board inventory (many `virt-*` versions plus embedded/BMC boards), with deprecation markers and per-machine `acpi`/CPU/RAM defaults.
  - TCG host CPU block exposes SVE width flags (`sve128...sve2048`) and pointer-auth features.
  - GIC declarations (`version='2'` and `version='3'`, emulated only).
- **Dependencies:** Used by libvirt test paths that parse ARM CPU definitions, board/machine metadata, accelerator distinctions (`hvf` vs `tcg`), and ARM interrupt-controller capabilities.
- **Integration role:** Regression baseline for ARM virtualization feature negotiation and machine selection behavior, especially on Apple/Hypervisor.framework-style acceleration paths.
- **Risks/fragility:**
  - `package` is empty here; tests must not assume package string is always populated.
  - ARM machine list is very long and versioned; deprecation/default changes can break strict fixture comparisons frequently.
  - `hvf` and `tcg` expose overlapping but not identical semantics; cross-accelerator assumptions are a common failure source.
  - SVE/GIC-related fields can shift with QEMU upgrades, impacting capability-dependent XML generation.
- **Study notes:** Validate parser behavior around accelerator-scoped CPU/machine sets, ARM board defaults, SVE feature exposure, and `virt-*` evolution across versions.

