# Research: sources/arch-packaging/archinstall/archinstall/lib/pacman/config.py

## Purpose
Defines `PacmanConfig`, responsible for enabling optional repositories and applying pacman settings (`ParallelDownloads`, `Color`) to installation-target configuration files.

## Important Symbols / Config
- `PacmanConfig.__init__(target)`: stores target-side config path as `target / etc/pacman.conf` using `PACMAN_CONF.relative_to_root()`.
- `enable(repo)`: accumulates one or more `Repository` enum values.
- `apply()`: edits live `PACMAN_CONF` text by uncommenting repo sections and matching `Include` lines.
- `persist()`: copies live `PACMAN_CONF` into target path with metadata preserved.
- `configure(pacman_config)`: edits target pacman.conf values for:
  - `ParallelDownloads = <int>`
  - `Color` or `#Color`
- Special repository handling: `Repository.Testing` expands to `core-testing`, `extra-testing`, `multilib-testing`.

## Dependencies
- `Repository` from `archinstall.lib.models.packages`.
- `PacmanConfiguration` from `archinstall.lib.models.pacman`.
- `PACMAN_CONF` (`/etc/pacman.conf`) from `archinstall.lib.pathnames` as `LPath`.
- Python `re` for line matching and comment stripping.

## Integration Role
- Used by installer flow before `pacstrap` to enable optional repos on host, then persisted into target (`installer.py`, base install path).
- Used by global menu/mirror selection to immediately enable optional repos on live system (`global_menu.py`).
- Bridges interactive/CLI config model (`PacmanConfiguration`) to filesystem config mutation.

## Risks
- `apply()` mutates live `/etc/pacman.conf`, not target file; side effects persist on installer host.
- Regex matching assumes repo header followed by include line; unusual formatting may produce partial changes.
- No validation on `parallel_downloads` in `configure()`; invalid values could be written if upstream validation is bypassed.
- Repository list is append-only in memory; repeated `enable()` calls may duplicate entries (functional but noisy).

## Study Notes
- Understand two-phase behavior: `apply()` modifies host first for `pacstrap`, then `persist()` copies to target.
- `configure()` runs after persist and targets installed system config, separating bootstrap concerns from final system tuning.
