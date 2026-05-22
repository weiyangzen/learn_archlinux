# Group Research Trace: group-000269-682ee61ecade

## Scope Summary
This group covers `mkinitcpio`'s `kernel-install` integration layer:
- One runtime plugin script that decides when/how to invoke `mkinitcpio` for BLS/UKI kernel artifact generation.
- One Meson build fragment that conditionally installs that plugin into `lib/kernel/install.d` with executable permissions.

Together, they represent the build-time and runtime handshake for Arch packaging support of systemd `kernel-install` workflows.

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/kernel-install/50-mkinitcpio.install_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/kernel-install/meson.build_research.md`

## Notes
- All manifest files were readable text; no binary metadata/provenance fallback reports were required.
- Output paths preserve source tree shape under `Docs/researches/sources/...` and include one report per source file.
