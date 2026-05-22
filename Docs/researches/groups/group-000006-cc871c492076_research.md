# Group Research Trace: `group-000006-cc871c492076`

## Scope Summary
This group covers three Zsh completion scripts from `arch-install-scripts`:
- `arch-chroot` completion with user/group-aware `-u` handling.
- `genfstab` completion with mutually exclusive source-identifier options.
- `pacstrap` completion with dynamic package/repository suggestions via `pacman`.

Across the group, the integration pattern is consistent: declarative `_arguments` usage for CLI flags, with `_pacstrap` adding runtime metadata queries for richer completion.

## Cross-File Integration Notes
- All files are command-bound via `#compdef`.
- `_arch-chroot` and `_genfstab` are mostly static argument maps.
- `_pacstrap` is dynamic and depends on system pacman state (`pacman -Sql`, `/etc/pacman.conf`), making it the highest risk for drift/performance issues.

## Per-File Research Docs Written (Manifest Order)
1. `Docs/researches/sources/arch-packaging/arch-install-scripts/completion/zsh/_arch-chroot_research.md`
2. `Docs/researches/sources/arch-packaging/arch-install-scripts/completion/zsh/_genfstab_research.md`
3. `Docs/researches/sources/arch-packaging/arch-install-scripts/completion/zsh/_pacstrap_research.md`
