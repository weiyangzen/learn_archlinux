# Research: sources/arch-packaging/archinstall/archinstall/lib/bootloader/utils.py

## Purpose
Defines bootloader-layout validation logic that checks whether selected bootloader settings are compatible with detected disk layout and firmware constraints before installation.

## Important Symbols / Config
- `enum BootloaderValidationFailureKind`
  - `LimineNonFatBoot`
  - `LimineLayout`
  - `BootloaderRequiresUefi`
  - `EfistubNonFatBoot`
- `@dataclass(frozen=True) BootloaderValidationFailure`
  - Fields: `kind`, `description`
- `validate_bootloader_layout(bootloader_config, disk_config) -> BootloaderValidationFailure | None`
  - Early-returns `None` when configs are absent.
  - Allows `Bootloader.NO_BOOTLOADER` unconditionally.
  - Rejects UEFI-only bootloaders when `SysInfo.has_uefi()` is false.
  - Locates first boot partition via `device_modifications` + `get_boot_partition()`.
  - Enforces FAT requirement for `Efistub` and `Limine` boot partition.
  - For `Limine` with `uki=False`, rejects layouts where ESP is also boot partition but mounted outside `/boot`.

## Dependencies
- Standard library:
  - `dataclasses.dataclass`
  - `enum.{Enum, auto}`
  - `pathlib.Path`
- Internal modules:
  - `archinstall.lib.hardware.SysInfo`
  - `archinstall.lib.models.bootloader.{Bootloader, BootloaderConfiguration}`
  - `archinstall.lib.models.device.DiskLayoutConfiguration`

## Integration Role
- Serves as a safety gate between user-selected bootloader options and partition/mount topology.
- Returns structured failure data (`kind` + human-readable message) suitable for UI or orchestration layers to present actionable feedback.
- Complements interactive choice logic in `bootloader_menu.py` with concrete filesystem/partition compatibility checks.

## Risks
- Validation relies on runtime `SysInfo.has_uefi()`; if host environment differs from target boot environment, false positives/negatives are possible.
- Only the first discovered boot/EFI partition is validated; multi-disk or complex layouts might require broader checks elsewhere.
- If no boot partition is found, FAT-specific checks are skipped here, so correctness depends on additional validators in the pipeline.

## Study Notes
- `LimineLayout` rule captures a specific kernel-placement pitfall: without UKI, kernels on non-FAT root are inaccessible to Limine when ESP is not mounted at `/boot`.
- The function is intentionally conservative and narrow, encoding only known bootloader-specific failure modes rather than full partition schema validation.
