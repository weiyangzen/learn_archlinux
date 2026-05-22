# Research: sources/arch-packaging/archinstall/docs/cli_parameters/config/config_options.csv

## Purpose
`config_options.csv` is the central reference table for Archinstall JSON config keys used by CLI automation (`--config`/non-interactive paths). It documents key name, accepted values, meaning, and whether each option is required.

## Important Symbols / Config Surface
- Schema columns: `Key`, `Value(s)`, `Description`, `Required`.
- High-impact required entries in this table:
1. `bootloader_config`
2. `kernels`
- Notable key families:
1. Disk and encryption: `disk_config`, `disk_encryption`
2. Execution hooks: `custom_commands`, `script`, `profile_config`
3. System identity/localization: `hostname`, `locale_config`, `timezone`
4. Package and repo behavior: `packages`, `additional-repositories`, `parallel downloads`, `no_pkg_lookups`
5. Runtime behavior: `silent`, `offline`, `debug`, `ntp`, `swap`

## Dependencies
- Cross-references local docs sections for `disk_config`, `disk_encryption`, and `custom commands`.
- Links out to Arch Wiki topics (bootloader/kernel/locales/pacman/etc.).
- Points to upstream script entry points (`guided.py`, `minimal.py`, `only_hdd.py`).

## Integration Role
- Acts as the documentation contract for building valid Archinstall config JSON.
- Supports both manual authoring and generated configs by clarifying expected value shapes.
- Connects top-level config keys to deeper per-feature docs.

## Risks / Caveats
- `parallel downloads` contains a space in the key name; this is easy to mistype in JSON authoring workflows.
- Some value fields use compact prose with escaped separators (`!`) and mixed inline syntax, which can obscure strict typing.
- Linked script paths and external wiki details can drift over time relative to installed package version.

## Study Notes
- `Required` in this table is best interpreted in context of unattended config-driven flows, not every interactive scenario.
- Several options are umbrella objects (`bootloader_config`, `locale_config`, `mirror_config`) and require consulting related docs for full nested schema.
