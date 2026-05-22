# Research: sources/arch-packaging/mkinitcpio/tmpfiles/meson.build

## Purpose
Defines conditional installation of the `20-mkinitcpio.conf` tmpfiles fragment via Meson during package build/install.

## Important Symbols / Config
- `if tmpfiles.found()`
  - Guards installation so the tmpfiles unit is only installed when tmpfiles support was detected earlier in Meson configuration.
- `configure_file(...)`
  - `input` / `output`: `20-mkinitcpio.conf` passthrough generation.
  - `configuration: conf_data`: enables token substitution if present in template content.
  - `install_dir: tmpfiles_dir`: places result into detected tmpfiles configuration destination.

## Dependencies
- Meson build system APIs (`configure_file`, conditional syntax).
- Upstream variables defined elsewhere in project: `tmpfiles`, `conf_data`, `tmpfiles_dir`.
- The sibling source file `20-mkinitcpio.conf`.

## Integration Role
- Build-time counterpart to runtime tmpfiles behavior: it publishes the tmpfiles config so systemd-tmpfiles can act on it at boot/runtime.
- Encapsulates optional feature packaging, preventing install errors on environments lacking tmpfiles integration.

## Risks
- Silent non-install when `tmpfiles` is not found may reduce shutdown support without obvious runtime signal.
- Reliance on externally defined Meson variables can break if parent `meson.build` changes naming/contracts.
- Using `configure_file` for mostly static content can hide accidental template substitutions if `conf_data` keys overlap unexpectedly.

## Study Notes
- This file contains only one guarded install rule and no local variable declarations, so behavior is fully driven by parent build configuration context.
