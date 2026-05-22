# Research: sources/arch-packaging/mkinitcpio/shell/meson.build

## Purpose
Defines build/install rules for mkinitcpio shell completion assets (Bash and Zsh) using Meson.

## Important Symbols And Config
- `configure_file(input: 'bash-completion', output: 'mkinitcpio', configuration: conf_data, install_dir: bashcompletiondir, install_tag: 'completions')`
  - Applies token substitution from `conf_data` and installs generated Bash completion as `mkinitcpio`.
- `install_symlink('lsinitcpio', pointing_to: 'mkinitcpio', install_dir: bashcompletiondir, install_tag: 'completions')`
  - Reuses one Bash completion implementation for both commands.
- `configure_file(input: 'zsh-completion', output: '_mkinitcpio', configuration: conf_data, install_dir: zshcompletiondir, install_tag: 'completions')`
  - Generates/install Zsh completion entrypoint with substituted paths.

## Dependencies
- Meson build system primitives: `configure_file`, `install_symlink`.
- Project-provided variables: `conf_data`, `bashcompletiondir`, `zshcompletiondir`.
- Source templates: `shell/bash-completion`, `shell/zsh-completion`.

## Integration Role
- Connects shell completion scripts to packaging/install pipeline.
- Ensures placeholder tokens (`@...@`) in completion sources are resolved during configuration.
- Standardizes install tagging (`completions`) for package split/install selection.

## Risks
- Misconfigured `bashcompletiondir`/`zshcompletiondir` can install files to non-discoverable shell paths.
- If `conf_data` misses expected keys (`INITCPIO_LIBDIR`, `SYSCONFDIR`), generated completion scripts may contain unresolved placeholders.
- Symlink assumption (`lsinitcpio -> mkinitcpio`) requires both command completion semantics to remain compatible in Bash.

## Study Notes
- This file is intentionally minimal: it performs templating + install only, with no conditional logic.
- Naming conventions follow ecosystem expectations (`mkinitcpio` for Bash, `_mkinitcpio` for Zsh).
