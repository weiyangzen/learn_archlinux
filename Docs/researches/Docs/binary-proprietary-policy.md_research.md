# Research: Docs/binary-proprietary-policy.md

## Purpose
- Defines repository policy boundaries for binary, firmware, and proprietary artifacts in a source-study workspace.
- Establishes what can be kept, what must be excluded from source metrics, and how to treat blob-heavy integration areas.

## Important Symbols And Config
- Policy generation date: `2026-05-22`.
- Canonical definitions: `Source`, `Generated binary`, `Firmware blob`, `Proprietary integration component`, `Tracked upstream fixture`.
- Hard rules:
  - Keep upstreams as shallow submodules when practical.
  - Do not commit caches/images/installers/driver payloads.
  - Exclude blobs/fixtures from source-line accounting.
  - Prefer integration-path documentation for binary-only packages.
  - Require case-sensitive filesystem for kernel-like trees.
- Inventory exclusion glob set under `## Source Count Exclusions` (covers firmware dirs, fixtures, object/shared libs, package archives, shader blobs, etc.).

## Dependencies
- Referenced by inventory/accounting documentation and scripts as normative exclusion policy.
- Implicitly depends on stable path conventions under `sources/**` for exclusion globs to remain accurate.

## Integration Role
- Serves as compliance baseline for:
  - clone strategy (`submodule` + shallow depth),
  - source counting methodology,
  - scope control between open source study and proprietary payload handling.
- Connects package-level blob areas (firmware, NVIDIA userspace, Steam client, vendor capsule delivery) to source-adjacent study counterparts (kernel drivers, Mesa, loader/boot flows, tooling).

## Risks
- Over-broad file-type exclusions (`*.so`, `*.a`, `*.jar`, etc.) can undercount meaningful source-adjacent artifacts if not paired with contextual review.
- Glob drift risk if upstream path layouts change (for example test fixtures moving directories).
- Policy can be misread as optional guidance; enforcement mechanism is not embedded in this file itself.

## Study Notes
- This document is a control plane artifact, not an inventory itself.
- Most operationally critical section is the exclusion glob block; downstream scripts/docs should cite it rather than duplicate divergent rules.
- The explicit treatment of upstream binary fixtures is pragmatic: retain for test integrity, exclude from source coverage metrics.
