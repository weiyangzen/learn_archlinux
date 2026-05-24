# Research: sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.xml

Source group: `group-029766-5c24952fcc4b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_s390x.xml`

- **Purpose:** Static libvirt test fixture capturing `qemu-system-s390x` capabilities for QEMU `v8.2.0` (`version=8002000`) on `s390x`, used to validate capability parsing and feature-gating logic.
- **Core structure:** Root `<qemuCaps>` contains global feature flags, version/package metadata, CPU model catalogs (for both `kvm` and `tcg`), and machine-type catalogs (also split by `kvm`/`tcg`).
- **Important configuration/symbols:**  
  - `arch=s390x`, emulator path `/usr/bin/qemu-system-s390x`.  
  - Large `<flag name='...'>` set enables device/migration/security/display/storage/network features (examples: `s390-pv-guest`, `confidential-guest-support`, `vfio-ap`, `vfio-ccw`, `virtio-ccw`, `zpci`, `query-*`, `migration.*`, `vhost-user-*`, `nvme*`).  
  - `hostCPU` entries for `kvm` and `tcg` both use model `gen15a-base` but expose different property availability.  
  - Many `<cpu ... usable='yes|no'>` entries include `<blocker>` lists describing why a model is unavailable in that mode/host context.  
  - Machine matrix includes versioned `s390-ccw-virtio-*` targets (2.4 through 8.2) plus `x-remote`; default machine is `s390-ccw-virtio-8.2`.
- **Dependencies:** Depends on libvirt’s qemu capability XML schema and test loaders in `libvirt/tests`; semantically tied to QEMU’s reported s390x capabilities and model naming conventions.
- **Integration role:** Acts as a regression baseline so libvirt can deterministically map QEMU-reported capabilities to domain XML validation, CPU model selection rules, migration compatibility checks, and machine-type defaults for s390x.
- **Risks:**  
  - Very large, repetitive blocker matrices are maintenance-heavy and easy to desynchronize from real QEMU behavior.  
  - Capability drift across QEMU releases can make this fixture stale quickly.  
  - Dense blocker lists reduce reviewability; subtle errors (missing/extra blocker) can hide in noise and cause false test outcomes.
- **Study notes:**  
  - Compare `kvm` vs `tcg` sections first; `kvm` has broader usable model coverage, while `tcg` has extensive crypto/feature blockers.  
  - Track s390-specific pivots: `s390-pv-guest`, `zpci`, `virtio-ccw`, and secure/confidential guest flags.  
  - Machine defaults differ by accelerator (`host-s390x-cpu` for `kvm`, `qemu-s390x-cpu` for `tcg`), which is important for default-domain behavior tests.

