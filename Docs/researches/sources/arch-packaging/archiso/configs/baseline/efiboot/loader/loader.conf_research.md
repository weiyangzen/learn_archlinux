# Research: sources/arch-packaging/archiso/configs/baseline/efiboot/loader/loader.conf

## Purpose
This file configures top-level `systemd-boot` loader behavior for the ArchISO baseline EFI boot layout. It defines menu timeout and default entry selection.

## Important Symbols / Config
- `timeout 3`
  - Waits 3 seconds in the boot menu before auto-boot.
  - Balances unattended boot speed with a short user-intervention window.
- `default 01-archiso-linux.conf`
  - Sets the default boot entry by filename.
  - Must match a valid entry under `loader/entries/` at runtime.

## Dependencies
- Parsed by `systemd-boot` using `loader.conf` semantics.
- Depends on presence of `efiboot/loader/entries/01-archiso-linux.conf` in the generated EFI tree.
- Indirectly depends on ArchISO build steps that stage EFI files into expected paths.

## Integration Role
- Acts as the control point for boot menu behavior while entry files provide kernel/initramfs/options.
- Couples directly to sibling entry naming; the configured default points to an entry researched separately in this tree.
- Participates in baseline profile defaults for UEFI boot UX.

## Risks
- If `default` points to a missing or renamed entry file, auto-selection may fail or fallback behavior may differ from expectation.
- Very short timeout can reduce recoverability for users needing alternate boot options.
- Upstream profile updates that rename entries without updating this file can introduce silent boot-flow regressions.

## Study Notes
- File is tiny (40 bytes) and purely declarative; no templating tokens are used here.
- The configuration is stable but operationally significant because it controls default path into the live ISO boot chain.
- Validation checklist after image build:
  1. Confirm `loader.conf` is present on ESP.
  2. Confirm default entry filename exists under `loader/entries/`.
  3. Boot-test to verify 3-second timeout and default selection.
