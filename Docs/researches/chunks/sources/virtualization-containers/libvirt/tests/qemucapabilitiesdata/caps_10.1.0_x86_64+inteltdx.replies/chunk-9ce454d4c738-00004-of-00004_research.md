## CHUNK Notes — `caps_10.1.0_x86_64+inteltdx.replies` (chunk 4/4)

### Purpose
This chunk is the tail of a QMP replies fixture used by libvirt capability-parsing tests. It captures expected outputs for:
- CPU model catalog entries (name/version/alias metadata with `unavailable-features`)
- `query-cpu-model-expansion` for `max` (`static` and `full`)
- `query-machines` platform inventory for x86 machine types

### Important Symbols / Configuration
- CPU model entries consistently include: `name`, `typename`, `unavailable-features`, optional `alias-of`, `migration-safe`, `deprecated`.
- Alias/version structure is heavily exercised (examples: `Skylake-*`, `Icelake-*`, `EPYC-*`, `SapphireRapids-*`, `GraniteRapids-*`, `ClearwaterForest-*`).
- Security and migration-relevant flags appear repeatedly in unavailable sets: `spec-ctrl`, `arch-capabilities`, `ssbd`, `ibpb`, `stibp`, `xsavec`, `xsaves`, etc.
- `query-cpu-model-expansion`:
  - `type: static, model: max` returns `name: base` with a large boolean/integer `props` map.
  - `type: static` with `props.migratable=false` returns effectively the same expanded `props` in this fixture.
  - `type: full` adds non-CPUID/object fields (`phys-bits`, `socket-id`, `core-id`, Hyper-V toggles, aliases like `sse4.1`/`sse4-1`/`sse4_1`, and defaults like `migratable: true`, `check: true`).
- `query-machines` enumerates i440fx/q35 generations with `deprecated`, `cpu-max`, `default-cpu-type`, and aliases (`pc` -> `pc-i440fx-10.1`, `q35` -> `pc-q35-10.1`).

### Dependencies
- Depends on stable QMP schema/field names and QEMU’s machine/CPU model naming conventions.
- Consumed by libvirt test harness that compares parsed capability data against this fixture.

### Integration Role
- Acts as a regression oracle for libvirt’s QEMU capability detection logic.
- Validates that libvirt correctly handles:
  - CPU model alias/version chains
  - feature-availability lists
  - expansion behavior for `max`
  - machine-type default/deprecation metadata

### Risks
- High churn risk: upstream QEMU frequently changes CPU model versions, feature flags, and machine deprecation states; fixture can become stale quickly.
- Large boolean maps are brittle to small key/value drift (especially with synonym keys).
- Potential confusion risk: filename suggests `inteltdx`, but expanded `max` reports `vendor: AuthenticAMD` and TCG-like model id; this may be intentional for this test context but is easy to misread.

### Study Notes
- Compare `static` vs `full` expansion output shape to understand what libvirt should persist vs ignore.
- Track alias patterns (`*-IBRS`, `*-noTSX`, bare model names aliasing `-v1`) since they directly affect migration compatibility logic.
- Machine defaults matter for domain creation fallback behavior (`pc`/`q35` alias resolution and `cpu-max` limits).
