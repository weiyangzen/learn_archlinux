# Group Research: group-000276-4b15e8bcfc9b

## Scope Summary
This group covers mkinitcpio systemd integration for shutdown ramfs generation:
- a Meson install/integration file for unit deployment and target wiring,
- the corresponding systemd service unit defining runtime execution and hardening.

Together they implement build-time registration plus shutdown-time conditional execution.

## Files Processed
1. `sources/arch-packaging/mkinitcpio/systemd/meson.build` (676 bytes, text)
2. `sources/arch-packaging/mkinitcpio/systemd/mkinitcpio-generate-shutdown-ramfs.service` (776 bytes, text)

## Per-File Research Docs Written
1. `Docs/researches/sources/arch-packaging/mkinitcpio/systemd/meson.build_research.md`
2. `Docs/researches/sources/arch-packaging/mkinitcpio/systemd/mkinitcpio-generate-shutdown-ramfs.service_research.md`

## Key Cross-File Integration Notes
- `meson.build` installs `mkinitcpio-generate-shutdown-ramfs.service` into the system unit directory.
- It then creates symlinks in `halt/kexec/poweroff/reboot` target wants directories, enabling activation during those shutdown paths.
- The service unit enforces conditions and sandbox controls, then runs mkinitcpio against `/run/initramfs` inputs to generate shutdown ramfs artifacts.
