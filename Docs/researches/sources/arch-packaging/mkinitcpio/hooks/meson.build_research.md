# Research: sources/arch-packaging/mkinitcpio/hooks/meson.build

## Purpose
Defines Meson build/install rules for mkinitcpio runtime hook scripts in this directory.

## Important Symbols and Config
- `hooks` array lists managed scripts:
  - `consolefont`, `encrypt`, `keymap`, `memdisk`, `resume`, `shutdown`, `sleep`, `udev`, `usr`.
- `configure_file(...)` loop:
  - `input` and `output` both set to hook filename.
  - `configuration: conf_data` enables token substitution in hook text (notably for `udev` paths).
  - `install_dir: initcpio_libdir / 'hooks'` sets runtime destination.

## Dependencies
- Build system: Meson.
- Project-level variables: `conf_data`, `initcpio_libdir` defined upstream.

## Integration Role
- Packaging/build glue that ensures hook scripts are configured and shipped to mkinitcpio runtime hook location.
- Any omission from `hooks` list excludes that hook from install output.

## Risks
- Misconfigured `conf_data` substitutions can break runtime scripts (e.g., unresolved placeholders).
- List drift (new hook added but not listed) silently drops hook from packaging.

## Study Notes
- Uses explicit static list instead of file globbing, which improves release determinism and reviewability.
