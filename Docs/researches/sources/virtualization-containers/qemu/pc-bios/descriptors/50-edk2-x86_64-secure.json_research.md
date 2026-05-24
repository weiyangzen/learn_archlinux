# Research: sources/virtualization-containers/qemu/pc-bios/descriptors/50-edk2-x86_64-secure.json

Source group: `group-036545-f16ba3405b34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `50-edk2-i386-secure.json`
- **Purpose**: Declares a Secure Boot-capable EDK2 UEFI firmware profile for `i386` guests using SMM.
- **Important symbols/config**:
  - `interface-types: ["uefi"]`
  - `mapping.device: "flash"` with raw code image `edk2-i386-secure-code.fd`
  - NVRAM template `edk2-i386-vars.fd`
  - `targets`: `architecture: i386`, `machines: pc-q35-*`
  - `features`: `acpi-s3`, `requires-smm`, `secure-boot`, `verbose-dynamic`
- **Dependencies**: Installed firmware blobs in `@DATADIR@`; Q35 machine type; firmware descriptor consumer in QEMU.
- **Integration role**: One selectable firmware descriptor in QEMU’s `firmware/` metadata set; secure variant is prioritized by `50-` naming.
- **Risks**:
  - Requires SMM-capable machine/VM config; misconfiguration can block boot.
  - Limited to `pc-q35-*`; not usable on i440fx targets.
- **Study notes**: Compare with non-secure `60-edk2-i386.json` to understand feature gating for Secure Boot.

### `50-edk2-x86_64-secure.json`
- **Purpose**: Secure Boot + SMM UEFI descriptor for `x86_64`.
- **Important symbols/config**:
  - Raw code image `edk2-x86_64-secure-code.fd`
  - NVRAM template `edk2-i386-vars.fd` (shared vars image for x86 family)
  - `targets`: `x86_64` on `pc-q35-*`
  - `features`: `acpi-s3`, `amd-sev`, `requires-smm`, `secure-boot`, `verbose-dynamic`
- **Dependencies**: Secure EDK2 blob, SEV-capable stack (for `amd-sev` usage), SMM and Q35 support.
- **Integration role**: Secure x86_64 firmware option; complements non-secure x86_64 descriptor.
- **Risks**:
  - `amd-sev` capability advertised here depends on host/CPU/QEMU support.
  - SMM requirement can conflict with some custom VM setups.
- **Study notes**: Check how firmware selection logic prioritizes `50-` secure descriptors over `60-` defaults.

### `60-edk2-aarch64.json`
- **Purpose**: Standard (non-secure-profiled) UEFI descriptor for `aarch64` `virt-*` machines.
- **Important symbols/config**:
  - Code: `edk2-aarch64-code.fd`
  - NVRAM: `edk2-arm-vars.fd`
  - `features`: `verbose-static`
- **Dependencies**: ARM virt machine firmware blob set and flash firmware support.
- **Integration role**: Default ARM64 UEFI descriptor in installed metadata.
- **Risks**:
  - No explicit Secure Boot/SMM feature flags here; consumers must not assume parity with x86 secure descriptors.
- **Study notes**: `verbose-static` suggests fixed firmware mapping versus dynamic variants on x86.

### `60-edk2-arm.json`
- **Purpose**: UEFI descriptor for 32-bit ARM `virt-*` guests.
- **Important symbols/config**:
  - Code: `edk2-arm-code.fd`
  - NVRAM: `edk2-arm-vars.fd`
  - `features`: `verbose-static`
- **Dependencies**: ARM EDK2 blobs and virt machine compatibility.
- **Integration role**: Baseline ARM UEFI firmware metadata entry.
- **Risks**:
  - Feature set is minimal; advanced capabilities are not declared here.
- **Study notes**: Shares NVRAM template naming with aarch64, indicating common ARM vars image format in packaging.

### `60-edk2-i386.json`
- **Purpose**: Default non-secure i386 UEFI descriptor.
- **Important symbols/config**:
  - Code: `edk2-i386-code.fd`
  - NVRAM: `edk2-i386-vars.fd`
  - `targets`: both `pc-i440fx-*` and `pc-q35-*`
  - `features`: `acpi-s3`, `verbose-dynamic`
- **Dependencies**: i386 EDK2 blobs and x86 PC machine variants.
- **Integration role**: Broad-compatibility i386 descriptor, fallback/general option versus secure profile.
- **Risks**:
  - No `secure-boot`/`requires-smm` declaration; security posture differs from secure variant.
- **Study notes**: Wider machine coverage than secure i386 descriptor (includes i440fx).

### `60-edk2-loongarch64.json`
- **Purpose**: UEFI descriptor for `loongarch64`.
- **Important symbols/config**:
  - Code: `edk2-loongarch64-code.fd`
  - NVRAM: `edk2-loongarch64-vars.fd`
  - `targets.machines: ["virt*"]`
  - Empty `features`
- **Dependencies**: LoongArch EDK2 blobs and matching virt machine naming.
- **Integration role**: Adds LoongArch firmware discoverability to QEMU firmware metadata.
- **Risks**:
  - Empty feature declarations may limit capability-driven auto-selection.
  - Machine pattern `virt*` (no hyphen) differs from other files; naming mismatch risk if conventions change.
- **Study notes**: Good candidate to trace in runtime selection tests for wildcard matching behavior.

### `60-edk2-riscv64.json`
- **Purpose**: UEFI descriptor for `riscv64`.
- **Important symbols/config**:
  - Code: `edk2-riscv-code.fd`
  - NVRAM: `edk2-riscv-vars.fd`
  - `targets.machines: ["virt*"]`
  - Empty `features`
- **Dependencies**: RISC-V EDK2 blobs and virt machine support.
- **Integration role**: Provides firmware metadata entry for RISC-V UEFI boot path.
- **Risks**:
  - No advertised optional features; orchestration layers cannot infer advanced capabilities.
- **Study notes**: Parallel structure with LoongArch descriptor suggests a common minimal profile strategy for newer arch targets.

### `60-edk2-x86_64.json`
- **Purpose**: Default x86_64 UEFI descriptor with non-secure profile and extended x86 feature flags.
- **Important symbols/config**:
  - Code: `edk2-x86_64-code.fd`
  - NVRAM: `edk2-i386-vars.fd`
  - Targets: `pc-i440fx-*`, `pc-q35-*`
  - Features: `acpi-s3`, `amd-sev`, `amd-sev-es`, `verbose-dynamic`
- **Dependencies**: x86_64 EDK2 blob, SEV/SEV-ES-capable environment for those features.
- **Integration role**: Primary general-purpose x86_64 descriptor; complements secure q35-only variant.
- **Risks**:
  - Feature flags may overpromise on unsupported hosts; runtime checks still needed.
- **Study notes**: Only file here declaring `amd-sev-es`; useful anchor for confidential-computing firmware path mapping.

### `meson.build`
- **Purpose**: Build/install rule that materializes firmware descriptor JSON files with `@DATADIR@` substitution.
- **Important symbols/config**:
  - Guard: `if unpack_edk2_blobs and get_option('install_blobs')`
  - Iterates explicit descriptor list in fixed order.
  - `configure_file(...)` sets `DATADIR = get_option('prefix') / qemu_datadir`
  - Installs to `qemu_datadir / 'firmware'`
- **Dependencies**: Meson options (`install_blobs`, `prefix`), `qemu_datadir`, and descriptor source files.
- **Integration role**: Connects source descriptors to install tree consumed by QEMU firmware discovery.
- **Risks**:
  - Missing file in list means descriptor never installed.
  - Path substitution depends on packaging prefix correctness.
- **Study notes**: Manifest-style explicit list is a maintenance point; adding new descriptor requires updating this array.

