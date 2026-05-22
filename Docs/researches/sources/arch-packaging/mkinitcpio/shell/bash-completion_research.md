# Research: sources/arch-packaging/mkinitcpio/shell/bash-completion

## Purpose
Provides Bash completion logic for `mkinitcpio` and `lsinitcpio`. It offers option completion plus context-aware argument completion for files, directories, kernel images, presets, and hooks.

## Important Symbols And Config
- `_detect_kver()`: Calls mkinitcpio helper functions script (`$MKINITCPIO_LIBRARY/functions` fallback `@INITCPIO_LIBDIR@/functions`) to validate and extract kernel version metadata from candidate files.
- `_lsinitcpio()`: Completes `lsinitcpio` flags and falls back to file completion for positional image paths.
- `_find_kernel_versions()`: Scans `/boot/*`, excludes symlinks, validates regular files through `_detect_kver`, and builds completion candidates containing both file path and detected kernel version.
- `_files_from_dirs()`: Utility to list regular filenames from given directories, with optional suffix stripping (`-s`).
- `_mkinitcpio()`: Main completion dispatcher for `mkinitcpio`; branches on previous token to provide specific completion sources.
- `opts` arrays in `_lsinitcpio` and `_mkinitcpio`: Canonical option list for completion coverage (including UKI-related flags like `--uki`, `--uefistub`, `--ukiconfig`, `--no-ukify`).
- Placeholder paths replaced at configure time:
  - `@INITCPIO_LIBDIR@`
  - `@SYSCONFDIR@`

## Dependencies
- Bash completion runtime helpers: `_get_comp_words_by_ref`, `_filedir`, `compgen`, `mapfile`.
- External mkinitcpio helper entrypoint: `functions run_mkinitcpio_func kver`.
- Filesystem layout assumptions:
  - Kernel candidates under `/boot`
  - Hook scripts in `@INITCPIO_LIBDIR@/install`
  - Preset files in `@SYSCONFDIR@/mkinitcpio.d`.

## Integration Role
- Installed as Bash completion file for command `mkinitcpio`.
- `lsinitcpio` completion is provided via same implementation (installed symlink created by Meson).
- Keeps shell UX aligned with CLI features by enumerating known flags and mapping flags to correct argument domains.

## Risks
- Option drift risk: if mkinitcpio/lsinitcpio flags change, completion may become stale or misleading.
- `/boot` scan behavior may be slow or noisy on systems with many kernel artifacts.
- Kernel detection relies on external helper contract (`run_mkinitcpio_func kver`); changes there can silently reduce completion quality.
- Hook and preset discovery are directory-based and do not validate semantic correctness of files.

## Study Notes
- The script prefers practical completion over deep validation: path/domain filtering by previous option token is the core design.
- UKI-related flags are fully represented, indicating completion was updated for modern mkinitcpio UKI workflows.
- `_files_from_dirs` centralizes filename enumeration and suffix stripping for presets (`.preset`) and hook names, reducing duplication.
