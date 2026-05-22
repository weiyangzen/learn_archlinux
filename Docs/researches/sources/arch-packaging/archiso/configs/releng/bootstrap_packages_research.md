# Research: sources/arch-packaging/archiso/configs/releng/bootstrap_packages

## Purpose
Defines the minimal package seed used to bootstrap the releng Arch ISO build environment before the full live package set is installed.

## Important Symbols / Config
- `arch-install-scripts`: provides installer helper scripts used in Arch install workflows.
- `base`: ensures foundational userspace and system tooling exist in bootstrap stage.

## Dependencies
- Consumed by archiso build tooling (releng profile) during bootstrap phase.
- Depends on pacman repository availability and package resolution from configured mirrors.

## Integration Role
Acts as an early-stage dependency gate: if bootstrap package resolution fails, later image assembly steps cannot proceed.

## Risks
- Very small list means low complexity, but any package rename/removal in repos will break bootstrap quickly.
- Implicit dependency assumptions inside `base` can change over time as Arch packaging evolves.

## Study Notes
- Keep this file aligned with upstream archiso releng expectations; avoid adding non-essential packages here.
- Contrast with `packages.x86_64`, which carries the complete live environment payload.
