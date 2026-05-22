# Research: sources/arch-packaging/archinstall/archinstall/lib/pacman/pacman_menu.py

## Purpose
Provides interactive TUI submenu (`PacmanMenu`) for pacman-related user options: parallel downloads and colored output.

## Important Symbols / Config
- `PacmanMenu(AbstractSubMenu[PacmanConfiguration])`:
  - Builds menu items with checkmarks and reset support.
  - `Parallel Downloads` item is enabled only when `advanced=True`.
  - `Color` item always available.
- `show()`:
  - Returns `PacmanConfiguration.default()` when submenu returns `None`.
  - Applies selected `parallel_downloads` immediately to live `/etc/pacman.conf` via `_apply_to_live()`.
- `_apply_to_live(parallel_downloads)`:
  - Rewrites live pacman.conf line-by-line, replacing any line containing `ParallelDownloads`.
- `select_parallel_downloads(preset=5)`:
  - Valid range 1..10.
  - Skip returns preset, reset returns `5`, selection returns parsed int.
- `select_color(preset=True)`:
  - Confirmation dialog.
  - Skip returns preset, reset returns `True`.

## Dependencies
- Menu framework: `AbstractSubMenu`, `MenuItem`, `MenuItemGroup`, `Input`, `Confirmation`, `ResultType`.
- Model: `PacmanConfiguration`.
- Paths and i18n: `PACMAN_CONF`, `tr`.

## Integration Role
- Invoked from global configuration menu (`global_menu.py`) to capture pacman preferences.
- Writes immediate live tuning for installer performance (`ParallelDownloads`) before final target configuration is written later by `PacmanConfig.configure()`.

## Risks
- `_apply_to_live()` performs broad string match (`'ParallelDownloads' in line`), which can alter commented/context lines unintentionally.
- Full-file rewrite without temporary file/atomic replace can risk corruption on interruption.
- Live host config is changed during UI interaction, so aborted installs may still leave host pacman config modified.
- Advanced-gating of parallel downloads means non-advanced flows may rely only on defaults.

## Study Notes
- This module mixes UI selection with immediate side effects; that coupling is important for test strategy.
- Reset behavior is explicit and stable (`5` downloads, `Color=True`).
