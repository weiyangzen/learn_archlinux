# Research: sources/arch-packaging/archiso/README.rst

## Purpose
Top-level user/developer documentation for building, testing, installing, contributing to, and verifying archiso releases.

## Important Symbols/Config
- Describes project scope: building ISO/bootstrap/netboot artifacts.
- Lists required packages for building (`arch-install-scripts`, `grub`, `libisoburn`, etc.), testing (`edk2-ovmf`, `qemu`), linting (`shellcheck`), manpage generation (`python-docutils`).
- Documents two shipped profiles: `baseline` and `releng`.
- Build commands for packaged install (`mkarchiso`) and local clone (`./archiso/mkarchiso`).
- Testing commands via `run_archiso` for BIOS/UEFI.
- Installation via `make install`.
- Includes optional GRUB environment block usage example.
- Includes maintainer key fingerprints and tag verification workflow (`git verify-tag`).

## Dependencies
- Core build/test toolchain and Arch Linux environment.
- Related docs (`docs/README.profile.rst`, `CONTRIBUTING.rst`, `AUTHORS.rst`).

## Integration Role
Primary onboarding and operations guide linking the repository’s scripts, profiles, release process, and contribution channels.

## Risks
- Package/tool requirements can drift as Arch packaging evolves.
- Some operational details (e.g., profile behavior, boot defaults) can lag behind rapid changelog changes if not updated promptly.

## Study Notes
Use README for flow orientation, then validate specifics against `CHANGELOG.rst`, `Makefile`, and current scripts before automating builds.
