# Research: sources/arch-packaging/mkinitcpio/udev/meson.build

## Purpose
Defines the mkinitcpio `udev` subdirectory install step for bundled udev rules. It enumerates rule files and installs them into mkinitcpio’s udev library location through Meson `configure_file`.

## Important Symbols / Config
- `udev_rules` array:
  - `01-memdisk.rules`
  - `69-dm-lvm.rules`
- `foreach rule: udev_rules` loop applies `configure_file(...)` per rule.
- Install target: `install_dir: initcpio_libdir / 'udev'`.
- Template context: `configuration: conf_data`.

## Dependencies
- Variables inherited from parent `sources/arch-packaging/mkinitcpio/meson.build`:
  - `initcpio_libdir` (defined as `libdir / 'initcpio'`)
  - `conf_data` (project-wide substitutions/config)
- Inclusion by parent via `subdir('udev')`.
- Meson build system behavior for `configure_file` and installation phases.

## Integration Role
- Serves as the packaging/build glue that makes the two udev rules available in mkinitcpio install artifacts.
- Keeps rule list centralized in one local array, making additions/removals explicit at build time.
- Aligns with other mkinitcpio subdirs that use the same `conf_data` templating pattern.

## Risks
- Forgetting to add new rule filenames to `udev_rules` causes silent non-install of intended files.
- `configure_file` implies templating pass; unintended `@VAR@`-style tokens in rules could be substituted if introduced later.
- Install destination correctness depends on parent `initcpio_libdir` configuration.

## Study Notes
- File is intentionally minimal and declarative.
- Existing listed rules currently contain static content; templating is used for consistency with project-wide build conventions.
