# Research: sources/arch-packaging/archiso/configs/baseline/bootstrap_packages

## Purpose
Defines the minimal package set used during early archiso bootstrap for the baseline profile.

## Important Symbols / Config
- `arch-install-scripts`: provides installation helper tooling used in Arch install workflows.
- `base`: foundational package group required for a usable Arch userspace.

## Dependencies
- Consumed by archiso build logic as a package list input.
- Resolves packages from repositories configured by the profile's `pacman.conf`.

## Integration Role
Acts as a bootstrap-stage package manifest, separate from the fuller runtime/live image package list (`packages.x86_64`).

## Risks
- If a listed package is renamed/removed upstream, bootstrap may fail.
- Keeping this list too small can break later stages that assume tools exist.

## Study Notes
- Deliberately minimal (2 lines), indicating strict baseline bootstrap intent.
- Complements, not replaces, the main architecture package list.
