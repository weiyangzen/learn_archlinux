# Research: sources/virtualization-containers/libvirt/tests/qemufirmwaredata/out/usr/share/qemu/firmware/60-edk2-ovmf-x64-inteltdx.json

Source group: `group-029781-bdc84d2d5841`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/qemufirmwaredata/out/usr/share/qemu/firmware/60-edk2-ovmf-x64-amdsev.json`

### Purpose
Test fixture describing a QEMU firmware profile for x86_64 UEFI guests using OVMF with AMD confidential-computing feature flags.

### Important Symbols / Configuration
- `interface-types`: `["uefi"]`  
- `mapping.device`: `"flash"`  
- `mapping.mode`: `"stateless"`  
- `mapping.executable.filename`: `"/usr/share/edk2/ovmf/OVMF.amdsev.fd"`  
- `mapping.executable.format`: `"raw"`  
- `targets.architecture`: `"x86_64"`  
- `targets.machines`: `["pc-q35-*"]`  
- `features`: `amd-sev`, `amd-sev-es`, `amd-sev-snp`, `verbose-dynamic`

### Dependencies
- Host firmware artifact at `/usr/share/edk2/ovmf/OVMF.amdsev.fd`.
- QEMU firmware descriptor consumption path (via `/usr/share/qemu/firmware` metadata).
- Machine type compatibility limited to Q35 family pattern.

### Integration Role
- Likely used by libvirt test coverage for firmware autodetection/selection logic.
- Encodes a “confidential VM capable” firmware option for AMD SEV variants in the test dataset.

### Risks
- Hardcoded firmware path can drift from distro packaging layouts.
- `pc-q35-*` wildcard may omit non-Q35 machine types needed by some tests.
- Feature list includes multiple SEV generations; selection logic must avoid over-advertising if runtime stack lacks one subtype.

### Study Notes
- Contrast with Intel TDX descriptor: AMD file uses `device: flash` + explicit `executable` object and `mode: stateless`.
- `verbose-dynamic` appears as a metadata capability/annotation; worth tracing in libvirt parser expectations.

---

## FILE: `sources/virtualization-containers/libvirt/tests/qemufirmwaredata/out/usr/share/qemu/firmware/60-edk2-ovmf-x64-inteltdx.json`

### Purpose
Test fixture for x86_64 UEFI OVMF firmware profile targeting Intel TDX guests with Secure Boot and enrolled keys.

### Important Symbols / Configuration
- `interface-types`: `["uefi"]`  
- `mapping.device`: `"memory"`  
- `mapping.filename`: `"/usr/share/edk2/ovmf/OVMF.inteltdx.secboot.fd"`  
- `targets.architecture`: `"x86_64"`  
- `targets.machines`: `["pc-q35-*"]`  
- `features`: `enrolled-keys`, `intel-tdx`, `secure-boot`, `verbose-dynamic`

### Dependencies
- Host firmware binary at `/usr/share/edk2/ovmf/OVMF.inteltdx.secboot.fd`.
- QEMU firmware metadata loading and feature filtering.
- Q35 machine type support for TDX scenarios in test expectations.

### Integration Role
- Provides a distinct firmware capability profile for Intel confidential compute in libvirt’s firmware-data tests.
- Exercises feature-driven selection where Secure Boot and key enrollment are explicit requirements.

### Risks
- Hardcoded path and naming (`inteltdx.secboot`) are packaging-sensitive.
- `device: memory` mapping differs from AMD JSON; parser paths must correctly handle both mapping shapes.
- Feature coupling (`intel-tdx` + `secure-boot` + `enrolled-keys`) may cause false negatives if tests assume independent availability.

### Study Notes
- Structural difference vs AMD file is significant: flat `mapping.filename` here vs nested `mapping.executable` there.
- Good candidate pair for parser regression tests around mapping schema variants and feature matching.

