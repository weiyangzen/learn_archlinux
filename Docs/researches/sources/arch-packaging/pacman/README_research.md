# Research: sources/arch-packaging/pacman/README

## Purpose
Technical architecture notes for libalpm/pacman internals plus historical API change log across major releases.

## Important Symbols / Config
- Describes libalpm object model:
- initialization lifecycle (`alpm_initialize`, `alpm_release`),
- handle-held options and callbacks,
- transaction flow (`init`/add target/prepare/commit lifecycle),
- cache ownership expectations and error model (`pm_errno`, `alpm_strerror`).
- Clarifies frontend/backend split:
- frontend parses config/CLI,
- backend executes package-management primitives.
- Includes long API delta sections from 3.x through 7.1 transitions:
- removals, renames, signature model evolution,
- callback/event model changes,
- new sandbox and download controls,
- option and struct shape migrations.

## Dependencies
- Depends on alignment with public headers (`alpm.h`, `alpm_list.h`) and actual implementation.
- Reference-only; not consumed by build tooling.

## Integration Role
Knowledge base for frontend authors, libalpm integrators, and maintainers performing upgrades across API versions.

## Risks
- Historical API notes can drift from head implementation if not kept synchronized.
- Some sections use legacy symbols that no longer exist; readers must map by version context.

## Study Notes
- Valuable for understanding why compatibility breaks happened and how architecture responsibilities are partitioned.
- Best read alongside `NEWS` for behavior-level changes and `meson.build` for current build surface.
