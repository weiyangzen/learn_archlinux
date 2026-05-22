# Research: sources/arch-packaging/archinstall/examples/interactive_installation.py

## Purpose
This manifest entry is a symlink to `../archinstall/scripts/guided.py`, the primary guided installer script. It orchestrates TUI configuration, validation, filesystem mutation, package/bootstrap steps, and post-install actions.

## Important Symbols / Config
- UI entrypoints: `show_menu(...)`, `GlobalMenu`, `tui.run(...)`.
- Main install pipeline: `perform_installation(...)`.
- Core installer actions: mirror setup, `minimal_installation`, swap, bootloader, network, auth, profile, packages, timezone, NTP, services, custom commands, `genfstab`.
- Safety checks:
  - `validate_bootloader_layout(...)` before destructive actions.
  - `delayed_warning(...)` before `perform_filesystem_operations()`.
- Flow controls: `dry_run`, `silent`, and recursive restart when user aborts config confirmation.

## Dependencies
Broad dependency graph across archinstall modules: config/args, disk/filesystem, installer, auth/apps/profiles, network, mirrors, TUI components, translations.

## Integration Role
Acts as the central guided-install coordinator and reference implementation for full interactive + config-file execution path.

## Risks
- Very high impact path: mistakes propagate to full install lifecycle.
- Behavior sensitive to many optional config branches and model defaults.
- Recursive retry paths (`return main(...)`) can complicate control flow debugging.

## Study Notes
Key file for architecture-level understanding of how archinstall composes subsystem handlers into one install transaction.
