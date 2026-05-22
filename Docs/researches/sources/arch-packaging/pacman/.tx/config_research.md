# Research: sources/arch-packaging/pacman/.tx/config

## Purpose
This file configures Transifex resource mappings for the `archlinux-pacman` project. It tells localization tooling where source POT files live and where translated PO files should be synced in the repository.

## Important Symbols / Config
- `[main]`:
  - `host = https://www.transifex.com`: sets the Transifex API host endpoint.
- `[o:toofishes:p:archlinux-pacman:r:libalpm-pot]`:
  - `source_file = lib/libalpm/po/libalpm.pot`
  - `file_filter = lib/libalpm/po/<lang>.po`
  - Maps `libalpm` message template and per-language catalogs.
- `[o:toofishes:p:archlinux-pacman:r:pacman-pot]`:
  - `source_file = src/pacman/po/pacman.pot`
  - `file_filter = src/pacman/po/<lang>.po`
  - Maps CLI frontend translations.
- `[o:toofishes:p:archlinux-pacman:r:pacman-scripts-pot]`:
  - `source_file = scripts/po/pacman-scripts.pot`
  - `file_filter = scripts/po/<lang>.po`
  - Maps translation resources for project scripts.
- `source_lang = en` on all resources indicates English source strings.

## Dependencies
- External service: Transifex organization/project/resources identified by `o:toofishes:p:archlinux-pacman:*`.
- Local dependency on repository translation layout:
  - `lib/libalpm/po/`
  - `src/pacman/po/`
  - `scripts/po/`
- Likely consumed by Transifex CLI (`tx`) in localization sync workflows.

## Integration Role
- Acts as the bridge between repository translation artifacts and hosted translation resources.
- Supports pull/push localization automation so language PO files stay aligned with POT templates.
- Segregates translations by component (`libalpm`, `pacman`, `pacman-scripts`) matching project architecture.

## Risks
- Path drift risk: if POT/PO paths change in repo without updating this file, sync jobs will fail or misroute strings.
- Resource identifier drift risk: renamed/deleted Transifex resources break automation.
- Language placeholder assumptions (`<lang>.po`) require consistent locale naming conventions.
- Endpoint dependency on `transifex.com` availability and authentication in CI/developer environments.

## Study Notes
- This is an operational config file, not build-time packaging logic.
- Useful follow-up checks when auditing localization issues:
  - verify each `source_file` exists and is regenerated during release process,
  - verify PO files conform to expected locale filenames,
  - verify CI or maintainer docs define the exact `tx` commands using this config.
