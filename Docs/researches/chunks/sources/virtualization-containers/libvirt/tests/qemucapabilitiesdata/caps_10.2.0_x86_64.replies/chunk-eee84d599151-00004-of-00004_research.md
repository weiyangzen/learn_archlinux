## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64.replies` (chunk 4/4)

### Purpose
This tail chunk is a QMP reply fixture used by libvirt tests to validate capability probing/parsing for QEMU 10.2 on x86_64. It captures command/response pairs for CPU model expansion and machine-type enumeration.

### Important symbols/configuration
- QMP flow markers: `execute` / `return` with stable IDs (`libvirt-1`, `libvirt-2`, …).
- CPU discovery commands:
  - `query-cpu-definitions` (large model catalog with `alias-of`, `migration-safe`, `deprecated`, `unavailable-features`).
  - `query-cpu-model-expansion` with:
    - `type: "full"` for `host` and `max`
    - `type: "static"` for `max`
    - property variants (`migratable`, `hv-passthrough`).
- Machine discovery command:
  - `query-machines` with per-machine flags like `hotpluggable-cpus`, `cpu-max`, `deprecated`, `alias`, `default-cpu-type`, `numa-mem-supported`.
- Notable feature-map patterns:
  - Many synonymous keys appear simultaneously (`sse4.1`, `sse4-1`, `sse4_1`; similar for others).
  - Host model shows AMD identity (`vendor: AuthenticAMD`, Ryzen model-id), while `max` static/full expansion shows generic TCG-style model-id.

### Dependencies
- Depends on QEMU QMP command semantics and field names.
- Consumed by libvirt test code that parses capability JSON and compares expected properties/model lists.
- Indirectly tied to KVM/Hyper-V feature exposure conventions (`hv-*`, `kvm-*`, migratability flags).

### Integration role
- Acts as golden data for regression tests around:
  - CPU model catalog completeness and aliases.
  - Feature toggling effects of `hv-passthrough` and `migratable`.
  - Machine-type inventory/default aliases (`pc`, `q35`) and versioned compatibility matrix.

### Risks
- Very brittle fixture: upstream QEMU changes in feature defaults, model list ordering, or machine metadata can cause broad test churn.
- Duplicate/synonym feature keys increase parser complexity and mismatch risk.
- `host` expansion includes environment-shaped data (host CPU traits), so fixture drift across QEMU/KVM behavior changes is likely.
- Large `unavailable-features` sets for many named models are high-maintenance and easy to desync.

### Study notes
- Compare `libvirt-51` vs `libvirt-52`: enabling `hv-passthrough=true` materially flips many `hv-*` capabilities and related limits (`x-hv-max-vps`, `hv-spinlocks`, etc.).
- `static max` (`libvirt-3/4`) appears intentionally stable/minimal versus `full max` (`libvirt-5`) which exposes a broader runtime-shaped property set.
- `query-machines` output encodes both lifecycle status (`deprecated`) and scale limits (`cpu-max`), useful for compatibility logic tests.
