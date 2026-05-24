## CHUNK: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_11.0.0_x86_64.replies` (partial tail)

### Purpose
This chunk is a recorded QMP reply transcript used by libvirt tests to validate QEMU 11.0.0 x86_64 capability detection. It captures CPU model definitions/expansions and machine-type inventory.

### Important symbols / configuration captured
- QMP command-response IDs like `libvirt-1`..`libvirt-52`.
- `query-cpu-model-expansion` for:
  - `host` (full), including variants with `migratable=false` and `hv-passthrough=true`.
  - `max` (static/full), with static expansion resolving to `name: "base"` and full showing a TCG-style synthetic CPU.
- `query-cpu-definitions`:
  - Very large model catalog (Intel/AMD generations, aliases, per-model `unavailable-features`, migration-safe flags).
  - `host` model marked with `unavailable-features: ["kvm"]`.
- `query-machines`:
  - pc/q35 and i440fx versioned machine types up to `11.0`.
  - aliases: `q35 -> pc-q35-11.0`, `pc -> pc-i440fx-11.0` (default).
  - `cpu-max` differences (e.g., q35 up to 4096 vs i440fx 255).

### Dependencies and protocol surface
- Depends on QEMU QMP schema and command behavior (`qmp_capabilities`, `query-cpu-definitions`, `query-cpu-model-expansion`, `query-machines`).
- Consumed by libvirt’s qemu capabilities test parser and expected-data comparison logic.
- Encodes host/KVM/Hyper-V feature exposure conventions (e.g., `hv-*`, `kvm-*`, AMD SVM vs Intel VMX flags).

### Integration role in libvirt
- Acts as a golden fixture for regression tests: confirms libvirt correctly parses and normalizes QEMU’s advertised CPU/machine capabilities for a QEMU 11.0.0 environment.
- Helps guard CPU baseline/migration logic and machine compatibility selection against parser regressions.

### Risks / fragility
- Highly version-sensitive: CPU models/features change often across QEMU releases.
- Host-flavor sensitivity: `host` expansion includes real CPU signature (`AMD Ryzen 9 9950X`) and many feature toggles; mismatches can break strict comparisons.
- Feature alias duplication (`sse4.1`, `sse4-1`, `sse4_1`, etc.) increases normalization complexity.
- Behavior flags (`migratable`, `hv-passthrough`) materially alter exposed bits; tests can fail if semantics shift.

### Study notes
- AMD host profile is visible (`vendor: AuthenticAMD`, `svm: true`, `vmx: false`), with many modern AVX/AVX512 flags plus mitigation bits (`ibpb`, `ibrs`, `stibp`, `amd-ssbd`, etc.).
- `hv-passthrough=true` expansion enables many `hv-*` capabilities and adjusts values like spinlock/max-vps related fields.
- `max` full expansion in this transcript looks TCG-oriented (`model-id: "QEMU TCG CPU version 2.5+"`), distinct from host passthrough behavior.
- Machine inventory confirms both legacy (`i440fx`) and modern (`q35`) tracks retained in QEMU 11.0 test data.
