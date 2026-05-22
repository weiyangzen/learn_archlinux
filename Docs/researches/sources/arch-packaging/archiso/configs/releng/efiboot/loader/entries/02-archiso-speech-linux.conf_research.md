# Research: sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/02-archiso-speech-linux.conf

## Purpose
Systemd-boot entry for Arch ISO UEFI boot with accessibility speech support enabled.

## Important Symbols / Config
- `title`: Marks this option as “with speech” for user selection.
- `sort-key 02`: Places it after the default entry.
- `linux` / `initrd`: Same kernel and initramfs as the normal install medium.
- `options ... accessibility=on`: Adds the accessibility toggle while preserving required Archiso discovery args:
  - `archisobasedir=%INSTALL_DIR%`
  - `archisosearchuuid=%ARCHISO_UUID%`

## Dependencies
- Same boot artifact and placeholder dependencies as `01-archiso-linux.conf`.
- Init/userspace support for honoring `accessibility=on` behavior.

## Integration Role
Provides an accessibility-focused boot variant in the same releng UEFI menu set, enabling inclusive installer startup without changing kernel/initramfs binaries.

## Risks
- If `accessibility=on` handling regresses, entry still boots but user-facing speech support may fail.
- Any divergence from default path placeholders can create inconsistent boot behavior between normal and speech modes.

## Study Notes
- Diff from `01-archiso-linux.conf` is intentionally minimal: label, ordering, and one extra kernel argument.
- Maintaining near-identical core options lowers drift risk across boot variants.
