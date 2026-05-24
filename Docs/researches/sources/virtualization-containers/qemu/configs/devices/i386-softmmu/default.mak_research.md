# Research: sources/virtualization-containers/qemu/configs/devices/i386-softmmu/default.mak

Source group: `group-036115-597102089f53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/configs/devices/i386-softmmu/default.mak`

### Purpose
Defines default device/board build configuration for the `i386-softmmu` QEMU target.  
This file is a target-specific defaults list, mainly showing **optional features that can be disabled** by uncommenting `CONFIG_*=n` lines.

### Important symbols / configuration
- Optional device/features (currently commented, so not disabled here):
  - `CONFIG_AMD_IOMMU`, `CONFIG_VTD` (IOMMU-related)
  - `CONFIG_SEV`, `CONFIG_TDX`, `CONFIG_SGX` (confidential computing / CPU security features)
  - `CONFIG_HYPERV` (Hyper-V guest-related support)
  - `CONFIG_QXL` (virtual graphics)
  - `CONFIG_TPM_CRB`, `CONFIG_TPM_TIS_ISA` (TPM interfaces)
  - `CONFIG_IPMI_*`, `CONFIG_PCI_IPMI_*`, `CONFIG_ISA_IPMI_*` (IPMI paths)
  - `CONFIG_PCI_DEVICES`, `CONFIG_TEST_DEVICES`, `CONFIG_FDC`, `CONFIG_HPET`, etc.
- Board machine defaults:
  - `CONFIG_ISAPC`, `CONFIG_I440FX`, `CONFIG_Q35`, `CONFIG_MICROVM`, `CONFIG_NITRO_ENCLAVE`
  - Comment notes: boards are selected by default; uncommenting `...=n` excludes them from build.

### Dependencies and coupling
- Coupled to QEMU’s build-time `CONFIG_*` selection mechanism for the `i386-softmmu` target.
- Implies downstream dependency on feature/device source modules gated by these config symbols.
- No runtime logic here; this is declarative build selection input.

### Integration role
- Acts as a policy layer for what gets compiled into `i386-softmmu` by default.
- Helps reduce target footprint or feature surface when specific lines are toggled to `n`.
- Affects availability of boards/devices in resulting emulator binaries.

### Risks / maintenance concerns
- Disabling symbols may silently remove expected guest capabilities (e.g., TPM, IOMMU, Q35 machine).
- Security/feature assumptions can drift if teams change defaults without documenting consumer impact.
- Because most lines are commented guidance, edits are easy but can have broad build matrix consequences.

### Study notes
- Treat this as “negative override” style: uncommenting means explicit disable.
- For impact analysis, map each `CONFIG_*` symbol to its implementing device/board and test coverage.
- Priority review points: security-related toggles (`SEV`, `TDX`, `SGX`), machine types (`Q35`, `I440FX`), and platform interfaces (`TPM`, `IPMI`).

