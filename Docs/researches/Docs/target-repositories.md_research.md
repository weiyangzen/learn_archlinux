# Research: Docs/target-repositories.md

## Purpose
- Defines the initial canonical source map for studying a usable Arch-based OS stack.
- Enumerates target repositories with local path conventions, clone priority, and role notes.

## Important Symbols And Config
- Snapshot date: `2026-05-22`.
- Declared exclusions: Chromium, Firefox, LLVM, GCC.
- Priority model:
  - `P0` essential baseline,
  - `P1` important desktop/laptop completeness,
  - `P2` deeper compatibility/virtualization study,
  - `Optional` very large ecosystems.
- Structural convention: repositories should live under `sources/` as submodules when feasible.
- Domain segmentation with curated tables:
  - Kernel/firmware,
  - Arch packaging and base tooling,
  - base system,
  - graphics,
  - desktop (KDE/GNOME),
  - multimedia,
  - gaming compatibility,
  - virtualization/containers,
  - network/laptop support.

## Dependencies
- Upstream mapping depends on availability/stability of listed canonical remotes.
- Operationally relies on git submodule lifecycle and case-sensitive volume strategy for kernel-adjacent trees.
- Complements `Docs/source-gap-backlog.md` (missing queue) and `Docs/local-source-inventory.md` (actual state).

## Integration Role
- Functions as blueprint for repository topology and onboarding of new source trees.
- Provides rationale notes per component, making the map directly usable for learning path design.
- Establishes consistent local path naming for cross-document interoperability.

## Risks
- Source map is static and can stale as projects move or rename repositories.
- Some choices are intentionally broad; without per-host hardware profile constraints, cloning everything may exceed local storage/runtime practicality.
- Mixed handling of firmware/kernel materials requires careful interpretation alongside binary policy to avoid counting blobs as source coverage.

## Study Notes
- This file is the “target architecture” counterpart to the “current state” inventory.
- Notes section captures critical guardrails: case-sensitive filesystem requirement and proprietary NVIDIA boundary.
- Suitable as baseline manifest for scripted sync/plan tooling if converted into machine-readable format later.
