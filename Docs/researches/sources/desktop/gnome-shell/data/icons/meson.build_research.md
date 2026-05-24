# Research: sources/desktop/gnome-shell/data/icons/meson.build

Source group: `group-010208-2be734fb79d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/data/icons/meson.build`

### Purpose
Controls installation of GNOME Shell icon assets from the `hicolor` icon subtree, with conditional exclusion of Captive Portal icons when portal-helper support is not built.

### Important Symbols / Configuration
- `excluded_icons = []`: accumulator list passed to Meson’s install exclusion.
- `have_portal_helper`: feature/build option gate (defined elsewhere in the build graph).
- Conditional additions:
  - `scalable/apps/org.gnome.Shell.CaptivePortal.svg`
  - `symbolic/apps/org.gnome.Shell.CaptivePortal-symbolic.svg`
- `install_subdir('hicolor', install_dir: icondir, exclude_files: excluded_icons)`:
  installs icon hierarchy into `icondir` while omitting selected files.

### Dependencies
- Meson build system functions/DSL (`install_subdir`, list operations, conditionals).
- External variable definitions from parent Meson files:
  - `have_portal_helper`
  - `icondir`
- Filesystem layout under `hicolor/...` matching the relative paths in `exclude_files`.

### Integration Role
Acts as a packaging-time consistency layer between enabled runtime features and shipped UI assets:
- If captive portal helper is disabled, related app/symbolic icons are not installed.
- Prevents shipping feature-specific assets for components not present in the build.

### Risks
- Path drift risk: if icon filenames/locations change, exclusions silently stop applying.
- Coupling risk: mismatched `have_portal_helper` semantics could produce missing/extra icons.
- Packaging variance: downstream overrides of `icondir` may affect expected icon lookup paths.

### Study Notes
- Trace where `have_portal_helper` is set to confirm feature matrix behavior.
- Verify whether desktop files/app IDs reference these icons conditionally as well.
- Check adjacent Meson files for similar conditional asset pruning patterns.

