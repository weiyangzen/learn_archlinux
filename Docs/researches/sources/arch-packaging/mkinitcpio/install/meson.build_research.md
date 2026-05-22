# Research: sources/arch-packaging/mkinitcpio/install/meson.build

- Purpose: Build-system manifest describing which install-hook scripts are configured and installed.
- Important symbols/config: Defines `hooks` list (classic hooks), `systemd_hooks` list (sd-* and `systemd`); conditionally appends `systemd_hooks` when `want_systemd.enabled()`; iterates with `configure_file(... install_dir: initcpio_libdir / 'install')`.
- Dependencies: Meson variables `want_systemd`, `conf_data`, `initcpio_libdir`; all listed hook source files.
- Integration role: Packaging glue that controls final installed hook set and template substitution (`@...@` tokens).
- Risks: Misconfigured option gating can omit needed runtime hooks; ordering in `hooks` influences default install behavior.
- Study notes: Canonical inventory source for this directory.
