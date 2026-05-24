# Research: sources/virtualization-containers/libvirt/tests/domaincapsdata/qemu_7.2.0-tcg.x86_64+hvf.xml

Source group: `group-029711-06803a81e0c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `qemu_7.2.0-hvf.x86_64+hvf.xml`
- **Purpose**: Test fixture for libvirt domain capabilities on `x86_64` using QEMU 7.2 with `domain=hvf` (Apple Hypervisor backend), `pc-i440fx-7.2`.
- **Important symbols/config**:
  - `vcpu max='255'`, `iothreads supported='yes'`.
  - Firmware allows `bios`/`efi`, but `secureBoot` and `enrolledKeys` are only `no`.
  - CPU: `host-passthrough` and `maximum` supported; `host-model` is `EPYC-Rome`; large `custom` CPU catalog with many `blockers`.
  - Devices include broad disk/graphics/video/hostdev/rng/fs/tpm/channel/crypto/interface/panic/console enums.
  - Security/advanced features disabled: `tdx`, `sev`, `sgx`, `launchSecurity` all `no`.
- **Dependencies**: QEMU capability probing output shape, CPU model catalog naming, libvirt domaincaps parser/formatter tests.
- **Integration role**: Validates hvf-specific capability surface and ensures libvirt correctly gates firmware security and CPU model usability under hvf.
- **Risks**: Large static CPU blocker matrix is brittle; upstream QEMU CPU model drift can break expected fixtures.
- **Study notes**: Compare against KVM fixtures to isolate hvf differences (notably secure boot and migratability/security feature support).

### `qemu_7.2.0-q35.x86_64.xml`
- **Purpose**: KVM `x86_64` domaincaps fixture for `pc-q35-7.2` machine type.
- **Important symbols/config**:
  - `domain=kvm`, `vcpu max='288'` (higher than i440fx fixture).
  - Firmware security richer than i440fx/hvf: `secureBoot` and `enrolledKeys` include `yes`/`no`; loader `secure` includes `yes`.
  - CPU section largely same EPYC-Rome host model + extensive custom model blockers.
  - Disk bus list omits `ide` (q35 behavior), keeps `fdc/scsi/virtio/usb/sata/nvme`.
- **Dependencies**: Q35 machine capabilities from QEMU, libvirt machine-type-aware capability handling.
- **Integration role**: Regression anchor for q35-specific differences (firmware security + bus topology) versus i440fx fixtures.
- **Risks**: Easy to accidentally normalize away machine-type deltas in parser/UI logic.
- **Study notes**: Key diff set vs `qemu_7.2.0.x86_64.xml`: firmware security flags, `vcpu max`, disk bus availability.

### `qemu_7.2.0-tcg.x86_64+hvf.xml`
- **Purpose**: TCG (`domain=qemu`) x86_64 fixture when hvf-related environment is present, on `pc-i440fx-7.2`.
- **Important symbols/config**:
  - `host-passthrough supported='no'`; `maximum` supported.
  - `host-model` is `EPYC` (not `EPYC-Rome`) with many required + explicitly disabled features.
  - Custom CPU list has many `usable='no'` entries with long blocker lists (more restrictive than KVM fixtures).
  - Firmware security remains `secureBoot=no`, `enrolledKeys=no`.
- **Dependencies**: TCG emulation capability profile in QEMU, libvirt CPU compatibility filtering logic.
- **Integration role**: Ensures libvirt correctly handles emulation-mode CPU exposure and disabled passthrough semantics.
- **Risks**: Misinterpreting `policy='disable'` vs missing feature support can cause wrong guest CPU definitions.
- **Study notes**: Use as the “software emulation baseline” against KVM/HVF acceleration fixtures.

### `qemu_7.2.0-tcg.x86_64.xml`
- **Purpose**: Baseline TCG x86_64 domaincaps fixture (same machine family and domain type as previous without `+hvf` suffix).
- **Important symbols/config**:
  - Same high-level profile: `domain=qemu`, no host-passthrough, `maximum` yes, `host-model=EPYC`, restrictive custom CPU compatibility.
  - Same firmware/device/features shape as the `+hvf` TCG fixture in provided content.
- **Dependencies**: Same as TCG+HVF fixture; consumed by tests asserting stable TCG capability parsing.
- **Integration role**: Control fixture for pure TCG behavior; useful for checking whether hvf-adjacent environment alters reported TCG caps.
- **Risks**: Near-duplicate fixtures can diverge accidentally and create noisy test failures or false assumptions.
- **Study notes**: Diff this file with `tcg.x86_64+hvf` in repo history to verify if any intentional deltas exist.

### `qemu_7.2.0.ppc.xml`
- **Purpose**: KVM PowerPC (`arch=ppc`) domaincaps fixture for `qemu-system-ppc` on `g3beige`.
- **Important symbols/config**:
  - No `vcpu max` field here; CPU modes are minimal: only `host-passthrough` supported (`migratable=off`), `maximum/host-model/custom` unsupported.
  - Firmware enums mostly empty; loader supports `rom/pflash` but secure only `no`.
  - `tpm supported='no'`, `vmcoreinfo/genid/ps2` are `no`, panic model only `pvpanic`.
- **Dependencies**: PPC target support in QEMU/libvirt and architecture-specific capability branching.
- **Integration role**: Ensures non-x86 paths remain correct and not overfit to x86 assumptions.
- **Risks**: x86-centric refactors may break PPC handling (missing optional fields, reduced CPU mode support).
- **Study notes**: Good negative-case fixture for “feature absent/unsupported” behavior.

### `qemu_7.2.0.x86_64.xml`
- **Purpose**: Baseline KVM x86_64 i440fx fixture (`pc-i440fx-7.2`) for libvirt domaincaps tests.
- **Important symbols/config**:
  - `vcpu max='255'`, host passthrough/maximum enabled, host-model `EPYC-Rome`.
  - Firmware supports bios/efi but secure boot related values are `no`.
  - Very large custom CPU model catalog with blockers (Intel/AMD/Hygon legacy-to-modern models).
  - Full device capability matrix including TPM 2.0 backends and `interface backendType` with `passt`.
- **Dependencies**: Core QEMU x86 KVM capability report and libvirt CPU/device capability mapping.
- **Integration role**: Primary x86 KVM reference fixture; many tests likely compare generated/parsed domaincaps against this.
- **Risks**: Fixture size and repetition increase maintenance overhead; subtle CPU model blocker updates can cause broad failures.
- **Study notes**: Treat this as canonical i440fx/KVM snapshot; compare with q35/hvf/tcg fixtures to understand where logic should branch.

