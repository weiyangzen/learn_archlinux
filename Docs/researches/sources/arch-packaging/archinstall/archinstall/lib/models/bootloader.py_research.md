# Research: `models/bootloader.py`

## Purpose
Defines supported bootloaders and encapsulates default selection, parsing, summary, and preview behavior.

## Important symbols/config
- `Bootloader` enum: `NO_BOOTLOADER`, `Systemd`, `Grub`, `Efistub`, `Limine`, `Refind`.
- Capability methods: `has_uki_support`, `has_removable_support`, `is_uefi_only`.
- `Bootloader.from_arg(...)` normalizes legacy values and hard-exits (`sys.exit(1)`) on invalid input.
- `BootloaderConfiguration` tracks `bootloader`, `uki`, `removable` and computes defaults from UEFI/skip flags.

## Dependencies
- `SubConfig`, `warn(...)` logger, translation helper `tr(...)`.

## Integration role
- Central model for boot setup choices consumed by installer logic and UI preview text.
- Provides compatibility handling for older config values.

## Risks
- `sys.exit(1)` inside model parser is process-terminating and hard to reuse in library contexts/tests.
- Capability-driven defaults may change behavior if enum membership evolves.

## Study notes
- Preview output is UEFI-conditional and uses translated enable/disable strings.
- `skip_boot` gate influences both allowed values and defaults.
