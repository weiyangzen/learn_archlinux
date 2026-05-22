# Research: sources/arch-packaging/mkinitcpio/kernel-install/meson.build

## Purpose
Defines Meson install-time logic for the `kernel-install` integration script, conditionally installing `50-mkinitcpio.install` when kernel-install support is desired.

## Important Symbols and Config
- `if want_kernel_install`: feature gate deciding whether this integration artifact is installed.
- `configure_file(...)`: copies/configures the plugin script into build/install output.
- `input` and `output`: both `50-mkinitcpio.install`, indicating same-name configured output.
- `configuration: conf_data`: enables token substitution from project configuration data.
- `install_dir: libdir / 'kernel/install.d'`: target path for systemd `kernel-install` plugin discovery.
- `install_mode: 'rwxr-xr-x'`: ensures executable permissions for runtime invocation.

## Dependencies
- Meson build system semantics (`configure_file`, path join via `/`, variables from parent scope).
- External variables expected from broader build context: `want_kernel_install`, `conf_data`, `libdir`.

## Integration Role
- Bridges source script into the final package filesystem at the canonical plugin directory.
- Ensures runtime script from `50-mkinitcpio.install` is present and executable only in builds that enable kernel-install integration.

## Risks
- If `want_kernel_install` is false unexpectedly, runtime integration silently disappears from package output.
- Incorrect `libdir` from parent config can install into non-standard path, breaking plugin discovery.
- Template substitutions via `conf_data` may alter behavior if keys change upstream without matching script expectations.

## Study Notes
- This file is intentionally minimal; most behavior is delegated to parent Meson configuration and the shell script itself.
- Permission declaration is explicit and important: this is not a static data file, it must execute inside kernel-install workflow.
