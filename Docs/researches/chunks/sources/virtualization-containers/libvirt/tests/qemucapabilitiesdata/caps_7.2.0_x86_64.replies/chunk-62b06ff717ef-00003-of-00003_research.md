## CHUNK Notes: `sources/virtualization-containers/libvirt/tests/qemucapabilitiesdata/caps_7.2.0_x86_64.replies` (chunk `62b06ff717ef-00003-of-00003`)

### Purpose
This chunk captures late-stage QMP reply fixtures used by libvirt capability tests for QEMU `7.2.0` on `x86_64`. It records expected responses for machine discovery, CPU model catalogs/expansions, option surfaces, and platform security capability probes.

### Important symbols/configuration
- Large CPU property/feature map (`libvirt-41`) with many x86 flags (`vmx-*`, `svm`, `avx*`, `sgx*`, `hv-*`, `kvm-*`, mitigation flags like `spec-ctrl`, `mds-no`, `taa-no`).
- `query-machines` (`libvirt-42`, later again as `libvirt-5`):
  - Includes many `pc-i440fx-*` and `pc-q35-*` versions, plus `microvm`, `none`, `isapc`, `x-remote`.
  - `pc-i440fx-7.2` marked default with alias `pc`; `pc-q35-7.2` alias `q35`.
- `qom-list-properties`:
  - `none-machine` (`libvirt-43`) baseline machine properties.
  - `generic-pc-machine` (`libvirt-44`) adds PC-specific knobs (`smm`, `acpi`, `pit`, `pic`, `vmport`, `hpet`, `sata`, SMBIOS/firmware size controls, SGX EPC property).
- `query-cpu-definitions` (`libvirt-45`, later `libvirt-2`): extensive CPU model list with `alias-of`, `migration-safe`, `deprecated`, and `unavailable-features`.
- `query-command-line-options` (`libvirt-46`): option schemas for `machine`, `drive`, `chardev`, `spice`, `vnc`, `fsdev`, `virtfs`, etc.
- Security capability probes:
  - `query-sev-capabilities` fails: `/dev/sev` missing.
  - `query-sgx-capabilities` fails: SGX not enabled in KVM.
- CPU expansions:
  - Host expansions (`libvirt-49/50/51`) show real host signature (`vendor: AuthenticAMD`, Ryzen 9 3900X model-id).
  - Later `max` expansion (`libvirt-3/4`) reflects TCG-like synthetic CPU (`model-id: QEMU TCG CPU version 2.5+`).

### Dependencies
- QEMU QMP command/reply schema and x86 CPU model database.
- Host acceleration/security environment (KVM, `/dev/sev`, SGX enablement) materially changes returned capabilities.
- Libvirt test parser relies on `id`-keyed request/response pairing and stable JSON structure.

### Integration role
This fixture is a golden snapshot for libvirt’s qemu-capabilities detection logic. It validates:
- machine type support matrix,
- CPU model filtering and migration-safety metadata,
- feature normalization/mapping,
- handling of expected error replies for unavailable hardware security features,
- behavior differences across execution contexts (host/KVM-like vs TCG-like sections).

### Risks
- Highly version-sensitive: minor QEMU updates can reorder/add/remove models/features and break fixture-based tests.
- Mixed feature naming styles (`sse4.1`, `sse4_1`, `sse4-1`, `lahf-lm` vs `lahf_lm`) can cause normalization bugs.
- Duplicate/near-duplicate unavailable-feature entries in some models can trip strict dedupe/compare logic.
- Expected error text (`/dev/sev`, SGX message) is environment/string-fragile.

### Study notes
- Treat this as raw capability truth, not a normalized API contract.
- When debugging test drift, first diff:
  1. `query-cpu-definitions` unavailable-features arrays,
  2. `query-machines` defaults/aliases,
  3. host vs max CPU expansion deltas,
  4. security probe error payloads.
- The ID sequence restart (`libvirt-49..51` then `libvirt-1..5`) suggests multiple capture phases in one fixture; consumers must not assume globally monotonic IDs.
