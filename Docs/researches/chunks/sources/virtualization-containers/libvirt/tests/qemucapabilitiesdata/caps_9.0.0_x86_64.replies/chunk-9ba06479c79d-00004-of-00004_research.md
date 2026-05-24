### `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_9.0.0_x86_64.replies` (chunk `00004/00004`)

- **Purpose**
  - Final segment of a QMP reply fixture used by libvirt capability tests for QEMU `9.0.0` on `x86_64`.
  - Captures expected outputs for CPU model discovery/expansion and machine-type enumeration.

- **Important symbols / configuration in this chunk**
  - CPU model entries include:
    - `name`, `typename`, `unavailable-features`, `migration-safe`, `deprecated`
    - Optional `alias-of` indirections (for example `EPYC` -> `EPYC-v1`, `Cascadelake-Server` aliases, `Broadwell-*` aliases).
  - `query-cpu-model-expansion` calls:
    - `id: libvirt-3`: static expansion of model `{name: "max"}`
    - `id: libvirt-4`: static expansion of `{name: "max", props: {migratable: false}}`
    - Returned `props` are effectively identical here, indicating no migratable-driven delta in this fixture.
  - Expanded CPU properties show a large boolean feature map plus identifiers like:
    - `vendor: "AuthenticAMD"`
    - `model-id: "QEMU TCG CPU version 2.5+"`
  - `query-machines` (`id: libvirt-5`) returns many machine types with:
    - `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`
    - aliases/defaults (`pc-q35-9.0` alias `q35`, `pc-i440fx-9.0` alias `pc`, and `is-default: true` on `pc-i440fx-9.0`).

- **Dependencies**
  - Depends on QEMU QMP schema/behavior for:
    - CPU model definitions and aliasing
    - CPU model expansion semantics
    - machine-type listing semantics
  - Consumed by libvirt test code that parses `.replies` fixtures and validates capability probing logic.

- **Integration role**
  - Provides stable expected capability data for regression tests around:
    - CPU model compatibility/migration-safe handling
    - feature masking (`unavailable-features`)
    - machine-type selection defaults and compatibility matrix across `q35`/`i440fx` versions.

- **Risks / fragility**
  - Highly version-sensitive: QEMU updates can reorder or alter feature sets, aliases, defaults, and `cpu-max` values.
  - Duplicate-looking expansions (`migratable: false` vs default) may hide future behavior changes; tests may fail noisily if QEMU starts differentiating.
  - Large boolean property maps are prone to brittle diff churn and hard-to-review regressions.

- **Study notes**
  - Treat this as golden test data, not hand-authored logic.
  - When failures occur, compare by semantic groups:
    - CPU aliases/version bumps
    - security mitigation flags (`ibpb`, `ibrs`, `stibp`, `ssbd`, etc.)
    - machine defaults (`is-default`, alias `pc`/`q35`, `cpu-max` changes).
  - For debugging, `libvirt-*` IDs in this file map each request to its expected response pair.
