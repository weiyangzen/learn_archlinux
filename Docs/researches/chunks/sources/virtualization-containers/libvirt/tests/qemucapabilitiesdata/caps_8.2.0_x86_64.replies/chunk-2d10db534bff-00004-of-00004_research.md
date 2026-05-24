## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_8.2.0_x86_64.replies` (chunk 4/4)

### Purpose
This tail chunk is a captured QMP conversation fixture for libvirt capability probing on QEMU 8.2 (x86_64). It records expected replies that libvirt tests use to validate CPU/model and machine-type capability parsing.

### Important symbols/configuration
- CPU definition records (continuation of `libvirt-2` reply):
  - Per-model fields: `name`, `typename`, `unavailable-features`, `alias-of`, `migration-safe`, `deprecated`, `static`.
  - Includes many versioned/aliased families (`EPYC-*`, `Dhyana*`, `Denverton*`, `Cooperlake*`, `Cascadelake-Server*`, `Broadwell*`, `486*`).
  - Pattern: unversioned names alias to `-v1` (or another explicit version); newer versions often add `xsaves`/mitigation-related feature differences.
- `query-cpu-model-expansion` (`libvirt-3` and `libvirt-4`):
  - Input model: `"max"`; second call adds `"migratable": false`.
  - Returned expanded `"base"` model has a large `props` map of CPU flags/booleans and metadata (e.g., `vendor: "AuthenticAMD"`, `model-id: "QEMU TCG CPU version 2.5+"`).
  - In this snapshot, outputs for migratable default vs `migratable=false` appear effectively identical.
- `query-machines` (`libvirt-5`):
  - Machine entries expose `name`, `hotpluggable-cpus`, `numa-mem-supported`, `default-cpu-type`, `acpi`, `cpu-max`, `deprecated`, `default-ram-id`, optional `alias`, `is-default`.
  - Default aliasing here: `pc-i440fx-8.2` is default (`alias: "pc"`), and `pc-q35-8.2` has `alias: "q35"`.
  - `cpu-max` varies significantly by machine family/version (`255`, `288`, `1024`).

### Dependencies
- Depends on QEMU QMP schema/behavior for:
  - CPU definition enumeration
  - CPU model expansion semantics
  - Machine-type inventory and defaults
- Consumed by libvirt test harness that replays/parses `.replies` fixtures.

### Integration role
- Serves as golden data for regression tests in libvirt’s QEMU capabilities pipeline.
- Anchors libvirt logic that maps QMP-reported CPU/machine capabilities into internal feature matrices and compatibility decisions.

### Risks
- Snapshot brittleness: ordering/content changes in QEMU replies can fail tests even when behavior is acceptable.
- Environment sensitivity: details like `vendor`/`model-id` and feature booleans (especially in TCG-like outputs) can drift across builds.
- Alias/default machine churn (`pc`/`q35`, deprecated flags, `cpu-max`) can cause broad downstream expectation updates.
- Near-duplicate expansion replies (`migratable` toggle) may mask intended semantic differences if future QEMU changes diverge.

### Study notes
- Cross-check earlier chunks for the beginning of `libvirt-2` and request ordering to reconstruct full probe flow.
- Compare with adjacent version fixtures (e.g., 8.1/8.3 when available) to isolate meaningful capability deltas vs noise.
- Focus review on fields libvirt likely keys on (`alias-of`, `deprecated`, `migration-safe`, machine `is-default`/`alias`, `cpu-max`).
