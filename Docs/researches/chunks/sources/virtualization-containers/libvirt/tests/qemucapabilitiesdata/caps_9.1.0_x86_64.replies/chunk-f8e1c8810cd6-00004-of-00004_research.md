## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.1.0_x86_64.replies` (bytes 786432-860043)

### Purpose
This chunk is test fixture data capturing QMP capability replies for x86_64 in libvirt’s `qemucapabilities` tests.  
It records CPU model catalogs, CPU model expansion output, and machine-type inventory for a QEMU 9.1 environment.

### Important symbols / configuration in this chunk
- CPU model entries (array objects) use:
  - `name`, `typename`
  - `unavailable-features` (feature gating)
  - `alias-of` (compatibility aliases like `Haswell -> Haswell-v1`)
  - `static`, `migration-safe`, `deprecated`
- Visible model families include Intel (`SandyBridge`, `Icelake-Server`, `GraniteRapids`, etc.), AMD (`EPYC-*`, `Dhyana`, `Opteron_*`), and legacy (`486`, `Conroe`).
- `query-cpu-model-expansion` for `model: max` (`type: static`) returns `model.name: base` with a very large `props` map.
  - Notable observed state: many advanced/security/virtualization bits are `false`.
  - `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`.
- Second expansion call adds `props: { "migratable": false }`; returned `props` appear effectively the same in this chunk.
- `query-machines` return includes many `pc-i440fx-*` and `pc-q35-*` versions plus `microvm`, `none`, `isapc`, `x-remote`.
  - Keys: `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Visible defaults/aliases: `pc-i440fx-9.1` has `is-default: true`, alias `pc`; `pc-q35-9.1` alias `q35`.

### Dependencies
- Depends on QEMU QMP command schema and response semantics (`query-cpu-model-expansion`, `query-machines`, and prior CPU-definition query content visible as returned objects).
- Consumed by libvirt test code that parses these JSON replies to validate capability detection behavior.

### Integration role
- Acts as a golden snapshot for regression tests of:
  - CPU model alias/version handling.
  - Feature availability masking (`unavailable-features`).
  - Migration-safety/deprecation metadata interpretation.
  - Machine-type selection logic (default machine, deprecated versions, CPU limits).

### Risks
- Fixture staleness: QEMU capability output changes frequently; outdated snapshots can produce brittle failures.
- Large sparse `props` maps are hard to review manually; subtle key changes can be missed.
- Potential confusion between host-independent TCG-like CPU expansion (`model-id` shown) and real KVM host capabilities.
- Duplicate/near-duplicate blocks (`migratable: false` expansion) increase maintenance overhead and diff noise.

### Study notes
- Track naming patterns: `-vN`, `-IBRS`, `-noTSX`, `alias-of` are central to compatibility policy.
- When debugging failures, compare:
  - `unavailable-features` deltas across versions of the same family.
  - machine `deprecated` flips and `is-default` changes.
  - expansion output consistency between `max` and `max + migratable=false`.

