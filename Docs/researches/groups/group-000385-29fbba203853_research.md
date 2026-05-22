# Group Research: group-000385-29fbba203853

## Scope Summary
This group covers `mkinitcpio` tmpfiles integration: one runtime tmpfiles config (`20-mkinitcpio.conf`) and one Meson build rule (`meson.build`) that conditionally installs it.

## Cross-File Integration
- `tmpfiles/meson.build` controls whether and where `20-mkinitcpio.conf` is installed.
- `20-mkinitcpio.conf` defines runtime artifacts in `/run/initramfs`, including a forced shutdown hook config for `sd-shutdown`.
- Together they form build-time publication plus runtime enforcement for shutdown-ramfs behavior.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/tmpfiles/20-mkinitcpio.conf_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/tmpfiles/meson.build_research.md`
