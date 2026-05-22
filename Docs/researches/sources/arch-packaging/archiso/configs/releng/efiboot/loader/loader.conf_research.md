# Research: sources/arch-packaging/archiso/configs/releng/efiboot/loader/loader.conf

## Purpose
Defines systemd-boot loader defaults for the Archiso `releng` EFI boot environment, including menu timeout, default entry, and audible feedback.

## Important Symbols / Config
- `timeout 15`: waits 15 seconds at the boot menu before auto-selecting the default entry.
- `default 01-archiso-linux.conf`: sets the default boot entry file by name/order convention.
- `beep on`: enables a beep event from the boot manager.

## Dependencies
- Consumed by systemd-boot in the EFI boot path under `efiboot/loader`.
- Depends on presence of `loader/entries/01-archiso-linux.conf` (or equivalent resolved entry) in the same boot image.
- Behavior also depends on firmware speaker/beep capability for `beep on`.

## Integration Role
- Part of `archiso` releng profile boot UX and default kernel-selection flow.
- Aligns with numbered entry naming (`01-...`) to guarantee deterministic default selection.

## Risks
- If `01-archiso-linux.conf` is missing/renamed, default selection may fail or fall back unexpectedly.
- `timeout 15` may slow unattended boot scenarios.
- `beep on` can be undesirable/no-op on some hardware, potentially causing inconsistent operator expectations.

## Study Notes
- Small but high-impact config: it controls first-boot behavior for EFI media.
- Validate corresponding entry filenames whenever changing boot entry layout.
