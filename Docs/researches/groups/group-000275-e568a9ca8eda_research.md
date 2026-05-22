# Group Research: group-000275-e568a9ca8eda

## Scope
Reviewed mkinitcpio shell completion sources under `sources/arch-packaging/mkinitcpio/shell`:
- Bash completion implementation
- Meson install/config glue
- Zsh completion implementation

## Group Summary
This group defines how mkinitcpio completion features are delivered to end users. The Bash and Zsh scripts encode option catalogs, contextual argument completion (files, directories, hooks, presets, kernel versions), and runtime probing of `/boot` kernel artifacts via mkinitcpio helper functions. The Meson file wires both scripts into installable completion targets with configure-time placeholder substitution and a Bash symlink strategy for `lsinitcpio`.

Primary integration pattern:
- Source templates contain `@INITCPIO_LIBDIR@` and `@SYSCONFDIR@` placeholders.
- Meson `configure_file` resolves placeholders and installs shell-specific targets.
- Runtime completion functions then consume installed directory structure and helper scripts.

Cross-file risk themes:
- Manual option lists can drift from CLI reality.
- Completion correctness depends on helper contract stability (`run_mkinitcpio_func kver`) and expected filesystem layout.
- Potential metadata mismatch around specific flags (notably `--no-ukify` argument typing in zsh script).

## Per-file Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio/shell/bash-completion_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/shell/meson.build_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio/shell/zsh-completion_research.md`
