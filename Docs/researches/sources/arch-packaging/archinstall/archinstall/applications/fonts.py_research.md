# Research: sources/arch-packaging/archinstall/archinstall/applications/fonts.py

## Purpose
Installs user-selected font packages based on `FontsConfiguration` entries.

## Important Symbols / Config
- `FontsApp.install(install_session, fonts_config)`:
  - Derives package names via `[f.value for f in fonts_config.fonts]`.
  - Logs selected package list.
  - Adds packages to installer queue.

## Dependencies
- `archinstall.lib.models.application.FontsConfiguration` with `fonts` enum-like values exposing `.value`.
- `Installer.add_additional_packages`.
- `debug` logging.

## Integration Role
Lightweight adapter between model-level font selection and package install actions.

## Risks / Caveats
- No deduplication or validation in this module; relies on upstream config sanity.
- Empty `fonts` list results in no-op package add (behavior depends on installer implementation).

## Study Notes
- Pure package mapping module; no service or file mutations.
