# Research: sources/arch-packaging/mkinitcpio/meson.options

## Purpose
Defines user-facing meson build toggles for packaging/features.

## Important symbols/config
- `systemd` feature option default enabled.
- Boolean toggles: `kernel_install`, `alpm`, `presets`, `docs` (all default true).
- `vconsole_conf` string option default `vconsole.conf`.
- `systemd_hooks` bool default false; controls default HOOKS template selection.

## Dependencies
- Consumed directly by `meson.build` to decide installed components and default config templating.

## Integration role
- Build-time policy surface for downstream packagers/distributions.

## Risks
- Turning off options may silently reduce expected functionality (e.g., missing presets/hooks/docs).

## Study notes
- `systemd_hooks` modifies generated default HOOKS, not just optional files.
