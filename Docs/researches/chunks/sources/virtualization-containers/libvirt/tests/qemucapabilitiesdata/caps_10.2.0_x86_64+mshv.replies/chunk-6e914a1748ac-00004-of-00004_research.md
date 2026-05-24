## `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_10.2.0_x86_64+mshv.replies` (chunk `00004/00004`)

### Purpose
This chunk is a recorded QMP reply fixture used by libvirt capability tests. It captures:
- Tail of CPU model inventory (`name`, `alias-of`, `unavailable-features`, `migration-safe`, `deprecated`)
- CPU model expansion for `max` (`type: static` and `type: full`)
- Machine-type inventory from `query-machines`

It is test data, not executable logic.

### Important symbols / configuration in this chunk
- CPU model metadata fields: `name`, `typename`, `alias-of`, `unavailable-features`, `migration-safe`, `deprecated`, `static`
- Expansion calls and IDs:
  - `libvirt-3`: `query-cpu-model-expansion` with `type: static`, model `max`
  - `libvirt-4`: same but with `props: { "migratable": false }`
  - `libvirt-5`: `type: full`, model `max`
  - `libvirt-6`: `query-machines`
- Notable expanded `max` properties:
  - `vendor: "AuthenticAMD"`
  - `model-id: "QEMU TCG CPU version 2.5+"`
  - `migratable: true` in full expansion
  - Large normalized feature map including both dash/underscore aliases (for example `sse4.1`, `sse4-1`, `sse4_1`)
- Machine catalog fields:
  - `name`, `alias`, `is-default`, `deprecated`
  - `default-cpu-type` (mostly `qemu64-x86_64-cpu`)
  - `cpu-max` (varies widely, e.g. 255/288/1024/4096)
  - `hotpluggable-cpus`, `numa-mem-supported`, `default-ram-id`

### Dependencies
- Depends on QEMU QMP command/reply shapes (`query-cpu-model-expansion`, `query-machines`)
- Consumed by libvirt test parsers for qemu capabilities (CPU model handling and machine-type discovery)

### Integration role
This fixture anchors regression tests for:
- CPU model alias/version resolution (`*-v1`, `*-v2`, `IBRS`, `noTSX`, etc.)
- Handling of unavailable CPU features across many Intel/AMD model families
- Expansion behavior differences between `static` and `full` model queries
- Machine-type selection logic (default machine, aliases `pc`/`q35`, deprecation filtering, CPU limits)

### Risks / fragility
- High churn risk: QEMU capability outputs evolve frequently; snapshot tests can fail on benign upstream changes.
- Normalization risk: mixed naming conventions (`foo-bar` vs `foo_bar` vs dotted forms) can cause parser mismatch.
- Semantic edge: `migratable=false` request in static expansion appears identical to default static reply here; tests must avoid over-assuming a delta.
- Partial-view caution: this is only chunk 4/4, so earlier commands/replies in the same file may define context not visible here.

### Study notes
- CPU model list follows a consistent pattern: canonical `-vN` entries plus human-facing aliases via `alias-of`.
- `unavailable-features` is central to compatibility filtering/migration safety decisions.
- `query-machines` data is critical for libvirt defaults: `pc-i440fx-10.2` is marked `is-default`, while `pc-q35-10.2` is available under alias `q35`.
- Full expansion includes many virtualization and Hyper-V-related toggles (`hv-*`, `kvm-*`, `vmx-*`, `svm`), useful for validating feature-surface parsing breadth.
