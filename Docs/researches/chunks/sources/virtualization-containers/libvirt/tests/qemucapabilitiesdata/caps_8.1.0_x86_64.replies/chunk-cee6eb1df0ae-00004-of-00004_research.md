## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.1.0_x86_64.replies` (chunk `00004/00004`)

### Purpose
This chunk captures late-stage QMP reply fixture data used by libvirt capability tests for QEMU 8.1.0 on x86_64. It records:
- CPU model listings/aliases (tail end, e.g., Broadwell variants, `486`).
- Two `query-cpu-model-expansion` replies for `max` (with and without `migratable: false`).
- A large `query-machines` reply enumerating supported machine types and metadata.

### Important symbols/configuration
- CPU model entries:
  - `name`, `typename`, `unavailable-features`, `alias-of`, `static`, `migration-safe`, `deprecated`.
  - Alias chains are explicit (e.g., `Broadwell` -> `Broadwell-v1`, `Broadwell-IBRS` -> `Broadwell-v3`).
- CPU expansion request/response:
  - Request keys: `execute`, `arguments.type=static`, `model.name=max`, optional `model.props.migratable=false`.
  - Response keys: `return.model.name=base`, very large `props` map of boolean CPU feature flags plus fields like `vendor`, `model-id`, `min-level`, `min-xlevel`.
- Machine inventory:
  - Per-machine keys: `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Notable entries: `pc-i440fx-8.1` (`is-default`, alias `pc`), `pc-q35-8.1` (alias `q35`, `cpu-max: 1024`), plus `microvm`, `none`, `x-remote`, `isapc`.

### Dependencies
- Depends on QEMU QMP command/reply schema (`query-cpu-model-expansion`, `query-machines`).
- Consumed by libvirt test logic that parses machine/cpu capabilities and compares against expected fixture JSON.
- Semantics depend on x86 CPU model taxonomy and QEMU machine-version naming.

### Integration role
- Acts as a golden snapshot for regression testing libvirt capability detection/parsing against a specific QEMU version/arch profile.
- Validates handling of:
  - CPU model aliases and unavailable feature sets.
  - Expanded `max` CPU feature map normalization.
  - Machine list parsing, defaults, aliases, deprecation flags, and topology limits (`cpu-max`).

### Risks
- High churn risk: upstream QEMU capability/feature/machine metadata changes can make fixture diffs noisy and break strict comparisons.
- Alias/deprecation drift can cause subtle test failures if libvirt logic assumes stable mapping.
- Large flat `props` map is easy to misread; parser bugs may hide in uncommon flags.
- `migratable: false` expansion appears identical here; tests must avoid assuming this always produces differences.

### Study notes
- Track feature families rather than individual bits first: virtualization (`vmx*`, `svm`), mitigations (`spec-ctrl`, `ibpb`, `ssbd`), SIMD (`avx*`, `avx512*`), platform (`pcid`, `x2apic`, `tsc-deadline`).
- For machine-type behavior, focus on:
  - default selection (`pc-i440fx-8.1`),
  - alias behavior (`pc`, `q35`),
  - max CPU variance (`q35-8.1` vs earlier q35/i440fx),
  - deprecated legacy versions (`1.4`/`1.5`/`1.6`/`1.7`).
