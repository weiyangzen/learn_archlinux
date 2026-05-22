# Research: sources/arch-packaging/archinstall/examples/custom-command-sample.json

## Purpose
Legacy-style sample config emphasizing post-install `custom_commands` execution and common system options.

## Important Symbols / Config
- `custom_commands` array executes shell commands after installation steps.
- Includes package/service/profile defaults (`packages`, `services`, `profile`, `gfx_driver`).
- Uses older key shapes such as `harddrives`, `keyboard-layout`, `mirror-region`, `sys-encoding`, `sys-language`.
- Sets `dry_run: true` to avoid actual changes in sample usage.
- Version marker: `2.3.1.dev0`.

## Dependencies
Consumed by older/compat parsing path in archinstall scripts; custom command handling maps to installer hook (`run_custom_user_commands`).

## Integration Role
Reference for extending installation with host-specific shell automation once base install completes.

## Risks
- Command injection and privilege risk: commands run with installer context.
- High schema-obsolescence risk versus newer config format.
- Uses external network operation (`git clone`) and hard-coded username/group assumptions.

## Study Notes
Good historical artifact for migration checks between old and new config key names.
