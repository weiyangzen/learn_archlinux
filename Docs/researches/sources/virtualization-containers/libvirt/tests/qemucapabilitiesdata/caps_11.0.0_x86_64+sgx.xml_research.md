# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.xml

Source group: `group-029759-ec0468f6a49a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64+sgx.xml`

- **Purpose**
  - Static test fixture capturing libvirt’s parsed QEMU capability surface for **QEMU v11.0.0** on **x86_64** with SGX-related capability data present.
  - Used to regression-test capability probing, CPU model usability decisions, machine-type enumeration, and feature gating logic.

- **Important symbols/configuration**
  - Root metadata: `<version>11000000</version>`, `<package>v11.0.0</package>`, `<arch>x86_64</arch>`, emulator path.
  - Large `<flag name='...'>` set defines device/feature booleans (IOMMU, SEV/TDX, vhost-user, block/migration/QMP features, SGX EPC, etc.).
  - Dual accelerator views: separate `hostCPU`/`cpu`/`machine` blocks for `type='kvm'` and `type='tcg'`.
  - CPU model compatibility is explicit via `usable='yes|no'` plus `<blocker>` lists (critical for model selection/fallback behavior).
  - SGX block: `<sgx supported='yes'>` with section sizing/topology (2 NUMA sections, 256 MiB each).
  - Hyper-V capability block enumerates supported enlightenments and tunables (`spinlocks`, `stimer_direct`, `tlbflush_*`, vendor ID).

- **Dependencies**
  - Consumed by libvirt test code that deserializes qemuCaps XML fixtures and compares expected capability semantics.
  - Implicitly depends on stable naming of QEMU flags/properties/machine types and libvirt’s mapping tables.

- **Integration role**
  - Acts as a golden snapshot for “what libvirt should believe” about a specific QEMU build.
  - Drives behavior in domain XML validation, CPU mode selection (`host`, `max`, named models), machine-type compatibility, and feature exposure APIs.

- **Risks / gotchas**
  - Extremely high churn surface: new/renamed QEMU flags or CPU properties can break tests even if runtime behavior is acceptable.
  - Easy to misread: `sgx supported='yes'` coexists with some CPU property states like `sgx=false` in hostCPU property lists; tests must distinguish platform capability vs specific model bits.
  - `usable='no'` model blockers are numerous; accidental fixture drift can mask real regressions in CPU compatibility logic.
  - Duplicated KVM/TCG matrices increase maintenance burden and inconsistency risk.

- **Study notes**
  - Read in layers: metadata → flags → KVM CPU matrix → TCG CPU matrix → machines → SGX/Hyper-V tail blocks.
  - For debugging failures, focus first on changed `<flag>` names and `cpu` blocker deltas; those usually cause most regressions.
  - Treat this file as a compatibility contract snapshot, not authoritative documentation of real hardware behavior.

