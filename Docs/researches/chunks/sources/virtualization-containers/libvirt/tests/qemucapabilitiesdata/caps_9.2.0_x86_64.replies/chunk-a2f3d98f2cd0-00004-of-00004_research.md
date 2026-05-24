## CHUNK Notes: `caps_9.2.0_x86_64.replies` (tail segment)

- **Purpose**
  - This chunk is a captured QMP-reply fixture for libvirt capability tests, covering late-file replies for CPU model catalogs, CPU model expansion, and machine-type enumeration on x86_64 (QEMU 9.2 data set).

- **Important symbols / configuration observed**
  - CPU model entries use keys like `name`, `typename`, `unavailable-features`, `alias-of`, `static`, `migration-safe`, `deprecated`.
  - Large family/version matrix is present (e.g., `Skylake-*`, `Icelake-*`, `SapphireRapids-*`, `GraniteRapids-*`, `EPYC-*`, `Broadwell/Haswell/...`), with alias normalization (`*-IBRS`, `*-noTSX`, base name aliases).
  - `query-cpu-model-expansion` appears twice (`id: libvirt-3`, `id: libvirt-4`) for `type=static`, model `max`, and once with `props.migratable=false`.
  - Expanded CPU `props` are very detailed and mostly boolean; notable fields include `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`, many virtualization flags (`vmx-*`) disabled, many advanced ISA/security bits disabled.
  - `query-machines` (`id: libvirt-5`) lists many `pc-q35-*` and `pc-i440fx-*` machine types with `deprecated`, `cpu-max`, `default-cpu-type`, `hotpluggable-cpus`, `numa-mem-supported`, aliases (`q35`, `pc`), and default machine marker on `pc-i440fx-9.2`.

- **Dependencies / assumptions**
  - Depends on QMP schema stability and exact reply shape from the tested QEMU build.
  - Encodes behavior tied to x86_64 plus emulator/backend context (the expanded `max` model here reflects a TCG-like baseline, not host passthrough/KVM host CPU).

- **Integration role in repo/tests**
  - Acts as a golden input for libvirt `qemucapabilities` parsing and regression tests:
    - CPU model availability/deprecation/alias mapping.
    - Feature filtering for migratable CPU definitions.
    - Machine-type support matrix and default/alias handling.

- **Risks**
  - **High fixture brittleness:** tiny upstream QEMU changes (feature flags, ordering, defaults, deprecation flips, machine list growth) can break strict comparisons.
  - **Context sensitivity:** results may differ across accel/backend/build options; reusing this fixture outside matching test assumptions can mislead.
  - **Ambiguity in duplicate expansion output:** `migratable=false` expansion appears identical in this chunk; tests must avoid assuming differences unless explicitly validated elsewhere.

- **Study notes**
  - Track how libvirt consumes `alias-of` and `deprecated` for CPU model selection.
  - Compare machine `cpu-max` jumps across versions (`q35` up to 4096 in newer entries vs older 288).
  - Focus on why `max` expansion reports many modern flags as `false` despite modern model names being listed: model catalog availability and expanded active feature set are distinct concepts in this fixture.
