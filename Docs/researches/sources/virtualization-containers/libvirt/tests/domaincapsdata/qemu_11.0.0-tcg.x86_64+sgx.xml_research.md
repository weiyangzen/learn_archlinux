# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-tcg.x86_64+sgx.xml

Source group: `group-029709-3cf00186e0a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-q35.x86_64+sgx.xml`

- **Purpose**: Golden test fixture for libvirt domain capabilities on QEMU 11.0.0, `kvm` accel, `pc-q35-11.0`, with SGX explicitly enabled.
- **Important symbols/config**:
  - Top-level identity: `<domain>kvm</domain>`, `<machine>pc-q35-11.0</machine>`, `<arch>x86_64</arch>`, `<vcpu max='4096'/>`.
  - CPU modes: `host-passthrough`, `maximum`, `host-model` (`EPYC-Turin`), and very large `custom` model catalog with `usable=yes/no` plus per-model `<blockers>`.
  - `host-model` disables `pcid`, `rdseed`, `la57`; many `custom` blockers repeat these, signaling compatibility gating.
  - Firmware/OS capability matrix includes EFI/BIOS, secure boot toggles, pflash/rom loaders, varstore supported.
  - Device enums cover disk buses/models, graphics, video, hostdev/vfio/iommufd, RNG, TPM, virtiofs, passt backend, consoles/channels/crypto.
  - Feature flags include `tdx supported='yes'`, `sev='no'`, and rich `<sgx supported='yes'>` section with EPC section sizing.
- **Dependencies**: Consumed by libvirt test code that parses `domainCapabilities` XML and validates capability translation/formatting against expected outputs.
- **Integration role**: Baseline for KVM+q35 behavior when SGX is present; likely paired with non-SGX fixture to verify feature-delta handling.
- **Risks**:
  - Extremely large CPU model/blocker list is brittle across QEMU CPU database updates.
  - Fake firmware paths are intentional test stubs; real-path assumptions in tests would break portability.
  - SGX details (section sizes/nodes) can become stale if capability schema or probing behavior changes.
- **Study notes**:
  - Focus on semantic deltas, not full list contents: `supported`, `usable`, and blocker-feature names drive most assertions.
  - This file is best read as a capability snapshot contract, not runtime config guidance.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-q35.x86_64.xml`

- **Purpose**: Companion golden fixture for the same QEMU/KVM/q35 environment but **without SGX support**.
- **Important symbols/config**:
  - Same structural profile as SGX variant: `kvm`, `pc-q35-11.0`, `vcpu max=4096`, identical device and CPU-mode scaffolding.
  - Key feature delta: `<sgx supported='no'/>` (no EPC sub-structure).
  - `tdx supported='yes'` still present, so SGX and TDX are independently represented.
  - CPU `host-model` and large `custom` model/blocker matrix mirrors SGX fixture, preserving all non-SGX dimensions.
- **Dependencies**: Same domaincaps parser/formatter tests; often used for A/B comparisons with `+sgx` variant.
- **Integration role**: Negative-control fixture proving libvirt handles SGX absence cleanly without perturbing unrelated capabilities.
- **Risks**:
  - If SGX capability generation changes, this and `+sgx` fixture can drift inconsistently.
  - High duplication with SGX file increases maintenance error risk during fixture refreshes.
- **Study notes**:
  - Useful diff target: compare only `<features>` subtree between this file and `...+sgx.xml` to isolate SGX-specific expectations quickly.

## `sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_11.0.0-tcg.x86_64+sgx.xml`

- **Purpose**: Golden fixture for QEMU 11.0.0 in **TCG emulation** mode (`<domain>qemu</domain>`) with SGX enabled, on `pc-i440fx-11.0`.
- **Important symbols/config**:
  - Accel/machine shift: `domain=qemu` (not kvm), `machine=pc-i440fx-11.0`, `vcpu max='255'`.
  - CPU mode differences: `host-passthrough supported='no'`; `maximum` supported; `host-model` is more synthetic/emulation-oriented and has many required/disabled features.
  - Custom CPU model blockers are broader/more restrictive than KVM fixture (expected under TCG).
  - OS firmware capabilities are reduced versus KVM: secure boot only `no`, enrolled keys `no`, loader secure `no`, `varstore supported='no'`.
  - Device matrix mostly similar, but disk bus includes `ide` (consistent with i440fx profile).
  - Features: `tdx supported='no'`, `sev='no'`, `sgx supported='yes'` with EPC section metadata.
- **Dependencies**: Used by libvirt tests that branch on accelerator/domain type and machine type when rendering/validating domain capabilities.
- **Integration role**: Ensures libvirt correctly represents reduced/altered capabilities under software emulation while preserving schema correctness.
- **Risks**:
  - TCG CPU feature modeling changes frequently; blocker lists can churn heavily across QEMU versions.
  - Mixed signals (`launchSecurity sectype=tdx` while `tdx supported='no'`) can be easy to mis-handle in consumer logic if assumptions are simplistic.
- **Study notes**:
  - Compare against `q35` KVM fixtures to understand which capabilities are accelerator-dependent vs machine-type-dependent.
  - For parser robustness, prioritize tests around booleans and enum domain differences (`supported`, firmware feature enums, CPU mode support).

