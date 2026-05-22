# Research: sources/arch-packaging/mkinitcpio/install/acpi_override

- Purpose: Adds ACPI override AML tables into the early (uncompressed) initramfs so firmware tables can be replaced very early in boot.
- Important symbols/config: `build()` scans `/usr/lib/initcpio/acpi_override/*.aml` and `/etc/initcpio/acpi_override/*.aml`; `add_file_early` installs under `/kernel/firmware/acpi/`; writes mkinitcpio `builderrors` on failure.
- Dependencies: mkinitcpio helper APIs (`add_file_early`, `error`), readable AML files on host.
- Integration role: Optional firmware customization hook; independent of udev/systemd runtime hooks.
- Risks: Missing AML files causes explicit build failure; malformed AML payload can cause firmware/boot instability.
- Study notes: Good example of an early CPIO prepend use case and explicit build-time failure policy.
